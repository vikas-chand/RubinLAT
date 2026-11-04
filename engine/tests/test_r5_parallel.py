"""Parallel round P1 (PI 2026-11-03): follow-up checkpoints in worker processes.

Stub stages only (no Fermitools, no network). Tests are named after P1-P7 of
BRIEF_phase3_parallel_r1.md. New modules are imported inside each test, so the
round-13 tree collects this file and fails each test individually.
"""
from dataclasses import asdict
from pathlib import Path
import json
import os
import pickle
import signal
import subprocess
import sys
import threading
import time
import pytest
from engine.tests.test_r5 import target, prepared, bundle, T0, MockOrcus
from engine.r5_policy import wall_from_met
from engine.rubinlat_run import LATENCY_S
from engine import r5_products

ROOT = Path(__file__).resolve().parents[2]
TK_MAX = 5000  # five due checkpoints per GCN event: 1000..5000 s


def clock_value(tk_max=TK_MAX):
    return wall_from_met(T0+tk_max+LATENCY_S)


def scenario(tmp_path, events=6, name='data'):
    from engine.r5_daemon import initialize
    state = initialize(tmp_path/name)
    for i in range(events):
        t = target(f'gcn:p{i}')
        state.reconcile(state.snapshot(t, asdict(t), T0+2000000), now=clock_value())
    if not (tmp_path/'bundle.json').exists():
        (tmp_path/'bundle.json').write_text(json.dumps(prepared(tmp_path/'b')))
    return state


def due(state):
    return [i for i in state.items() if i['t_k'] <= TK_MAX]


def make_factory(tmp_path, repo, log='log.jsonl', **options):
    from engine.r5_parallel import FixedClock
    from engine.tests.parallel_stubs import Factory
    (tmp_path/'gate').mkdir(exist_ok=True)
    return Factory(repo, tmp_path/'bundle.json', tmp_path/log, tmp_path/'fermitools.lock', FixedClock(clock_value()),
                   gate=str(tmp_path/'gate'), **options)


def run(state, factory, workers, monkeypatch, **options):
    from engine.r5_daemon import daemon
    from engine.tests.parallel_stubs import Agent
    monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND', '["/usr/bin/true"]')
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '0')
    kw = dict(workers=workers, once=True, interval=3600, max_cycle_seconds=3600, client=MockOrcus(),
              worker_factory=factory, autofix=Agent(), clock=factory.clock, stop=lambda: False)
    kw.update(options)
    return daemon(state.data, **kw)


def in_thread(fn):
    out = {}
    def target_():
        try: out['value'] = fn()
        except BaseException as exc: out['error'] = exc
    thread = threading.Thread(target=target_, daemon=True); thread.start()
    return thread, out


def wait_for(predicate, timeout=60., what='condition'):
    end = time.monotonic()+timeout
    while time.monotonic() < end:
        if predicate(): return True
        time.sleep(.05)
    raise AssertionError('timed out waiting for '+what)


def intervals(log):
    from engine.tests.parallel_stubs import rows
    starts, out = {}, []
    for r in rows(log):
        key = (r['oid'], r['t_k'], r['role'])
        if r['kind'] == 'start': starts.setdefault(key, []).append(r)
        elif r['kind'] == 'end':  # pair with this process's own open attempt
            s = next(x for x in reversed(starts[key]) if x['pid'] == r['pid']); starts[key].remove(s); out.append(dict(oid=r['oid'], t_k=r['t_k'], role=r['role'], start=s['t'], end=r['t'], pid=r['pid'], run=s['run']))
    return out, starts


def item_spans(spans):
    items = {}
    for s in spans:
        k = (s['oid'], s['t_k']); a, b = items.get(k, (s['start'], s['end']))
        items[k] = (min(a, s['start']), max(b, s['end']))
    return items


def max_overlap(pairs):
    events = sorted([(a, 1) for a, b in pairs]+[(b, -1) for a, b in pairs])
    level = peak = 0
    for _, d in events: level += d; peak = max(peak, level)
    return peak


def ledger_rows(state):
    rows = []
    for item in state.items():
        item = {k: v for k, v in item.items() if k not in ('created_at', 'updated_at')}
        rows.append(item)
    with state.connect() as db:
        events = [dict(r) for r in db.execute('SELECT * FROM r5_events ORDER BY orcus_id')]
    return rows, events


def product_rows(state):
    out = {}
    for item in state.items():
        for role in ('bin', 'cum'):
            for product in ('SUMMARY', 'IMAGE', 'POSITION', 'SPECTRUM'):
                r = r5_products.current(state.data, item['orcus_id'], item['t_k'], role, product)
                if r: out[(item['orcus_id'], item['t_k'], role, product)] = (r['numbers'], r['science_digest'], r['fingerprint'], r['revision'], r['finality'])
    return out


def pid_gone(pid):
    try: os.kill(pid, 0)
    except ProcessLookupError: return True
    return False


# ------------------------------------------------------------------- P1

