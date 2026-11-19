"""R5 follow-up checkpoints in parallel worker processes (PI ruling 2026-11-03).

The coordinator (the daemon process) keeps every queue decision: polling,
reconcile, cleanup, claims (R5State.claim, BEGIN IMMEDIATE, under
supervisor.lock), recovery and the heartbeat. N spawned workers each run one
claimed checkpoint at a time through R5Runner.process, the serial per-item path.

- At most one item per orcus_id is in flight, so an event's checkpoints keep
  their claim order. The coordinator never reconciles, refreshes or sweeps an
  in-flight event: each event's rows and files have one writer at a time. A
  reconcile skipped for that reason runs before the event's next claim.
- SQLite: one connection per operation in every process (WAL, 30 s busy
  timeout, short transactions). No process writes another's in-flight event.
- Workers hold LOCK_SH on state/r5_workers.lock for life. Wholesale recovery of
  'running' rows (recover_running) happens only when none is alive; the single
  item of a dead worker is returned to 'queued' by the coordinator.
- Workers measure under LOCK_SH on fermitools.lock; every other user keeps
  LOCK_EX, and file_lock lets a waiting exclusive user in before new sharers.
- Each worker is its own process group and dies with its coordinator.
"""
from contextlib import contextmanager
from pathlib import Path
import fcntl
import multiprocessing
import os
import resource
import signal
import threading
import time
import traceback
from multiprocessing.connection import wait as wait_ready
from engine import pipeline_config as config
from engine.pipeline_common import ConfigError, append_jsonl, file_lock, redact, utcnow, write_json

WORKERS_LOCK = 'state/r5_workers.lock'
DAEMON_LOCK = 'state/r5_daemon.lock'
HEARTBEAT_SECONDS = 15.
BEAT_SECONDS = 10.
STOP_JOIN_SECONDS = 10.
IDENTITY = ('git_commit', 'diff_sha256', 'runtime_sha', 'dep_set_sha')


def log(data, event, **values):
    append_jsonl(Path(data)/'logs/r5_parallel.jsonl', dict(utc=utcnow(), event=event, **values))


def workers_alive(data):
    """True while any parallel worker process holds its shared lifetime lock."""
    path = Path(data)/WORKERS_LOCK
    if not path.exists(): return False
    with path.open('rb') as handle:
        try: fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError: return True
        fcntl.flock(handle, fcntl.LOCK_UN)
    return False


def wait_for_workers(data, *, stop=lambda: False, timeout=None, sleep=time.sleep, monotonic=time.monotonic):
    start = monotonic()
    while workers_alive(data):
        if stop() or (timeout is not None and monotonic()-start >= timeout): return False
        sleep(.2)
    return True


def acquire_daemon_lock(data, *, exclusive):
    """Serial daemons and schedule share state/r5_daemon.lock; a parallel coordinator holds it
    alone. Returns the open handle (close() releases); ConfigError when the other kind runs."""
    path = Path(data)/DAEMON_LOCK
    path.parent.mkdir(parents=True, exist_ok=True)
    handle = path.open('a')
    try: fcntl.flock(handle, (fcntl.LOCK_EX if exclusive else fcntl.LOCK_SH) | fcntl.LOCK_NB)
    except BlockingIOError:
        handle.close()
        raise ConfigError(('Another R5 daemon or schedule' if exclusive else 'A parallel R5 coordinator')
                          + ' is active on this data root') from None
    return handle


@contextmanager
def daemon_lock(data, *, exclusive):
    handle = acquire_daemon_lock(data, exclusive=exclusive)
    try: yield
    finally: handle.close()


def identity(stamp):
    return {k: stamp.get(k) for k in IDENTITY} if stamp else None


class FixedClock:
    """Picklable constant clock (replays and tests)."""
    def __init__(self, value): self.value = float(value)
    def __call__(self): return self.value


class RunnerFactory:
    """Picklable production worker: R5Runner measuring under a shared Fermitools lock."""
    def __init__(self, repo=None, lock_path=None, clock=None, policies=None):
        self.repo = str(repo or config.REPO)
        self.lock_path = str(lock_path) if lock_path else None
        self.clock = clock; self.policies = policies

    def __call__(self, data, stop):
        from engine.r5_runner import R5Runner
        from engine.r5_state import R5State
        return R5Runner(Path(self.repo), R5State(data), stop=stop, clock=self.clock or time.time,
                        lock_path=self.lock_path, lock_shared=True, policies=self.policies)


