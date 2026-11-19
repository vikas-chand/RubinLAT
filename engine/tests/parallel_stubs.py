"""Picklable stub workers and a subprocess coordinator for the parallel-round tests.

No Fermitools and no network: measurements and products are stubs that log
their intervals; acquisitions are a prepared bundle or an archive double.
"""
from pathlib import Path
import fcntl
import json
import os
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path: sys.path.insert(0, str(ROOT))


def record(path, **row):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    with open(str(path)+'.lock', 'a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        try:
            with open(path, 'a') as stream:
                stream.write(json.dumps(dict(row, pid=os.getpid(), t=time.time()))+'\n')
        finally: fcntl.flock(lock, fcntl.LOCK_UN)


def rows(path):
    path = Path(path)
    return [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []


class Agent:
    """Picklable NoAgent: an incident would be a test failure."""
    def __init__(self): self.launches = 0
    def tick(self): pass
    def open(self, *a, **kw):
        self.launches += 1
        raise AssertionError('unexpected agent')


class Stages:
    """MockStages over a prepared bundle; measure logs [start, end] and can block."""
    def __init__(self, bundle, log, seconds=.05, gate=None, block=(), fetcher=None, data=None, pfiles=False):
        self.bundle_path, self.log, self.seconds, self.pfiles = bundle, log, seconds, pfiles
        self.gate, self.block = gate, set(map(tuple, block))
        self.acquisitions = None
        if fetcher is not None:
            from engine.r5_data import Acquisitions
            self.acquisitions = Acquisitions(data, fetcher)

    def fetch(self, item, anchor, snapshot_met, now_met):
        if self.acquisitions is not None:
            bundle = self.acquisitions.obtain(item, anchor, snapshot_met, now_met)
            return bundle
        return json.loads(Path(self.bundle_path).read_text())

    def measure(self, event, plan, role, bundle, live, run, *, lock_held):
        assert lock_held
        if self.pfiles:  # as FollowupStages.measure: process-global PFILES per run
            from engine.rubinlat_search import fermi_env
            fermi_env(pfiles_dir=run.parent/(role+'_pfiles'))
        run.mkdir(parents=True)
        key = dict(oid=event['orcus_id'], t_k=plan['t_k'], role=role)
        record(self.log, kind='start', run=str(run), pfiles=os.environ.get('PFILES'), **key)
        if (event['orcus_id'], plan['t_k'], role) in self.block or ('*', plan['t_k'], role) in self.block:
            marker = Path(self.gate)/f"measuring_{event['orcus_id'].replace(':', '_')}_{plan['t_k']}_{role}"
            marker.write_text(str(os.getpid()))
            while not (Path(self.gate)/'release').exists(): time.sleep(.02)
        time.sleep(self.seconds)
        record(self.log, kind='end', **key)
        return dict(outcome='ok', TS_g2=1, photon_flux=1e-8, ul95_profile=3e-8, fit_qc={'status': 'PASS'},
                    livetime=live, exposure=200, recipe=plan['windows'][role]['recipe']['name'])

    def product(self, product, event, run, out, summary, *, lock_held):
        assert lock_held
        return dict(counts=1), []


class SlowArchive:
    """Archive double whose acquire lasts `seconds` and logs concurrency."""
    def __init__(self, ph, sc, clock, log, seconds=.4, remaining=None):
        self.ph, self.sc, self.clock, self.log, self.seconds = ph, sc, clock, log, seconds
        self.stop = lambda: False
        if remaining is not None: self.remaining = lambda: remaining

    def acquire(self, query, dest):
        from engine.tests.phase3_archive import MockFSSC
        record(self.log, kind='acquire_start', dest=str(dest))
        time.sleep(self.seconds)
        receipt = MockFSSC(self.ph, self.sc, self.clock, latency=0).acquire(query, dest)
        record(self.log, kind='acquire_end', dest=str(dest))
        return receipt


class Factory:
    """Picklable worker factory: a real R5Runner with stub stages."""
    def __init__(self, repo, bundle, log, lock_path, clock, *, seconds=.05, gate=None, block=(),
                 render=False, archive=None, crash=None, shared=True, pfiles=False):
        self.repo, self.bundle, self.log, self.lock_path, self.clock = str(repo), str(bundle), str(log), str(lock_path), clock
        self.seconds, self.gate, self.block, self.render = seconds, gate, [list(b) for b in block], render
        self.archive, self.crash, self.shared, self.pfiles = archive, crash, shared, pfiles

    def __call__(self, data, stop):
        from engine import r5_products
        from engine.r5_runner import R5Runner
        from engine.r5_state import R5State
        if not self.render: r5_products.render = lambda *a, **k: None
        if self.crash: raise RuntimeError(self.crash)
        fetcher = None
        if self.archive:
            fetcher = SlowArchive(self.archive['ph'], self.archive['sc'], self.clock_met, self.archive['log'],
                                  self.archive.get('seconds', .4), self.archive.get('remaining'))
        stages = Stages(self.bundle, self.log, self.seconds, self.gate, self.block, fetcher=fetcher, data=data,
                        pfiles=self.pfiles)
        return R5Runner(Path(self.repo), R5State(data), stages=stages, autofix=Agent(), stop=stop,
                        clock=self.clock, lock_path=self.lock_path, lock_shared=self.shared)

    def clock_met(self):
        from engine.r5_policy import met_from_wall
        return met_from_wall(self.clock())


def claim_all(data, gate, name):
    """Claim, one item per event (exclude_orcus), until nothing is left for this claimer;
    start together with the other claimer processes."""
    from engine.r5_state import R5State
    state = R5State(data); Path(gate, 'ready_'+name).write_text('1'); claimed = []
    while not Path(gate, 'go').exists(): time.sleep(.01)
    while True:
        item = state.claim(exclude_orcus={oid for _, oid in claimed})
        if item is None: break
        claimed.append((item['id'], item['orcus_id'])); time.sleep(.01)
    Path(gate, 'claimed_'+name).write_text(json.dumps(claimed))


def hold_workers_lock(data, ready, done):
    from engine.r5_parallel import WORKERS_LOCK
    with open(Path(data)/WORKERS_LOCK, 'a') as handle:
        fcntl.flock(handle, fcntl.LOCK_SH); ready.set(); done.wait(60)


def lock_user(lock, log, who, shared, hold):
    from engine.pipeline_common import file_lock
    record(log, who=who, kind='want')
    with file_lock(lock, shared=shared):
        record(log, who=who, kind='got'); time.sleep(hold)
        record(log, who=who, kind='released')


class Orcus:
    workers = 1
    def list_sources(self, *a): return []
    def list_gcn_events(self): return []


def coordinator(argv):
    """python -m engine.tests.parallel_stubs <spec.json>: a daemon in its own process."""
    import pickle
    from engine.r5_daemon import daemon
    spec = json.loads(Path(argv[0]).read_text())
    factory = pickle.loads(bytes.fromhex(spec['factory']))
    code = daemon(spec['data'], workers=spec['workers'], once=spec.get('once', False),
                  interval=spec.get('interval', 3600), max_cycle_seconds=spec.get('max_cycle_seconds', 3600),
                  client=Orcus(), worker_factory=factory, autofix=Agent(), clock=factory.clock)
    Path(spec['exit']).write_text(str(code))
    return code


if __name__ == '__main__':
    sys.exit(coordinator(sys.argv[1:]))