def test_P1_workers_cli_and_config(monkeypatch, tmp_path):
    from engine import pipeline_config as config, rubinlat_orcus
    from engine.pipeline_common import ConfigError
    monkeypatch.setenv('RUBINLAT_R5_WORKERS', '1'); monkeypatch.delenv('RUBINLAT_R5_WORKERS')
    monkeypatch.setenv('RUBINLAT_FSSC_CONCURRENCY', '2'); monkeypatch.delenv('RUBINLAT_FSSC_CONCURRENCY')
    assert config.R5_WORKERS == 1 and config.r5_workers() == 1 and config.r5_workers(5) == 5
    assert config.FSSC_CONCURRENCY == 2 and config.fssc_concurrency() == 2
    monkeypatch.setenv('RUBINLAT_R5_WORKERS', '12'); assert config.r5_workers() == 12
    monkeypatch.setenv('RUBINLAT_FSSC_CONCURRENCY', '3'); assert config.fssc_concurrency() == 3
    for bad in ('0', '-1', '2.5', 'x', ''):
        monkeypatch.setenv('RUBINLAT_R5_WORKERS', bad)
        with pytest.raises(ConfigError): config.r5_workers()
    monkeypatch.delenv('RUBINLAT_R5_WORKERS')
    seen = {}
    monkeypatch.setattr('engine.r5_daemon.daemon', lambda data, **kw: seen.update(kw) or 0)
    assert rubinlat_orcus.main(['daemon', '--once', '--workers', '4', '--fssc-concurrency', '3']) == 0
    assert seen['workers'] == 4 and os.environ['RUBINLAT_FSSC_CONCURRENCY'] == '3'
    assert rubinlat_orcus.main(['daemon', '--once']) == 0 and seen['workers'] is None


@pytest.mark.parametrize('workers', [0, -2, 'two'])
def test_P1_invalid_workers_is_configuration_error(tmp_path, monkeypatch, toy_repo, workers):
    state = scenario(tmp_path, 1)
    assert run(state, make_factory(tmp_path, toy_repo), workers, monkeypatch) == 78
    assert json.loads((state.data/'state/daemon_heartbeat.json').read_text())['configuration_error'] is True


def test_P1_default_one_is_the_serial_path(tmp_path, monkeypatch, toy_repo):
    from engine import r5_parallel
    from engine.r5_runner import R5Runner
    monkeypatch.delenv('RUBINLAT_R5_WORKERS', raising=False)
    monkeypatch.setattr(r5_parallel, 'run_parallel', lambda *a, **k: pytest.fail('parallel branch used'))
    monkeypatch.setattr(r5_products, 'render', lambda *a, **k: None)
    state = scenario(tmp_path, 2); factory = make_factory(tmp_path, toy_repo, render=True, shared=False)
    calls = []
    def serial(state_, stop):
        runner = factory(state_.data, stop); calls.append(runner); return runner
    assert run(state, factory, None, monkeypatch, runner_factory=serial) == 0
    assert len(calls) == 1 and isinstance(calls[0], R5Runner) and calls[0].lock_shared is False
    assert all(i['state'] != 'running' for i in state.items())
    assert {i['t_k'] for i in state.items() if i['outcome'] == 'ok'} == {1000, 2000, 3000, 4000, 5000}


# ------------------------------------------------------------------- P2

def test_P2_per_event_order_under_four_workers(tmp_path, monkeypatch, toy_repo):
    state = scenario(tmp_path, 8)
    assert run(state, make_factory(tmp_path, toy_repo, seconds=.08), 4, monkeypatch) == 0
    spans, open_ = intervals(tmp_path/'log.jsonl')
    assert not any(open_.values())
    keys = [(s['oid'], s['t_k'], s['role']) for s in spans]
    assert len(keys) == len(set(keys)) == 8*5*2  # each checkpoint measured exactly once per role
    items = item_spans(spans)
    for i in range(8):
        oid = f'gcn:p{i}'
        mine = sorted((v, tk) for (o, tk), v in items.items() if o == oid)
        assert [tk for _, tk in mine] == [1000, 2000, 3000, 4000, 5000]
        for ((a1, b1), _), ((a2, b2), _) in zip(mine, mine[1:]): assert b1 <= a2  # one item per event in flight
    peak = max_overlap(list(items.values()))
    assert 2 <= peak <= 4
    assert len({s['pid'] for s in spans}) >= 2 and os.getpid() not in {s['pid'] for s in spans}
    assert all(i['state'] != 'running' for i in state.items())


def test_P2_spawn_context_and_picklable_factory(tmp_path, toy_repo):
    from engine.r5_parallel import Coordinator, RunnerFactory, FixedClock, worker_main
    f = pickle.loads(pickle.dumps(RunnerFactory(toy_repo, tmp_path/'l', FixedClock(1.))))
    assert f.repo == str(toy_repo) and f.clock() == 1.
    assert pickle.loads(pickle.dumps(make_factory(tmp_path, toy_repo))).repo == str(toy_repo)
    assert worker_main.__module__ == 'engine.r5_parallel'
    c = Coordinator(tmp_path, None, workers=2, factory=f, autofix=None, repo=toy_repo, startup={}, client=None,
                    interval=1, once=True, max_per_cycle=None, clock=time.time, sleep=time.sleep, stop=lambda: False,
                    policies=None, max_cycle_seconds=1, monotonic=time.monotonic)
    assert c.ctx.get_start_method() == 'spawn' and len(c.slots) == 2