# ---------------------------------------------------------------- worker side

def _watch_parent():
    parent = multiprocessing.parent_process()
    if parent is None: return
    wait_ready([parent.sentinel])
    try: os.killpg(os.getpgrp(), signal.SIGKILL)
    finally: os._exit(70)


def _usage():
    own, kids = resource.getrusage(resource.RUSAGE_SELF), resource.getrusage(resource.RUSAGE_CHILDREN)
    return dict(cpu=own.ru_utime+own.ru_stime+kids.ru_utime+kids.ru_stime,
                rss_self=own.ru_maxrss, rss_children=kids.ru_maxrss)


def run_item(runner, item_id, remaining, policies):
    item = runner.ledger.get(item_id)
    if not item or item['state'] != 'running':
        return dict(processed=0, claimed=0, skipped='item is not running')
    if policies is not None: runner.effective_policies = dict(policies)
    deadline = None if remaining is None else time.monotonic()+max(0., remaining)
    return runner.process(item, deadline=deadline)


def worker_main(slot, data, factory, conn, stop_event, environment=None):
    os.setpgrp()  # this worker and its Fermitools children form one group
    for sig in (signal.SIGINT, signal.SIGTERM): signal.signal(sig, signal.SIG_IGN)  # coordinator drains
    threading.Thread(target=_watch_parent, name='r5-parent-watchdog', daemon=True).start()
    os.environ.update(environment or {})
    data = Path(data)
    lock = (data/WORKERS_LOCK).open('a')
    fcntl.flock(lock, fcntl.LOCK_SH)  # released by the kernel when this process exits
    try:
        runner = factory(data, stop_event.is_set)
    except BaseException as exc:
        conn.send(('error', slot, redact(type(exc).__name__+': '+str(exc))))
        return
    last = [0.]
    def beat():
        if time.monotonic()-last[0] >= BEAT_SECONDS:
            last[0] = time.monotonic(); conn.send(('beat', slot, utcnow()))
    runner.heartbeat = beat
    conn.send(('ready', slot, os.getpid(), identity(getattr(runner, 'startup_stamp', None))))
    while True:
        try: message = conn.recv()
        except EOFError: return
        if message is None: return
        item_id, remaining, policies = message
        start, before = time.monotonic(), _usage()
        try:
            result = run_item(runner, item_id, remaining, policies)
        except BaseException as exc:
            result = dict(processed=0, claimed=1, last_error=redact(type(exc).__name__+': '+str(exc)),
                          traceback=redact(traceback.format_exc())[-4000:])
        after = _usage()
        result = dict(result, wall_seconds=time.monotonic()-start, cpu_seconds=after['cpu']-before['cpu'],
                      max_rss_self=after['rss_self'], max_rss_children=after['rss_children'])
        conn.send(('done', slot, item_id, result))


# ----------------------------------------------------------- coordinator side

class Slot:
    def __init__(self, index):
        self.index = index; self.process = None; self.conn = None; self.pid = None
        self.ready = False; self.item = None; self.since = None; self.beat = None
        self.done = 0; self.last_error = None; self.cpu = 0.; self.wall = 0.; self.max_rss = 0
        self.failures = 0  # consecutive exits before taking any work

    def row(self):
        item = self.item or {}
        return dict(slot=self.index, pid=self.pid, alive=bool(self.process and self.process.is_alive()),
                    state='busy' if self.item else 'idle' if self.ready else 'starting',
                    item_id=item.get('id'), orcus_id=item.get('orcus_id'), t_k=item.get('t_k'),
                    since_utc=self.since if self.item else None, last_progress_utc=self.beat,
                    items_done=self.done, cpu_seconds=self.cpu, wall_seconds=self.wall,
                    max_rss_bytes=self.max_rss, last_error=self.last_error)


