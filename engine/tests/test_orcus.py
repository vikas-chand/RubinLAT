from dataclasses import asdict
import json
import threading
import time
import pytest
import requests
from engine.connector import AlertTarget
from engine.orcus import OrcusClient, classify_channel, gcn_target, load_token, photometry_summary
from engine.pipeline_common import InfraError, redact


@pytest.mark.parametrize('classes,tags,expected', [
    ([], [], 'sn'), ([{'classification': 'SN Ia'}], [], 'sn'),
    ([{'classification': 'GRB'}], [], 'grb'), ([], ['AFTERGLOW'], 'grb'),
    ([], [{'name': 'orphan candidate'}], 'grb'), ([{'classification': 'fast'}], [], 'sn'),
    ([{'classification': 'kilonova'}], [], 'sn')])
def test_classifier(classes, tags, expected):
    assert classify_channel(classes, tags) == expected


@pytest.mark.parametrize('radius,expected', [(0, 'grb'), (1, 'grb'), (1.01, None),
                                            (35.05, None), (-1, None), (None, None), (float('nan'), None)])
def test_gcn_classifier(radius, expected):
    assert classify_channel(gcn=True, error_radius_deg=radius) == expected


def test_photometry():
    points = [dict(mjd=59003, mag=17, filter='r', instrument_name='ZTF'),
              dict(mjd=59000, mag=19, filter='g', instrument_name='ZTF'),
              dict(mjd=58999, mag=None, limiting_mag=20, instrument_name='ATLAS'),
              dict(mjd=58998, mag=None, limiting_mag=21),
              dict(mjd=59001, mag=None, limiting_mag=21),
              dict(mjd=None, mag=15), dict(mjd=59004, mag='nan')]
    result = photometry_summary(points)
    assert result['first_det_mjd'] == 59000
    assert result['t_last_nondet_mjd'] == 58999
    assert result['peak']['mag'] == 17
    assert result['instruments'] == ['ATLAS', 'ZTF']
    assert photometry_summary([dict(mjd=1, mag=None)])['first_det_mjd'] is None


class Response:
    def __init__(self, data, status=200, headers=None):
        self.data, self.status_code, self.headers = data, status, headers or {}
    def json(self):
        return {'status': 'success', 'data': self.data}


def test_mock_http_pagination_cache_and_target(tmp_path):
    calls = []
    def get(url, **kwargs):
        calls.append((url, kwargs))
        assert kwargs['allow_redirects'] is False
        assert kwargs['headers']['Authorization'] == 'token dummy-test-token'
        if url.endswith('/photometry'):
            return Response([dict(mjd=60000, mag=19, instrument_name='ZTF')])
        if url.endswith('/api/sources/A'):
            return Response(dict(ra=12, dec=-5, redshift=0.1, groups=[{'id': 13}],
                                 classifications=[{'classification': 'afterglow'}], tns_name='ATx'))
        if url.endswith('/api/gcn_event'):
            return Response({'events': [{'dateobs': '2020-01-01T00:00:00'}], 'totalMatches': 1})
        page = kwargs['params']['pageNumber']
        assert kwargs['params']['group_ids'] == '13,12'
        assert kwargs['params']['savedAfter'] == '2026-01-01'
        assert 'includeClassifications' not in kwargs['params']
        return Response(dict(sources=[{'id': 'A' if page == 1 else 'B'}], totalMatches=2))
    client = OrcusClient('dummy-test-token', data=tmp_path, get=get)
    assert len(client.list_sources([13, 12], '2026-01-01')) == 2
    target = client.source_target('A')
    assert (target.channel, target.orcus_id, target.origin, target.redshift, target.group_ids) == (
        'grb', 'A', 'orcus', 0.1, [13])
    count = len(calls)
    assert asdict(client.source_target('A')) == asdict(target)
    assert len(calls) == count
    assert len(client.list_gcn_events()) == 1
    assert 'dummy-test-token' not in ''.join(p.read_text() for p in tmp_path.rglob('*.json'))
    # Existing positional constructors remain valid and mutable defaults are independent.
    old = AlertTarget('x', 1, 2, 59000, 'sn', 'fink', '')
    old.classifications.append('x')
    assert target.classifications != old.classifications


def test_polite_retry_and_no_secret_in_errors(tmp_path):
    calls, sleeps = [], []
    def get(url, **kwargs):
        calls.append(url)
        if len(calls) == 1:
            return Response({}, 429, {'Retry-After': '3'})
        raise requests.ConnectionError('Authorization: token synthetic-secret')
    client = OrcusClient('synthetic-secret', data=tmp_path, get=get, sleep=sleeps.append)
    with pytest.raises(InfraError) as error:
        client.get_source('A')
    assert len(calls) == 3 and sleeps == [3, 2]
    assert 'synthetic-secret' not in str(error.value)
    assert 'synthetic-secret' not in redact(str(error.value.__context__))


def test_http_400_not_retried(tmp_path):
    calls = []
    def get(*args, **kwargs):
        calls.append(1)
        return Response({}, 400)
    with pytest.raises(InfraError, match='400'):
        OrcusClient('fake', get=get, data=tmp_path).list_sources()
    assert len(calls) == 1


def test_thread_pool_capped_at_four(tmp_path):
    lock = threading.Lock()
    active = peak = 0
    client = OrcusClient('fake', data=tmp_path, workers=100)
    def target(oid):
        nonlocal active, peak
        with lock:
            active += 1
            peak = max(active, peak)
        time.sleep(.01)
        with lock:
            active -= 1
        return oid
    client.source_target = target
    assert len(list(client.resolve_sources([{'id': i} for i in range(12)]))) == 12
    assert 1 < peak <= 4


def test_gcn_localization():
    event = dict(id=7, dateobs='2020-01-01T00:00:00', aliases=['GRB'], tags=[],
                 localizations=[{'localization_name': '320.88330_38.11670_35.05000'},
                                {'localization_name': '320.88330_38.11670_0.50000'}])
    target = gcn_target(event)
    assert target.channel == 'grb' and target.meta['error_radius_deg'] == .5
    assert target.orcus_id == 'gcn:7'
    assert target.t0_mjd == 58849
    assert gcn_target({**event, 'localizations': [{'name': 'unknown_skymap.fits'}]}) is None


def test_env_file_without_loading_other_secrets(tmp_path, monkeypatch):
    env = tmp_path / '.env'
    env.write_text('OTHER_TOKEN=do-not-load\nORCUS_TOKEN="synthetic-credential"\n')
    monkeypatch.setenv('RUBINLAT_ENV_FILE', str(env))
    assert load_token() == 'synthetic-credential'
    assert redact('synthetic-credential') == '[REDACTED]'