def test_P2_N1_equivalence_of_ledger_end_state(tmp_path, monkeypatch, toy_repo):
    monkeypatch.setattr(r5_products, 'render', lambda *a, **k: None)
    serial_state = scenario(tmp_path, 5, 'serial')
    factory = make_factory(tmp_path, toy_repo, render=True, shared=False, log='serial.jsonl')
    assert run(serial_state, factory, 1, monkeypatch, runner_factory=lambda s, stop: factory(s.data, stop)) == 0
    parallel_state = scenario(tmp_path, 5, 'parallel')
    assert run(parallel_state, make_factory(tmp_path, toy_repo, log='parallel.jsonl'), 4, monkeypatch) == 0
    assert ledger_rows(serial_state) == ledger_rows(parallel_state)
    a, b = product_rows(serial_state), product_rows(parallel_state)
    assert a == b and len(a) >= 5*5*3
    serial_order = [(s['oid'], s['t_k']) for s in sorted(intervals(tmp_path/'serial.jsonl')[0], key=lambda s: s['start'])]
    parallel_order = [(s['oid'], s['t_k']) for s in sorted(intervals(tmp_path/'parallel.jsonl')[0], key=lambda s: s['start'])]
    for i in range(5):
        oid = f'gcn:p{i}'
        assert [x for x in serial_order if x[0] == oid] == [x for x in parallel_order if x[0] == oid]


# ------------------------------------------------------------------- P3

def test_P3_claims_atomic_across_processes(tmp_path):
    import multiprocessing
    from engine.tests.parallel_stubs import claim_all
    state = scenario(tmp_path, 10)
    state.ready(clock_value())
    queued = {i['id'] for i in state.items() if i['state'] == 'queued'}
    assert len(queued) == 50
    ctx = multiprocessing.get_context('spawn'); gate = tmp_path/'claims'; gate.mkdir()
    procs = [ctx.Process(target=claim_all, args=(str(state.data), str(gate), str(n))) for n in range(6)]
    for proc in procs: proc.start()
    wait_for(lambda: len(list(gate.glob('ready_*'))) == 6, what='claimers')
    (gate/'go').write_text('1')
    for proc in procs: proc.join(60)
    claimed = [json.loads((gate/f'claimed_{n}').read_text()) for n in range(6)]
    flat = [i for part in claimed for i, _ in part]
    assert len(flat) == len(set(flat)) and set(flat) == queued  # every item exactly once
    assert all(len({oid for _, oid in part}) == len(part) for part in claimed)  # exclude_orcus honoured
    assert sum(bool(part) for part in claimed) >= 2
    assert {i['state'] for i in state.items() if i['id'] in queued} == {'running'}


def test_P3_kill_worker_mid_item_requeues_once(tmp_path, monkeypatch, toy_repo):
    state = scenario(tmp_path, 3)
    factory = make_factory(tmp_path, toy_repo, block=[('gcn:p0', 1000, 'bin')])
    thread, out = in_thread(lambda: run(state, factory, 2, monkeypatch))
    marker = tmp_path/'gate'/'measuring_gcn_p0_1000_bin'
    try:
        wait_for(marker.exists, what='blocked measurement')
        pid = int(marker.read_text())
        def busy_heartbeat():
            heart = json.loads((state.data/'state/daemon_heartbeat.json').read_text())
            busy = [w for w in heart['workers'] if w['state'] == 'busy' and w['orcus_id'] == 'gcn:p0']
            return heart['workers_configured'] == 2 and busy and busy[0]['pid'] == pid
        # Heartbeat writes are throttled; the measurement marker can arrive first.
        wait_for(busy_heartbeat, what='busy worker heartbeat')
        os.kill(pid, signal.SIGKILL)
    finally:
        (tmp_path/'gate'/'release').write_text('go')
        thread.join(120)
    assert not thread.is_alive() and out.get('value') == 0, out
    rows = {(i['orcus_id'], i['t_k']): i for i in state.items()}
    assert rows[('gcn:p0', 1000)]['state'] == 'queued'          # requeued, not stuck in running
    assert not any(i['state'] == 'running' for i in rows.values())
    events = [json.loads(l) for l in (state.data/'logs/r5_parallel.jsonl').read_text().splitlines()]
    assert any(e['event'] == 'worker_lost' and e['pid'] == pid for e in events)
    assert any(e['event'] == 'requeued' and e['item_id'] == rows[('gcn:p0', 1000)]['id'] and e['requeued'] for e in events)
    assert run(state, factory, 2, monkeypatch) == 0              # next cycle processes it, once
    spans, open_ = intervals(tmp_path/'log.jsonl')
    done = [(s['oid'], s['t_k'], s['role']) for s in spans]
    assert len(done) == len(set(done)) == 3*5*2
    assert [r['pid'] for r in open_[('gcn:p0', 1000, 'bin')]] == [pid]  # the killed attempt never finished
    assert all(r5_products.current(state.data, o, tk, 'bin')['revision'] == 1 for (o, tk) in rows if tk <= TK_MAX)


