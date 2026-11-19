"""Shared, locked FSSC submit quota; both legacy and R5 use this boundary.
R5 acquisitions also take one of FSSC_CONCURRENCY query slots (parallel workers)."""
from contextlib import contextmanager
from pathlib import Path
import fcntl
import json
import os
import time
try:
    from engine.pipeline_common import file_lock,write_json
except ImportError:  # legacy script mode
    from pipeline_common import file_lock,write_json


def reserve(path=None, *, clock=time.time, sleep=time.sleep, blocking=True):
    if path is None:
        path=Path(os.environ.get('RUBINLAT_FSSC_RATE_STATE',str(Path.home()/'.rubinlat/fssc_rate.json')))
    path=Path(path)
    while True:
        with file_lock(path.with_suffix('.lock')):
            now=clock()
            stamps=json.loads(path.read_text()).get('submits',[]) if path.exists() else []
            stamps=[x for x in stamps if x>now-3600]
            delay=max(0.,(stamps[-1]+30-now) if stamps else 0.,
                      (stamps[-60]+3600-now) if len(stamps)>=60 else 0.)
            if delay<=0:
                write_json(path,dict(submits=stamps+[now]));return now
            if not blocking: return now+delay
        sleep(min(delay,30.))


class SlotBusy(Exception):
    """Every FSSC query slot stayed busy for the whole waiting budget."""


@contextmanager
def query_slot(limit=None, *, path=None, data=None, stop=lambda: False, budget=120., sleep=time.sleep, monotonic=time.monotonic):
    """At most `limit` concurrent queries per data root across processes.
    Explicit `path` selects an alternative slot namespace; the per-user submit
    quota in reserve() is independent and unchanged."""
    try:
        from engine.pipeline_config import fssc_concurrency, data_root
    except ImportError:  # legacy script mode
        from pipeline_config import fssc_concurrency, data_root
    limit=fssc_concurrency(limit)
    if path is None:
        path=Path(data if data is not None else data_root())/'state/fssc_rate.json'
    directory=Path(path).with_name(Path(path).stem+'_slots'); directory.mkdir(parents=True,exist_ok=True)
    start=monotonic()
    while True:
        for index in range(limit):
            handle=(directory/f'slot_{index}.lock').open('a')
            try: fcntl.flock(handle,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError:
                handle.close(); continue
            try: yield index
            finally:
                fcntl.flock(handle,fcntl.LOCK_UN); handle.close()
            return
        if stop() or monotonic()-start>=budget: raise SlotBusy(f'all {limit} FSSC query slots busy')
        sleep(.25)
