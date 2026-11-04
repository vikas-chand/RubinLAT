"""Shared fakes for acquisition repros: a real FSSC object with a fake HTTP session and a
patched astroquery submit (so the real fssc_rate.reserve quota path is exercised)."""
from types import SimpleNamespace
import json
from engine.r5_data import FSSC, Acquisitions
from engine.r5_runner import R5Runner, FollowupStages
from engine.r5_policy import wall_from_met
from engine.tests.test_r5 import NoAgent, T0


class Clock:
    def __init__(self, wall, mono=0.):
        self.wall = wall; self.mono = mono
    def time(self): return self.wall
    def monotonic(self): return self.mono
    def sleep(self, s): self.mono += s; self.wall += s


def fake_fssc(monkeypatch, clock, pages):
    """pages(url) -> (status, text, content). Records each astroquery submit."""
    submits = []
    from astroquery.fermi import FermiLATClass
    def query_object_async(self, coord, **kw):
        submits.append(kw)
        return 'https://fermi.gsfc.nasa.gov/cgi-bin/LAT/QueryResults.cgi?id=Q%d' % len(submits)
    monkeypatch.setattr(FermiLATClass, 'query_object_async', query_object_async)
    class Session:
        def __init__(self): self.gets = []
        def request(self, method, url, **kw):
            self.gets.append(url)
            status, text, content = pages(url)
            return SimpleNamespace(url=url, status_code=status, history=[], text=text, content=content,
                                   headers={})
    f = FSSC(session=Session(), sleep=clock.sleep, clock=clock.time)
    return f, submits


def runner(tmp_path, toy_repo, state, fetcher, run_clock):
    stages = FollowupStages(state.data, acquisitions=Acquisitions(state.data, fetcher), repo=toy_repo)
    return R5Runner(toy_repo, state, stages=stages, autofix=NoAgent(), clock=run_clock,
                    lock_path=tmp_path/'fermi.lock')


def quota(path):
    try: return json.loads(open(path).read())['submits']
    except FileNotFoundError: return []