def test_P3_kill_coordinator_mid_cycle_then_restart(tmp_path, monkeypatch, toy_repo):
    from engine.r5_parallel import workers_alive
    state = scenario(tmp_path, 3)
    factory = make_factory(tmp_path, toy_repo, block=[('gcn:p0', 1000, 'bin'), ('gcn:p1', 1000, 'bin')])
    spec = dict(data=str(state.data), workers=2, once=True, factory=pickle.dumps(factory).hex(), exit=str(tmp_path/'exit'))
    (tmp_path/'spec.json').write_text(json.dumps(spec))
    env = dict(os.environ, RUBINLAT_AUTOFIX_COMMAND='["/usr/bin/true"]', RUBINLAT_R5_MIN_FREE_GB='0')
    log = (tmp_path/'coordinator.log').open('w')
    coordinator = subprocess.Popen([sys.executable, '-B', '-m', 'engine.tests.parallel_stubs', str(tmp_path/'spec.json')],
                                   cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT)
    try:
        markers = [tmp_path/'gate'/f'measuring_gcn_p{i}_1000_bin' for i in (0, 1)]
        wait_for(lambda: all(m.exists() for m in markers), what='two blocked workers')
        pids = [int(m.read_text()) for m in markers]
        assert workers_alive(state.data)
        coordinator.kill(); coordinator.wait(10)
        wait_for(lambda: all(pid_gone(p) for p in pids), 20, 'workers to die with their coordinator')
        assert not workers_alive(state.data)
        running = [(i['orcus_id'], i['t_k']) for i in state.items() if i['state'] == 'running']
        assert sorted(running) == [('gcn:p0', 1000), ('gcn:p1', 1000)]
    finally:
        if coordinator.poll() is None: coordinator.kill()
    (tmp_path/'gate'/'release').write_text('go')
    assert run(state, factory, 2, monkeypatch) == 0  # recover_running at startup, then everything once
    assert not any(i['state'] in ('running', 'queued') for i in state.items())
    spans, open_ = intervals(tmp_path/'log.jsonl')
    done = [(s['oid'], s['t_k'], s['role']) for s in spans]
    assert len(done) == len(set(done)) == 3*5*2
    assert sorted(r['pid'] for k in (('gcn:p0', 1000, 'bin'), ('gcn:p1', 1000, 'bin')) for r in open_[k]) == sorted(pids)
    assert all(r5_products.current(state.data, i['orcus_id'], i['t_k'], 'cum')['revision'] == 1 for i in due(state))


def test_P3_serial_runner_refuses_while_workers_alive(tmp_path, toy_repo):
    import multiprocessing
    from engine.r5_runner import R5Runner
    from engine.tests.parallel_stubs import hold_workers_lock, Agent
    state = scenario(tmp_path, 1)
    ctx = multiprocessing.get_context('spawn'); ready = ctx.Event(); done = ctx.Event()
    holder = ctx.Process(target=hold_workers_lock, args=(str(state.data), ready, done)); holder.start()
    try:
        assert ready.wait(30)
        state.update(state.items()[0]['id'], 'running')
        runner = R5Runner(toy_repo, state, autofix=Agent(), lock_path=tmp_path/'l', clock=lambda: clock_value())
        out = runner.run(1)
        assert out['claimed'] == 0 and 'parallel' in out['last_error'].lower()
        assert state.items()[0]['state'] == 'running'  # no wholesale recovery under live workers
    finally:
        done.set(); holder.join(10)
    from engine.r5_parallel import workers_alive
    assert not workers_alive(state.data)


def test_P3_mixed_daemons_excluded(tmp_path, monkeypatch, toy_repo):
    from engine.r5_parallel import daemon_lock
    from engine.pipeline_common import ConfigError
    state = scenario(tmp_path, 1)
    with daemon_lock(state.data, exclusive=False):  # a serial daemon or schedule is running
        assert run(state, make_factory(tmp_path, toy_repo), 2, monkeypatch) == 78
    with daemon_lock(state.data, exclusive=True):   # a parallel coordinator is running
        with pytest.raises(ConfigError): daemon_lock(state.data, exclusive=False).__enter__()
        from engine.r5_daemon import schedule
        with pytest.raises(ConfigError): schedule(state.data, client=MockOrcus())


# ------------------------------------------------------------------- P4

def test_P4_shared_lock_gate_orders_exclusive_before_new_sharers(tmp_path):
    import multiprocessing
    from engine.tests.parallel_stubs import lock_user, rows
    lock, log = tmp_path/'fermitools.lock', tmp_path/'locks.jsonl'
    ctx = multiprocessing.get_context('spawn')
    first = ctx.Process(target=lock_user, args=(str(lock), str(log), 'sh1', True, 1.2)); first.start()
    wait_for(lambda: any(r['who'] == 'sh1' and r['kind'] == 'got' for r in rows(log)), what='first sharer')
    second = ctx.Process(target=lock_user, args=(str(lock), str(log), 'sh2', True, .2)); second.start()
    wait_for(lambda: any(r['who'] == 'sh2' and r['kind'] == 'got' for r in rows(log)), what='second sharer')  # sharers coexist
    writer = ctx.Process(target=lock_user, args=(str(lock), str(log), 'ex', False, .4)); writer.start()
    wait_for(lambda: any(r['who'] == 'ex' and r['kind'] == 'want' for r in rows(log)), what='writer waiting')
    time.sleep(.3)
    late = ctx.Process(target=lock_user, args=(str(lock), str(log), 'sh3', True, .1)); late.start()
    for p in (first, second, writer, late): p.join(30)
    got = {r['who']: r['t'] for r in rows(log) if r['kind'] == 'got'}
    out = {r['who']: r['t'] for r in rows(log) if r['kind'] == 'released'}
    assert got['ex'] >= out['sh1'] and got['ex'] >= out['sh2']  # exclusive waits for running sharers
    assert got['sh3'] >= out['ex']                               # a new sharer queues behind the waiting writer