class Coordinator:
    def __init__(self, data, state, *, workers, factory, autofix, repo, startup, client, interval, once,
                 max_per_cycle, clock, sleep, stop, policies, max_cycle_seconds, monotonic, environment=None):
        self.data, self.state = Path(data), state
        self.factory, self.autofix, self.repo, self.startup = factory, autofix, Path(repo), startup
        self.client, self.interval, self.once, self.max_per_cycle = client, interval, once, max_per_cycle
        self.clock, self.sleep, self.stop, self.policies = clock, sleep, stop, policies
        self.max_cycle_seconds, self.monotonic = max_cycle_seconds, monotonic
        self.environment = dict(environment or {})
        self.ctx = multiprocessing.get_context('spawn')
        self.stop_event = self.ctx.Event()
        self.slots = [Slot(i) for i in range(workers)]
        self.pending_reconcile = set()
        self.blocked_events = set()  # released items must precede their successors next cycle
        self.restart = False; self.config_error = None; self.barrier = False; self.stopping = False
        self.cycle = 0; self.processed = 0; self.claimed = 0; self.total_processed = 0; self.total_claimed = 0
        self.runner_error = None; self.poll = {'last_error': None}; self.poll_seconds = 0.
        self.effective = None; self.deadline = monotonic(); self.disk = {}; self.last_beat = -1e18
        self.last_tick = -1e18; self.dirty = False

    # -- workers
    def spawn(self, slot):
        parent, child = self.ctx.Pipe()
        process = self.ctx.Process(target=worker_main, name=f'r5-worker-{slot.index}',
                                   args=(slot.index, str(self.data), self.factory, child, self.stop_event, self.environment))
        process.start(); child.close()
        slot.process, slot.conn, slot.pid, slot.ready, slot.item = process, parent, process.pid, False, None
        log(self.data, 'worker_started', slot=slot.index, pid=process.pid)

    def start(self):
        for slot in self.slots: self.spawn(slot)

    def inflight(self):
        return {s.item['orcus_id'] for s in self.slots if s.item}

    def busy(self):
        return any(s.item for s in self.slots)

    def free(self):
        return [s for s in self.slots if s.ready and not s.item and s.process is not None and s.process.is_alive()]

    def release(self, item_id, reason, **extra):
        """recover_running for one row: a claimed item whose worker is gone returns to 'queued'."""
        with file_lock(self.data/'state/supervisor.lock'):
            item = self.state.get(item_id)
            changed = self.state.release(item_id)
        if item:
            # Keep the event out of this cycle even if the worker committed before
            # dying. Never let a successor overtake a retry, or retry a crash loop.
            self.blocked_events.add(item['orcus_id'])
        log(self.data, 'requeued', item_id=item_id, reason=reason, requeued=bool(changed), **extra)

    def handle(self, slot, message):
        kind = message[0]
        if kind == 'ready':
            from engine.r5_identity import same_execution
            slot.ready, slot.pid = True, message[2]
            if message[3] and self.startup and not same_execution(self.startup, message[3]):
                self.restart = True
                log(self.data, 'worker_execution_differs', slot=slot.index, pid=slot.pid)
        elif kind == 'beat':
            slot.beat = message[2]
        elif kind == 'error':
            self.config_error = message[2]
            log(self.data, 'worker_start_failed', slot=slot.index, error=message[2])
        elif kind == 'done':
            self.finish(slot, message[2], message[3])
            return True
        return False

    def finish(self, slot, item_id, result):
        item, slot.item = slot.item or {}, None
        slot.done += 1; slot.wall += result.get('wall_seconds', 0.); slot.cpu += result.get('cpu_seconds', 0.)
        slot.max_rss = max(slot.max_rss, result.get('max_rss_self', 0), result.get('max_rss_children', 0))
        self.processed += result.get('processed', 0); self.total_processed += result.get('processed', 0)
        if result.get('last_error'): self.runner_error = slot.last_error = result['last_error']
        if result.get('restart_required'): self.restart = True
        if result.get('disk_low'):
            from engine.r5_safety import disk_status
            self.disk = disk_status(self.data)
        row = self.state.get(item_id)
        if row and row['state'] == 'running':
            self.release(item_id, 'worker finished without a state transition', slot=slot.index)
        log(self.data, 'item_done', slot=slot.index, pid=slot.pid, item_id=item_id, orcus_id=item.get('orcus_id'),
            t_k=item.get('t_k'), **{k: result.get(k) for k in ('state', 'outcome', 'processed', 'wall_seconds', 'cpu_seconds',
                                                               'max_rss_self', 'max_rss_children', 'last_error', 'skipped')})

    def lost(self, slot):
        code, pid, item = slot.process.exitcode, slot.pid, slot.item
        try: os.killpg(pid, signal.SIGKILL)  # orphaned Fermitools children of the dead worker
        except OSError: pass
        slot.process.join(1); slot.conn.close()
        slot.process = slot.conn = None; slot.ready = False; slot.item = None
        log(self.data, 'worker_lost', slot=slot.index, pid=pid, exitcode=code, item_id=(item or {}).get('id'))
        if item: self.release(item['id'], 'worker exited mid-item', slot=slot.index, pid=pid, exitcode=code)
        slot.failures = 0 if (item or slot.done) else slot.failures+1
        if slot.failures >= 3: self.config_error = 'worker process exits before taking work'
        if not self.stopping and not self.config_error: self.spawn(slot)

    def pump(self, timeout):
        """Handle worker messages and exits for up to `timeout` seconds; True if an item finished."""
        if self.stop() and not self.stop_event.is_set(): self.stop_event.set()
        conns = {s.conn: s for s in self.slots if s.conn is not None}
        sentinels = {s.process.sentinel: s for s in self.slots if s.process is not None}
        finished = False
        for ready in wait_ready(list(conns)+list(sentinels), timeout=max(0., timeout)):
            slot = conns.get(ready)
            if slot is not None and slot.conn is not None:
                try: finished |= self.handle(slot, slot.conn.recv())
                except (EOFError, OSError): pass
        for slot in self.slots:
            if slot.process is not None and not slot.process.is_alive():
                while slot.conn is not None and slot.conn.poll():
                    try: finished |= self.handle(slot, slot.conn.recv())
                    except (EOFError, OSError): break
                self.lost(slot); finished = True
        if self.stop() and not self.stop_event.is_set(): self.stop_event.set()
        return finished

    def dispatch(self, slot, item):
        slot.item = dict(id=item['id'], orcus_id=item['orcus_id'], t_k=item['t_k'])
        slot.since = utcnow()
        # A worker does not hold up polling, so its fetch budget is one whole claim
        # window (the serial budget at the start of a cycle), wherever the claim falls.
        remaining = min(self.interval, self.max_cycle_seconds)
        try: slot.conn.send((item['id'], remaining, self.effective))
        except OSError: pass  # the sentinel reports the exit and lost() requeues the item
        log(self.data, 'dispatched', slot=slot.index, pid=slot.pid, item_id=item['id'],
            orcus_id=item['orcus_id'], t_k=item['t_k'])

    # -- queue
    def allowed(self):
        return (not self.disk.get('disk_low') and not self.stop() and not self.restart and not self.config_error
                and not self.barrier and self.monotonic() < self.deadline
                and (self.max_per_cycle is None or self.claimed < self.max_per_cycle))

    def claim_batch(self, seen):
        """Claim for every free worker, under supervisor.lock. Returns (claimed, exhausted)."""
        from engine.r5_identity import code_stamp, same_execution
        from engine.r5_safety import disk_status, log as safety_log
        free = self.free(); count = 0
        if not free: return 0, False
        with file_lock(self.data/'state/supervisor.lock'):
            self.disk = disk_status(self.data)
            if self.disk['disk_low']:
                safety_log(self.data, 'INFRA', reason='disk_low', **self.disk); return 0, False
            if not same_execution(self.startup, code_stamp(self.repo)):
                self.restart = True; return 0, False
            self.state.ready(self.clock())
            for slot in free:
                if not self.allowed(): break
                item = self.state.claim(exclude=seen, exclude_orcus=self.inflight() | self.pending_reconcile | self.blocked_events)
                if item is None: return count, True
                seen.add(item['id']); count += 1; self.claimed += 1; self.total_claimed += 1
                self.dispatch(slot, item)
        return count, False

    def reconcile_finished(self):
        """Run reconciles deferred because the event was in flight, before its next claim."""
        if self.restart or self.config_error: return
        from engine import r5_daemon as d
        ready = self.pending_reconcile - self.inflight()
        if not ready: return
        try: d.reconcile_events(self.state, self.policies, self.clock(), stamp=self.startup, only=ready)
        except ConfigError as exc:
            self.config_error = str(exc); return
        self.pending_reconcile -= ready

    def tick_autofix(self, force=False):
        """AutoFix.tick when nothing is in flight; otherwise all but verification/merge."""
        if not force and self.monotonic()-self.last_tick < 30.: return
        self.last_tick = self.monotonic()
        quiescent = not self.busy()
        with file_lock(self.data/'state/supervisor.lock'):
            waiting = autofix_tick(self.autofix, quiescent)
        if waiting and not self.barrier:
            log(self.data, 'autofix_barrier', in_flight=len(self.inflight()))
        self.barrier = waiting

    def heartbeat(self, force=False, now=False):
        """Periodic (15 s), after events (force: within a second) or unconditional (now)."""
        elapsed = self.monotonic()-self.last_beat
        self.dirty = self.dirty or force
        if not now and not (self.dirty and elapsed >= 1.) and elapsed < HEARTBEAT_SECONDS: return
        self.dirty = False
        from engine.r5_daemon import status
        self.last_beat = self.monotonic()
        # Workers write concurrently: read through a live connection, never a file copy.
        with self.state.connect() as db: summary = status(self.data, db=db)
        write_json(self.data/'state/daemon_heartbeat.json', dict(
            utc=utcnow(), cycle=self.cycle, processed=self.processed, claimed=self.claimed, **summary,
            last_error=self.config_error or self.poll.get('last_error') or self.runner_error, restart_required=self.restart,
            execution=self.startup, poll_seconds=self.poll_seconds, policies=self.effective,
            poll_counts=self.poll.get('counts', {}), claim_budget_exhausted=self.monotonic() >= self.deadline,
            **self.disk, workers_configured=len(self.slots), fssc_concurrency=config.fssc_concurrency(),
            in_flight=sum(bool(s.item) for s in self.slots), total_processed=self.total_processed,
            total_claimed=self.total_claimed, autofix_barrier=self.barrier, stop_requested=bool(self.stop()),
            configuration_error=bool(self.config_error) or None, configuration_message=self.config_error,
            workers=[s.row() for s in self.slots]))

    def hard_stop(self):
        return getattr(self.stop, 'count', 0) >= 2

    def dispatch_phase(self, seen):
        """Claim for free workers until the claim window closes. In-flight items
        continue into the next cycle; claiming stops on stop/restart/disk-low/barrier."""
        exhausted = False
        while not self.hard_stop():
            self.reconcile_finished()
            if self.barrier and not self.busy():
                self.tick_autofix(force=True)  # verification/merge with nothing in flight
            if self.allowed() and not exhausted and self.free():
                count, exhausted = self.claim_batch(seen)
                if count: self.heartbeat(force=True)
            if not self.busy() and (exhausted or not self.allowed()): return
            if self.monotonic() >= self.deadline: return
            if self.pump(min(1., max(0., self.deadline-self.monotonic()))):
                exhausted = False  # a finished item may release its event's next checkpoint
                self.heartbeat(force=True)
            else: self.heartbeat()

    def drain(self):
        """Let in-flight items finish; a second stop signal kills workers and requeues their items."""
        self.stopping = True
        while self.busy():
            if self.hard_stop():
                self.abort('second stop signal'); break
            self.pump(1.); self.heartbeat()

    def abort(self, reason):
        for slot in self.slots:
            if slot.process is None: continue
            try: os.killpg(slot.pid, signal.SIGKILL)
            except OSError: pass
            slot.process.join(5)
            if slot.item: self.release(slot.item['id'], reason, slot=slot.index, pid=slot.pid)
            slot.item = None
        log(self.data, 'workers_aborted', reason=reason)

    def shutdown(self):
        self.stopping = True
        for slot in self.slots:
            if slot.process is not None and slot.process.is_alive() and slot.conn is not None:
                try: slot.conn.send(None)
                except OSError: pass
        end = time.monotonic()+STOP_JOIN_SECONDS
        for slot in self.slots:
            if slot.process is None: continue
            slot.process.join(max(0., end-time.monotonic()))
            if slot.process.is_alive():
                try: os.killpg(slot.pid, signal.SIGKILL)
                except OSError: pass
                slot.process.join(5)
            if slot.item:  # only after an abnormal coordinator exit
                self.release(slot.item['id'], 'coordinator stopped', slot=slot.index); slot.item = None
            if slot.conn is not None: slot.conn.close()
            log(self.data, 'worker_stopped', slot=slot.index, pid=slot.pid, exitcode=slot.process.exitcode)
            slot.process = slot.conn = None

    # -- daemon cycle
    def loop(self):
        from engine import r5_daemon as d
        from engine.r5_identity import code_stamp, same_execution
        from engine.r5_safety import cleanup_sweep, disk_status, log as safety_log
        self.tick_autofix(force=True)
        while not self.stop() and not self.restart and not self.config_error:
            self.cycle += 1; self.processed = self.claimed = 0; seen = set()
            self.blocked_events.clear()
            cycle_start = self.monotonic()
            poll_deadline = cycle_start+min(self.interval, self.max_cycle_seconds)
            if not same_execution(self.startup, code_stamp(self.repo)): self.restart = True
            self.poll = {'last_error': None}
            if not self.restart:
                self.poll = d.poll_registry(self.state, self.client, self.clock, deadline=poll_deadline,
                                            monotonic=self.monotonic, stop=self.stop)
                self.pump(0.)
                try:
                    self.effective = d.policy_config(self.data, self.policies, persist=False)
                    skipped = self.inflight()
                    self.pending_reconcile |= {s['orcus_id'] for s in self.state.snapshots()} & skipped
                    d.reconcile_events(self.state, self.policies, self.clock(), stamp=self.startup, exclude=skipped)
                except ConfigError as exc:
                    self.config_error = str(exc); break
            self.poll_seconds = self.monotonic()-cycle_start
            self.deadline = self.monotonic()+min(self.interval, self.max_cycle_seconds)
            with file_lock(self.data/'state/supervisor.lock'):
                cleanup_sweep(self.data, self.state, exclude=self.inflight())
            self.disk = disk_status(self.data)
            if self.disk['disk_low']: safety_log(self.data, 'INFRA', reason='disk_low', **self.disk)
            self.tick_autofix()
            self.heartbeat(now=True)
            self.dispatch_phase(seen)
            self.heartbeat(now=True)
            if self.restart or self.config_error or self.once: break
            wake = cycle_start+self.interval
            while not self.stop() and not self.restart and self.monotonic() < wake:
                if self.pump(min(1., wake-self.monotonic())): self.heartbeat(force=True)
                else: self.heartbeat()
                self.reconcile_finished()
        self.drain()
        self.heartbeat(now=True)
        if self.config_error: return 'config'
        return 'restart' if self.restart else 'ok'


