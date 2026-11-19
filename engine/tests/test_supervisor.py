from dataclasses import asdict
from pathlib import Path
import csv
import json
import sys
import pytest
import requests
from engine.connector import AlertTarget
from engine.fetch import mjd_to_met
from engine.ledger import Ledger
from engine.pipeline_common import InfraError
from engine.pipeline_stages import plan_window
from engine.results import append_result
from engine.supervisor import Supervisor, failure_category


def target(channel='sn', name='12345'):
    return AlertTarget(name, 100, 40, 58000, channel, 'orcus', '', origin='orcus', orcus_id=name)


class NoAgent:
    def __init__(self):
        self.calls = []
    def tick(self):
        pass
    def open(self, *args):
        self.calls.append(args)


class Stages:
    def __init__(self, fail=None, exc=None, prep_status='ok'):
        self.calls, self.fail, self.exc, self.prep_status = [], fail, exc, prep_status
    def call(self, stage):
        self.calls.append(stage)
        if self.fail == stage:
            raise self.exc
    def connector(self, item):
        self.call('connector')
        return AlertTarget(**item['payload'])
    def fetch(self, ctx):
        self.call('fetch')
        ctx['input_paths'] = ['/fixture/ph_list.txt', '/fixture/ft2.fits']
        return {}
    def prep(self, ctx):
        self.call('prep')
        assert ctx['name'] == 'DIA12345'
        return {'status': self.prep_status, 'n_events': 0}
    def search(self, ctx):
        self.call('search')
        return dict(likelihood={'ts': 0, 'index': -2, 'flux': None, 'upper_limit': None,
                                'fit_status': 4, 'ul_status': 'failed: diagnostic'},
                    triplet={'best_multiplet': 2, 'n_photons': 2}, refined={'error': 'TS map issue'})
    def report(self, ctx):
        self.call('report')


def test_window_equivalence_and_time_anchor():
    from astropy.time import Time
    anchor = float(Time('2009-09-02T11:05:08.31', scale='utc').mjd)
    assert mjd_to_met(anchor) == pytest.approx(273582310.31, abs=1e-5)
    t = target('grb')
    t0 = mjd_to_met(t.t0_mjd)
    p = plan_window(t, now=t0 + 100000)
    assert p['met_start'] == t0 - 300 and p['met_stop'] == t0 + 1000 and p['radius'] == 12
    assert not plan_window(t, now=t0 + 1000 + 43200 - 1)['ready']
    sn = plan_window(target(), now=t0 + 2 * 86400)
    assert sn['met_start'] == t0 and sn['met_stop'] == t0 + 1.5 * 86400 and sn['radius'] == 15
    assert plan_window(target(), now=t0 + 400 * 86400)['met_stop'] == t0 + 365 * 86400
    assert not plan_window(target(), now=t0 + 86400)['ready']


def test_dry_run_never_fetches_or_loads_fermitools(toy_repo):
    ledger, stages = Ledger(toy_repo / 'RubinLAT_data'), Stages()
    row = ledger.add(target())
    before_modules = set(sys.modules)
    plans = Supervisor(toy_repo, ledger, stages=stages, autofix=NoAgent()).run(3, dry_run=True)
    assert len(plans) == 1 and plans[0]['dry_run']
    assert stages.calls == ['connector']
    assert not {'GtApp', 'pyLikelihood', 'engine.prep', 'engine.rubinlat_search'} & (set(sys.modules) - before_modules)
    assert ledger.get(row['id'])['state'] == 'new'
    assert not (ledger.data / 'results/results.csv').exists()


def test_science_outcomes_are_results_and_csv_is_idempotent(toy_repo):
    ledger, stages, agent = Ledger(toy_repo / 'RubinLAT_data'), Stages(), NoAgent()
    row = ledger.add(target())
    supervisor = Supervisor(toy_repo, ledger, stages=stages, autofix=agent)
    assert supervisor.run(1)['processed'] == 1
    assert stages.calls == ['connector', 'fetch', 'prep', 'search', 'report']
    assert agent.calls == []
    assert ledger.get(row['id'])['state'] == 'done'
    result = ledger.get(row['id'])['result']
    assert result['refined']['error'] == 'TS map issue'
    with (ledger.data / 'results/results.csv').open() as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 1 and rows[0]['fit_status'] == '4' and rows[0]['Γ'] == '2'
    ledger.update(row['id'], 'queued')  # simulate crash after CSV fsync but before ledger completion
    supervisor.run(1)
    assert len((ledger.data / 'results/results.csv').read_text().splitlines()) == 2
    events = [json.loads(s) for s in (ledger.data / 'logs/pipeline_events.jsonl').read_text().splitlines()]
    assert len(events) == 20
    assert all(set(('time', 'item', 'stage', 'duration', 'status', 'git_sha')) <= e.keys() for e in events)


@pytest.mark.parametrize('stage', ['connector', 'fetch', 'prep', 'search', 'report'])
def test_each_stage_code_failure_routes_incident(toy_repo, stage):
    ledger, agent = Ledger(toy_repo / 'RubinLAT_data'), NoAgent()
    row = ledger.add(target())
    stages = Stages(fail=stage, exc=ValueError('deliberate bug'))
    Supervisor(toy_repo, ledger, stages=stages, autofix=agent).run(1)
    assert len(agent.calls) == 1 and agent.calls[0][1] == stage
    assert stages.calls[-1] == stage


@pytest.mark.parametrize('exc', [InfraError('LAT pending'), requests.Timeout('network'),
                                requests.HTTPError('503'), SystemExit(2)])
def test_infra_backoff(toy_repo, exc):
    ledger, agent = Ledger(toy_repo / 'RubinLAT_data'), NoAgent()
    row = ledger.add(target())
    stages = Stages(fail='fetch', exc=exc)
    supervisor = Supervisor(toy_repo, ledger, stages=stages, autofix=agent)
    supervisor.run(1)
    assert ledger.get(row['id'])['state'] == 'failed_infra'
    assert ledger.get(row['id'])['retry_at'] is not None
    assert supervisor.run(1)['processed'] == 0
    assert not agent.calls


def test_no_photons_is_recorded(toy_repo):
    ledger, stages, agent = Ledger(toy_repo / 'RubinLAT_data'), Stages(prep_status='FAIL_too_few_events'), NoAgent()
    row = ledger.add(target())
    Supervisor(toy_repo, ledger, stages=stages, autofix=agent).run(1)
    assert ledger.get(row['id'])['state'] == 'done'
    assert 'search' not in stages.calls
    assert ledger.get(row['id'])['result']['prep_status'] == 'FAIL_too_few_events'
    assert not agent.calls


def test_result_header_fails_closed(tmp_path):
    path = tmp_path / 'results/results.csv'
    path.parent.mkdir()
    path.write_text('wrong,header\n')
    with pytest.raises(ValueError, match='header'):
        append_result(tmp_path, target(), {'window_label': 'sn'}, {}, 'sha', tmp_path)
    assert path.read_text() == 'wrong,header\n'


def test_poll_twice_and_pending_photometry(toy_repo):
    ledger = Ledger(toy_repo / 'RubinLAT_data')
    supervisor = Supervisor(toy_repo, ledger, autofix=NoAgent())
    supervisor.ingest('12345', target)
    supervisor.ingest('12345', target)
    assert len(ledger.items()) == 1
    t = target(name='empty')
    t.t0_mjd = None
    row = supervisor.ingest('empty', lambda: t)
    assert row['state'] == 'waiting_data'