def test_P4_exclusive_user_arrives_while_workers_measure(tmp_path, monkeypatch, toy_repo):
    from engine.pipeline_common import file_lock
    from engine.tests.parallel_stubs import record, rows
    state = scenario(tmp_path, 4)
    factory = make_factory(tmp_path, toy_repo, block=[('gcn:p0', 1000, 'bin'), ('gcn:p1', 1000, 'bin')])
    thread, out = in_thread(lambda: run(state, factory, 2, monkeypatch))
    wait_for(lambda: all((tmp_path/'gate'/f'measuring_gcn_p{i}_1000_bin').exists() for i in (0, 1)), what='two sharers')
    def exclusive():
        record(tmp_path/'ex.jsonl', kind='want')
        with file_lock(tmp_path/'fermitools.lock'):
            record(tmp_path/'ex.jsonl', kind='got'); time.sleep(.5)
            record(tmp_path/'ex.jsonl', kind='released')
    ex_thread, _ = in_thread(exclusive)
    time.sleep(.6)
    assert [r['kind'] for r in rows(tmp_path/'ex.jsonl')] == ['want']  # blocked by the measuring workers
    (tmp_path/'gate'/'release').write_text('go')
    ex_thread.join(60); thread.join(120)
    assert out.get('value') == 0, out
    ex = {r['kind']: r['t'] for r in rows(tmp_path/'ex.jsonl')}
    spans, _ = intervals(tmp_path/'log.jsonl')
    assert not any(s['start'] < ex['released'] and s['end'] > ex['got'] for s in spans)
    assert any(s['start'] >= ex['released'] for s in spans)          # workers resumed after it
    first_items = [s for s in spans if s['t_k'] == 1000 and s['oid'] in ('gcn:p0', 'gcn:p1')]
    assert all(s['end'] <= ex['got'] for s in first_items)


# ------------------------------------------------------------------- P5

def archive(tmp_path):
    b = bundle(tmp_path/'archive')
    return dict(ph=b['ph_files'][0], sc=b['sc_files'][0], log=str(tmp_path/'fssc.jsonl'), seconds=1.5)


@pytest.mark.parametrize('bound', [None, 3])
def test_P5_fssc_concurrency_bound_separate_from_workers(tmp_path, monkeypatch, toy_repo, bound):
    from engine.tests.parallel_stubs import rows
    if bound: monkeypatch.setenv('RUBINLAT_FSSC_CONCURRENCY', str(bound))
    else: monkeypatch.delenv('RUBINLAT_FSSC_CONCURRENCY', raising=False)
    state = scenario(tmp_path, 6)
    factory = make_factory(tmp_path, toy_repo, archive=archive(tmp_path))
    assert run(state, factory, 4, monkeypatch) == 0
    log = rows(tmp_path/'fssc.jsonl'); starts = {}
    pairs = []
    for r in log:
        if r['kind'] == 'acquire_start': starts[r['dest']] = r['t']
        else: pairs.append((starts.pop(r['dest']), r['t']))
    assert len(pairs) == 6 and not starts                 # one acquisition per event, reused by its checkpoints
    assert max_overlap(pairs) == (bound or 2)            # bounded, and the bound is actually used
    assert all(i['state'] != 'running' for i in state.items())
    assert {i['outcome'] for i in due(state)} == {'ok'}


# ------------------------------------------------------------------- Parallel P2 findings

def test_V_P1_01_worker_crash_blocks_event_once_per_cycle(tmp_path, monkeypatch, toy_repo):
    """A repeated mid-measure death cannot advance successors or retry in that cycle."""
    from engine.tests.parallel_stubs import rows
    state = scenario(tmp_path, 2)
    factory = make_factory(tmp_path, toy_repo, block=[('gcn:p0', 2000, 'bin')])
    marker = tmp_path/'gate/measuring_gcn_p0_2000_bin'
    killed = []
    try:
        for cycle in range(2):
            thread, out = in_thread(lambda: run(state, factory, 2, monkeypatch))
            wait_for(lambda: marker.exists() and int(marker.read_text()) not in killed,
                     what='new attempt of blocked checkpoint')
            pid = int(marker.read_text()); killed.append(pid)
            os.kill(pid, signal.SIGKILL)
            thread.join(120)
            assert not thread.is_alive() and out.get('value') == 0, out
            mine = [i for i in due(state) if i['orcus_id'] == 'gcn:p0']
            assert [i['t_k'] for i in mine if i['outcome'] == 'ok'] == [1000]
            assert next(i for i in mine if i['t_k'] == 2000)['state'] == 'queued'
            starts = [r['t_k'] for r in rows(tmp_path/'log.jsonl')
                      if r['kind'] == 'start' and r['oid'] == 'gcn:p0' and r['role'] == 'bin']
            assert starts == [1000]+[2000]*(cycle+1)
            assert all(i['outcome'] == 'ok' for i in due(state) if i['orcus_id'] == 'gcn:p1')
    finally:
        (tmp_path/'gate/release').write_text('go')
        if 'thread' in locals(): thread.join(120)
    assert run(state, factory, 2, monkeypatch) == 0
    starts = [r['t_k'] for r in rows(tmp_path/'log.jsonl')
              if r['kind'] == 'start' and r['oid'] == 'gcn:p0' and r['role'] == 'bin']
    assert starts == [1000, 2000, 2000, 2000, 3000, 4000, 5000]
    assert all(i['outcome'] == 'ok' for i in due(state))


def test_V_P1_01_unfinished_worker_result_blocks_successors(tmp_path, monkeypatch, toy_repo):
    """Exceptions that leave the item running use the same release boundary as death."""
    from engine.r5_parallel import Coordinator
    from engine.r5_identity import code_stamp
    state = scenario(tmp_path, 1); state.ready(clock_value())
    item = state.claim()
    c = Coordinator(state.data, state, workers=1, factory=None, autofix=None, repo=toy_repo,
                    startup=code_stamp(toy_repo), client=None, interval=3600, once=True,
                    max_per_cycle=None, clock=lambda: clock_value(), sleep=time.sleep,
                    stop=lambda: False, policies=None, max_cycle_seconds=3600, monotonic=time.monotonic)
    slot = c.slots[0]; slot.item = item
    c.finish(slot, item['id'], dict(processed=0, last_error='stub unexpected exception'))
    c.deadline = time.monotonic()+60
    monkeypatch.setattr(c, 'free', lambda: [slot])
    dispatched = []
    monkeypatch.setattr(c, 'dispatch', lambda slot, row: dispatched.append(row))
    assert c.claim_batch({item['id']}) == (0, True)
    assert dispatched == []
    assert state.get(item['id'])['state'] == 'queued'