def autofix_tick(autofix, quiescent):
    """Serial AutoFix.tick when no item is in flight. Otherwise everything except
    verification/merge, which edits the live tree; returns True while one waits."""
    from engine.autofix import AutoFix
    if quiescent or not isinstance(autofix, AutoFix):
        if quiescent: autofix.tick()
        return False
    waiting = False
    with file_lock(autofix.data/'state'/'autofix.lock'):
        for incident in reversed(autofix.ledger.incidents()):
            if incident['status'] == 'agent_started':
                if (Path(incident['metadata']['bundle'])/'agent_done.json').exists():
                    waiting = True; continue
                try: os.kill(incident['metadata']['pid'], 0)
                except ProcessLookupError: autofix.hold(incident, 'Agent worker exited without a completion marker')
            elif incident['status'] in ('launching', 'verifying'):
                waiting = True
        for incident in reversed(autofix.ledger.incidents()):
            if incident['status'] == 'open': autofix._launch(incident)
    return waiting


def run_parallel(data, state, *, workers, factory, autofix, repo, startup, **options):
    """The daemon's parallel branch (caller holds the exclusive daemon lock and the signal
    handlers). Returns 'ok', 'restart' or 'config'."""
    from engine.r5_safety import cleanup_sweep
    with file_lock(Path(data)/'state/supervisor.lock'):
        # Workers of a dead coordinator die with it (parent watchdog); wait, then recover.
        if not wait_for_workers(data, stop=options['stop']): return 'ok'
        state.recover_running()
        cleanup_sweep(data, state)
    coordinator = Coordinator(data, state, workers=workers, factory=factory, autofix=autofix,
                              repo=repo, startup=startup, **options)
    log(data, 'coordinator_started', workers=workers, pid=os.getpid())
    coordinator.start()
    try:
        return coordinator.loop()
    finally:
        coordinator.shutdown()
        log(data, 'coordinator_stopped', pid=os.getpid(), restart=coordinator.restart,
            config_error=coordinator.config_error)
