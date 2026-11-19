import json
from engine import pipeline_config as config
from engine import rubinlat_orcus as cli
from engine.tests.test_orcus import Response


def test_cli_poll_twice_and_dry_run_with_mock_http(toy_repo, monkeypatch, capsys):
    monkeypatch.setattr(config, 'REPO', toy_repo)
    monkeypatch.setenv('ORCUS_TOKEN', 'offline-test-token')
    calls = []
    def get(url, **kwargs):
        calls.append(url)
        if url.endswith('/api/sources'):
            assert kwargs['params']['group_ids'] == '13'
            return Response({'sources': [{'id': '12345'}], 'totalMatches': 1})
        if url.endswith('/photometry'):
            return Response([{'mjd': 58000, 'mag': 19}])
        if url.endswith('/api/sources/12345'):
            return Response({'ra': 100, 'dec': 40, 'groups': [{'id': 13}], 'classifications': []})
        if url.endswith('/api/gcn_event'):
            return Response({'totalMatches': 2, 'events': [
                {'id': 1, 'dateobs': '2020-01-01T00:00:00', 'localizations': [{'name': '1_2_0.5'}]},
                {'id': 2, 'dateobs': '2020-01-01T00:00:00', 'localizations': [{'name': '1_2_35'}]}]})
        raise AssertionError(url)
    monkeypatch.setattr('requests.get', get)
    assert cli.main(['poll', '--groups', '13']) == 0
    assert json.loads(capsys.readouterr().out)['counts'] == {'new': 2}
    assert cli.main(['poll', '--groups', '13']) == 0
    assert json.loads(capsys.readouterr().out)['counts'] == {'new': 2}
    count = len(calls)
    assert cli.main(['run', '--dry-run', '--max', '3']) == 0
    plans = json.loads(capsys.readouterr().out)
    assert len(plans) == 2 and all(p['dry_run'] for p in plans)
    assert len(calls) == count
    cli.main(['status'])
    assert json.loads(capsys.readouterr().out) == {'new': 2}
    cli.main(['incidents'])
    assert json.loads(capsys.readouterr().out) == []