def test_V_P1_02_serial_stop_waits_without_recovering_live_worker(tmp_path, monkeypatch, toy_repo):
    import fcntl
    from types import SimpleNamespace
    from engine import r5_daemon as d, r5_parallel as p
    state = scenario(tmp_path, 1); item = state.items()[0]
    state.update(item['id'], 'running')
    stop, waiting = threading.Event(), threading.Event()
    original = p.wait_for_workers
    def wait(data, **kw):
        waiting.set()
        return original(data, **kw)
    monkeypatch.setattr(p, 'wait_for_workers', wait)
    monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND', '["/usr/bin/true"]')
    with (state.data/p.WORKERS_LOCK).open('a') as holder:
        fcntl.flock(holder, fcntl.LOCK_SH)
        thread, out = in_thread(lambda: d.daemon(state.data, workers=1, once=True, client=MockOrcus(),
                                stop=stop.is_set, runner_factory=lambda *a: SimpleNamespace(repo=toy_repo)))
        try:
            assert waiting.wait(30)
            stop.set(); thread.join(30)
            assert not thread.is_alive() and out.get('value') == 0, out
            assert p.workers_alive(state.data)
            assert state.get(item['id'])['state'] == 'running'
        finally:
            stop.set(); thread.join(30)


@pytest.mark.parametrize('active,refused', [(1, 2), (2, 1), (2, 2)])
def test_V_P1_03_refusal_preserves_active_heartbeat(tmp_path, monkeypatch, toy_repo, active, refused):
    from engine.r5_parallel import daemon_lock
    state = scenario(tmp_path, 1)
    heart = state.data/'state/daemon_heartbeat.json'
    content = b'{"active": true, "workers": [{"pid": 12345}]}\n'
    heart.write_bytes(content)
    with daemon_lock(state.data, exclusive=active > 1):
        assert run(state, make_factory(tmp_path, toy_repo), refused, monkeypatch) == 78
    assert heart.read_bytes() == content
    records = [json.loads(s) for s in (state.data/'logs/daemon_refusals.jsonl').read_text().splitlines()]
    assert len(records) == 1 and records[0]['pid'] == os.getpid()
    assert records[0]['exit_code'] == 78 and records[0]['workers'] == refused


@pytest.mark.parametrize('operation', ['daemon', 'schedule'])
def test_V_P1_info_refusal_checks_lock_before_initialize(tmp_path, monkeypatch, toy_repo, operation):
    from engine import r5_daemon as d
    from engine.r5_parallel import daemon_lock
    from engine.pipeline_common import ConfigError, file_lock
    state = scenario(tmp_path, 1)
    monkeypatch.setattr(d, 'initialize', lambda *a: pytest.fail('refusal reached initialize/supervisor.lock'))
    with daemon_lock(state.data, exclusive=True), file_lock(state.data/'state/supervisor.lock'):
        if operation == 'daemon':
            assert run(state, make_factory(tmp_path, toy_repo), 2, monkeypatch) == 78
        else:
            with pytest.raises(ConfigError): d.schedule(state.data, client=MockOrcus())


@pytest.mark.parametrize('shared', [False, True])
def test_V_P1_info_lock_runner_gate_follow_state_root(tmp_path, monkeypatch, toy_repo, shared):
    from engine.r5_runner import R5Runner
    from engine.pipeline_common import file_lock
    from engine.tests.parallel_stubs import Agent
    state = scenario(tmp_path, 1, 'different_data')
    # Assert the path before using it: the negative control must never touch live state.
    live = ROOT/'RubinLAT_data/state'
    before = {p.name: (p.stat().st_size, p.stat().st_mtime_ns) for p in live.iterdir()} if live.exists() else {}
    runner = R5Runner(toy_repo, state, autofix=Agent(), lock_shared=shared)
    assert runner.lock_path == state.data/'state/fermitools.lock'
    with file_lock(runner.lock_path, shared=shared):
        assert runner.lock_path.exists()
        assert (state.data/'state/fermitools.lock.gate').exists()
    after = {p.name: (p.stat().st_size, p.stat().st_mtime_ns) for p in live.iterdir()} if live.exists() else {}
    assert before == after


def test_V_P1_info_lock_query_slots_follow_selected_root(tmp_path, monkeypatch):
    from engine.fssc_rate import query_slot
    from engine.pipeline_common import file_lock
    monkeypatch.setenv('RUBINLAT_FSSC_RATE_STATE', str(tmp_path/'quota_elsewhere/rate.json'))
    data = tmp_path/'selected_data'
    monkeypatch.setenv('RUBINLAT_DATA', str(data))
    # Hold supervisor/daemon/worker and Fermitools locks only inside this scratch root.
    from engine.r5_parallel import daemon_lock, WORKERS_LOCK
    with daemon_lock(data, exclusive=True), file_lock(data/WORKERS_LOCK, shared=True):
        with query_slot() as index:
            assert (data/'state/fssc_rate_slots'/f'slot_{index}.lock').exists()


def test_V_P1_info_lock_acquisition_uses_own_root(tmp_path, monkeypatch, toy_repo):
    from contextlib import contextmanager
    from engine import fssc_rate
    state = scenario(tmp_path, 1, 'actual_data')
    factory = make_factory(tmp_path, toy_repo, archive=archive(tmp_path), render=True, shared=False)
    monkeypatch.setattr(r5_products, 'render', lambda *a, **k: None)
    real_slot = fssc_rate.query_slot
    entered = []
    @contextmanager
    def check_slot(*a, **kw):
        entered.append(kw.get('data'))
        with real_slot(*a, **kw) as index: yield index
    monkeypatch.setattr(fssc_rate, 'query_slot', check_slot)
    runner = factory(state.data, lambda: False)
    runner.run(1)
    assert entered == [state.data]
    assert state.items()[0]['outcome'] == 'ok'


def test_P5_busy_slots_defer_as_rate_limited(tmp_path, monkeypatch, toy_repo):
    import fcntl
    from engine.r5_runner import R5Runner
    from engine.tests.parallel_stubs import Factory
    monkeypatch.setattr(r5_products, 'render', lambda *a, **k: None)
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '0')
    state = scenario(tmp_path, 1)
    factory = make_factory(tmp_path, toy_repo, archive=dict(archive(tmp_path), remaining=.4), render=True, shared=False)
    slots = state.data/'state/fssc_rate_slots'; slots.mkdir(parents=True, exist_ok=True)
    held = [open(slots/f'slot_{i}.lock', 'a') for i in range(2)]
    for h in held: fcntl.flock(h, fcntl.LOCK_EX)
    try:
        runner = factory(state.data, lambda: False)
        runner.run(1)
    finally:
        for h in held: h.close()
    item = state.items()[0]
    assert item['state'] == 'waiting_data' and item['outcome'] == 'rate_limited' and item['attempts'] == 0
    assert not (tmp_path/'fssc.jsonl').exists()


# ------------------------------------------------------------------- P6

def test_P6_run_directories_and_pfiles_never_collide(tmp_path, monkeypatch, toy_repo):
    state = scenario(tmp_path, 4)
    assert run(state, make_factory(tmp_path, toy_repo, pfiles=True), 3, monkeypatch) == 0
    from engine.tests.parallel_stubs import rows
    starts = [r for r in rows(tmp_path/'log.jsonl') if r['kind'] == 'start']
    assert len(starts) == 4*5*2
    assert len({r['run'] for r in starts}) == len(starts)
    assert len({r['pfiles'] for r in starts}) == len(starts) and all(r['pfiles'].startswith(str(Path(r['run']).parent)) for r in starts)
    heart = json.loads((state.data/'state/daemon_heartbeat.json').read_text())
    assert heart['workers_configured'] == 3 and len(heart['workers']) == 3 and heart['in_flight'] == 0
    assert sum(w['items_done'] for w in heart['workers']) == 4*5 and heart['fssc_concurrency'] == 2


def test_P6_sigterm_drains_in_flight_and_claims_nothing_new(tmp_path, toy_repo):
    state = scenario(tmp_path, 4)
    factory = make_factory(tmp_path, toy_repo, block=[('gcn:p0', 1000, 'bin'), ('gcn:p1', 1000, 'bin')])
    code, pids = coordinator_with_signals(tmp_path, state, factory, signals=1)
    assert code == 0 and all(pid_gone(p) for p in pids)
    rows = {(i['orcus_id'], i['t_k']): i for i in state.items()}
    assert not any(i['state'] == 'running' for i in rows.values())
    spans, open_ = intervals(tmp_path/'log.jsonl')
    assert sorted({(s['oid'], s['t_k']) for s in spans}) == [('gcn:p0', 1000), ('gcn:p1', 1000)]
    assert rows[('gcn:p0', 1000)]['outcome'] == rows[('gcn:p1', 1000)]['outcome'] == 'ok'


def test_P6_second_signal_aborts_and_requeues(tmp_path, toy_repo):
    state = scenario(tmp_path, 3)
    factory = make_factory(tmp_path, toy_repo, block=[('gcn:p0', 1000, 'bin'), ('gcn:p1', 1000, 'bin')])
    code, pids = coordinator_with_signals(tmp_path, state, factory, signals=2, release=False)
    assert code == 0 and all(pid_gone(p) for p in pids)
    rows = {(i['orcus_id'], i['t_k']): i for i in state.items()}
    assert rows[('gcn:p0', 1000)]['state'] == rows[('gcn:p1', 1000)]['state'] == 'queued'
    assert not any(i['state'] == 'running' for i in rows.values())


def coordinator_with_signals(tmp_path, state, factory, signals, release=True):
    spec = dict(data=str(state.data), workers=2, once=False, interval=3600, factory=pickle.dumps(factory).hex(),
                exit=str(tmp_path/'exit'))
    (tmp_path/'spec.json').write_text(json.dumps(spec))
    env = dict(os.environ, RUBINLAT_AUTOFIX_COMMAND='["/usr/bin/true"]', RUBINLAT_R5_MIN_FREE_GB='0')
    log = (tmp_path/'coordinator.log').open('w')
    proc = subprocess.Popen([sys.executable, '-B', '-m', 'engine.tests.parallel_stubs', str(tmp_path/'spec.json')],
                            cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT)
    try:
        markers = [tmp_path/'gate'/f'measuring_gcn_p{i}_1000_bin' for i in (0, 1)]
        wait_for(lambda: all(m.exists() for m in markers), what='two blocked workers')
        pids = [int(m.read_text()) for m in markers]
        for _ in range(signals):
            proc.send_signal(signal.SIGTERM); time.sleep(.5)
        if release: (tmp_path/'gate'/'release').write_text('go')
        proc.wait(60)
    finally:
        if proc.poll() is None: proc.kill()
    return int((tmp_path/'exit').read_text()), pids


def test_P6_cleanup_sweep_skips_in_flight_events(tmp_path):
    from engine.r5_safety import cleanup_sweep
    state = scenario(tmp_path, 2)
    files = {}
    for item in state.items():
        if item['t_k'] != 1000: continue
        p = state.data/'r5_runs'/str(item['id'])/'a'/'bin_pfiles'/'gtselect.par'
        p.parent.mkdir(parents=True); p.write_text('x'); files[item['orcus_id']] = p
    cleanup_sweep(state.data, state, exclude={'gcn:p0'})
    assert files['gcn:p0'].exists() and not files['gcn:p1'].exists()


def test_P6_reconcile_skips_and_later_runs_in_flight_events(tmp_path):
    from engine import r5_daemon as d
    state = scenario(tmp_path, 2)
    for i in range(2):
        t = target(f'gcn:p{i}'); t.ra += 1.  # moved: a new anchor revision when reconciled
        state.snapshot(t, asdict(t), T0+2000001)
    d.reconcile_events(state, exclude={'gcn:p0'}, now=clock_value())
    assert state.anchor('gcn:p0')['revision'] == 1 and state.anchor('gcn:p1')['revision'] == 2
    d.reconcile_events(state, only={'gcn:p0'}, now=clock_value())
    assert state.anchor('gcn:p0')['revision'] == 2


def test_P6_autofix_merge_waits_for_quiescence(tmp_path, toy_repo, monkeypatch):
    from engine.r5_parallel import autofix_tick
    from engine.r5_runner import R5AutoFix
    state = scenario(tmp_path, 1)
    fix = R5AutoFix(toy_repo, state, agent_command=['/usr/bin/true'])
    bundle_dir = tmp_path/'incident'; bundle_dir.mkdir(); (bundle_dir/'agent_done.json').write_text('{"returncode": 0}')
    with state.connect() as db:
        db.execute('INSERT INTO incidents VALUES (?,?,?,?,?,?)', ('i1', 'sig', 'agent_started', 'CODE', time.time(),
                   json.dumps(dict(owner='r5', bundle=str(bundle_dir), pid=os.getpid(), base_sha='x'))))
    merged = []
    monkeypatch.setattr(R5AutoFix, 'verify_and_merge', lambda self, incident, merge=True: merged.append(incident['id']))
    assert autofix_tick(fix, quiescent=False) is True and merged == []
    assert autofix_tick(fix, quiescent=True) is False and merged == ['i1']


# ------------------------------------------------------------------- P7

def test_P7_code_change_stops_claims_and_in_flight_finish(tmp_path, monkeypatch, toy_repo):
    state = scenario(tmp_path, 4)
    factory = make_factory(tmp_path, toy_repo, block=[('gcn:p0', 1000, 'bin'), ('gcn:p1', 1000, 'bin')])
    thread, out = in_thread(lambda: run(state, factory, 2, monkeypatch))
    wait_for(lambda: all((tmp_path/'gate'/f'measuring_gcn_p{i}_1000_bin').exists() for i in (0, 1)), what='two blocked')
    (toy_repo/'engine/ledger.py').write_text('def calculate(value):\n    return 20 / int(value)\n')
    (tmp_path/'gate'/'release').write_text('go')
    thread.join(120)
    assert out.get('value') == 75, out
    spans, _ = intervals(tmp_path/'log.jsonl')
    assert sorted({(s['oid'], s['t_k']) for s in spans}) == [('gcn:p0', 1000), ('gcn:p1', 1000)]
    assert not any(i['state'] == 'running' for i in state.items())
    assert json.loads((state.data/'state/daemon_heartbeat.json').read_text())['restart_required'] is True


def test_P7_disk_low_stops_claims_and_in_flight_finish(tmp_path, monkeypatch, toy_repo):
    from engine import r5_safety
    state = scenario(tmp_path, 4)
    flag = tmp_path/'disk_low'
    real = r5_safety.disk_status
    def disk_status(data):
        info = real(data)
        return dict(info, disk_low=flag.exists())
    monkeypatch.setattr(r5_safety, 'disk_status', disk_status)
    factory = make_factory(tmp_path, toy_repo, block=[('gcn:p0', 1000, 'bin'), ('gcn:p1', 1000, 'bin')])
    thread, out = in_thread(lambda: run(state, factory, 2, monkeypatch))
    wait_for(lambda: all((tmp_path/'gate'/f'measuring_gcn_p{i}_1000_bin').exists() for i in (0, 1)), what='two blocked')
    flag.write_text('low'); (tmp_path/'gate'/'release').write_text('go')
    thread.join(120)
    assert out.get('value') == 0, out
    spans, _ = intervals(tmp_path/'log.jsonl')
    assert sorted({(s['oid'], s['t_k']) for s in spans}) == [('gcn:p0', 1000), ('gcn:p1', 1000)]
    assert not any(i['state'] == 'running' for i in state.items())
    assert json.loads((state.data/'state/daemon_heartbeat.json').read_text())['disk_low'] is True
    flag.unlink()
    assert run(state, factory, 2, monkeypatch) == 0
    assert {i['outcome'] for i in due(state)} == {'ok'}
