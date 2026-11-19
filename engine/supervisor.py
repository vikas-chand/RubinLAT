"""Single-stage failure boundaries and a restartable, serialized queue runner."""
from dataclasses import asdict
from pathlib import Path
import hashlib
import http.client
import socket
import ssl
import time
import urllib.error
import requests
from engine import pipeline_config as config
from engine.autofix import AutoFix, signature
from engine.pipeline_common import ConfigError, redact, InfraError, LatencyError, append_jsonl, file_lock, git, utcnow
from engine.pipeline_stages import ExistingStages, plan_window
from engine.results import append_result


def failure_category(exc):
    if isinstance(exc, InfraError) and str(exc) in ('Orcus credential unavailable', 'Orcus credential file unavailable'):
        return 'ENV/CONFIG'
    if isinstance(exc, (ConfigError, FileNotFoundError, NotADirectoryError, PermissionError, ImportError)):
        return 'ENV/CONFIG'
    if isinstance(exc, (InfraError, requests.RequestException, TimeoutError, ConnectionError,
                        urllib.error.URLError, http.client.HTTPException, socket.gaierror, ssl.SSLError)):
        return 'INFRA'
    if isinstance(exc, SystemExit) and exc.code == 2:
        return 'INFRA'
    return 'CODE'


class Supervisor:
    def __init__(self, repo, ledger, *, stages=None, autofix=None):
        self.repo, self.ledger, self.data = Path(repo), ledger, ledger.data
        self.stages = stages or ExistingStages(self.data)
        self.autofix = autofix or AutoFix(repo, ledger)

    def event(self, item, stage, status, started, exc=None):
        append_jsonl(self.data / 'logs' / 'pipeline_events.jsonl',
                     dict(time=utcnow(), item=item['id'], orcus_id=item['orcus_id'], stage=stage,
                          duration=max(0, time.monotonic() - started), status=status,
                          git_sha=git(self.repo, 'rev-parse', 'HEAD'),
                          exception_type=type(exc).__name__ if exc else None,
                          signature=signature(exc) if exc else None))

    def failure(self, item, stage, exc, paths=()):
        item = self.ledger.get(item['id'])  # bundle includes the resolved target and frozen plan
        if failure_category(exc) == 'ENV/CONFIG':
            self.ledger.update(item['id'], 'held_config', retry_at=None,
                               config_message=redact(str(exc)))
        elif failure_category(exc) == 'INFRA':
            delay = min(config.RETRY_MAX_SECONDS,
                        config.RETRY_BASE_SECONDS * 2 ** min(item['attempts'], 12))
            self.ledger.update(item['id'], 'failed_infra', retry_at=time.time() + delay)
        else:
            self.autofix.open(item, stage, exc, paths)

    def stage(self, item, stage, action, ctx):
        started = time.monotonic()
        self.event(item, stage, 'start', started)
        try:
            result = action()
        except (Exception, SystemExit) as exc:
            self.event(item, stage, 'failed_' + failure_category(exc).lower(), started, exc)
            self.failure(item, stage, exc, ctx.get('input_paths', ()))
            return False, None
        self.event(item, stage, 'end', started)
        return True, result

    def ingest(self, oid, resolve):
        """Poll each source behind the same logged connector failure boundary."""
        placeholder = dict(orcus_id=str(oid), channel='sn', unresolved=True)
        # Resolve first so ordinary polls do not insert spurious SN rows for GRBs.
        started = time.monotonic()
        pseudo = dict(id='poll:' + str(oid), orcus_id=str(oid))
        self.event(pseudo, 'connector', 'start', started)
        try:
            target = resolve()
        except (Exception, SystemExit) as exc:
            item = self.ledger.add(placeholder)
            self.event(pseudo, 'connector', 'failed_' + failure_category(exc).lower(), started, exc)
            if item['state'] not in ('done', 'running', 'parked', 'held', 'held_config'):
                self.failure(item, 'connector', exc)
            return item
        self.event(pseudo, 'connector', 'end', started)
        item = self.ledger.add(target)
        if target.t0_mjd is None and item['state'] in ('new', 'waiting_data'):
            self.ledger.update(item['id'], 'waiting_data', retry_at=time.time() + config.RETRY_BASE_SECONDS)
        return self.ledger.get(item['id'])

    def _connector(self, item, ctx):
        target = self.stages.connector(item)
        if target.channel != item['channel']:
            # Only unresolved poll placeholders can be rerouted; the final compound key is canonical.
            canonical = self.ledger.add(target)
            self.ledger.update(item['id'], 'done', result={'redirect_item': canonical['id']})
            ctx['redirect'] = True
            return target
        ctx['target'] = target
        self.ledger.update(item['id'], payload=asdict(target))
        if target.t0_mjd is None:
            self.ledger.update(item['id'], 'waiting_data', retry_at=time.time() + config.RETRY_BASE_SECONDS)
            ctx['waiting'] = True
            return target
        plan = item['plan'] or plan_window(target)
        if not plan['ready']:
            # Do not freeze an incomplete latency plan; retry resolves it against the new clock.
            raise LatencyError('LAT latency floor: window not ready')
        self.ledger.update(item['id'], plan=plan)
        ctx['plan'] = plan
        name = target.name
        if name.isdigit():
            name = 'DIA' + name
        # XML source name and filesystem slug serve different purposes.
        ctx['name'] = name
        oid_hash = hashlib.sha256(str(target.orcus_id).encode()).hexdigest()[:16]
        ctx['slug'] = f'{oid_hash}_{target.channel}_{int(plan["met_start"])}_{int(plan["met_stop"])}'
        # Fetch inputs may be reused, but a code repair/retry must prepare from scratch.
        ctx['run_dir'] = (self.data / 'runs' / ctx['slug'] /
                          f'{ctx["git_sha"][:12]}_attempt{item["attempts"]}')
        ctx['input_paths'] = [str(self.data / 'fetch' / ctx['slug'] / 'ph_list.txt'),
                              str(self.data / 'fetch' / ctx['slug'] / 'ft2.fits')]
        return target

    def one(self, item):
        ctx = dict(input_paths=[], git_sha=git(self.repo, 'rev-parse', 'HEAD'))
        ok, _ = self.stage(item, 'connector', lambda: self._connector(item, ctx), ctx)
        if not ok or ctx.get('waiting') or ctx.get('redirect'):
            return
        ok, ctx['fetch'] = self.stage(item, 'fetch', lambda: self.stages.fetch(ctx), ctx)
        if not ok:
            return
        # Held across prep + likelihood + triplets + report: PFILES and Fermitools cannot race.
        with file_lock(self.data / 'state' / 'fermitools.lock'):
            ok, ctx['prep'] = self.stage(item, 'prep', lambda: self.stages.prep(ctx), ctx)
            if not ok:
                return
            if ctx['prep'].get('status') != 'ok':
                ctx['search'] = dict(prep_status=ctx['prep'].get('status'),
                                     n_events=ctx['prep'].get('n_events'), likelihood={}, triplet=None)
                start = time.monotonic()
                self.event(item, 'search', 'start', start)
                self.event(item, 'search', 'skipped_science_outcome', start)
            else:
                ok, ctx['search'] = self.stage(item, 'search', lambda: self.stages.search(ctx), ctx)
                if not ok:
                    return
            def report():
                self.stages.report(ctx)
                append_result(self.data, ctx['target'], ctx['plan'], ctx['search'],
                              ctx['git_sha'], ctx['run_dir'])
                if hasattr(self.stages, 'products'):
                    self.stages.products(ctx)
                self.ledger.update(item['id'], 'done', result=ctx['search'])
            self.stage(item, 'report', report, ctx)

    def run(self, maximum=None, dry_run=False):
        if dry_run:
            plans = []
            for item in self.ledger.items(('new', 'waiting_data', 'queued', 'failed_infra')):
                if maximum is not None and len(plans) >= maximum:
                    break
                target = self.stages.connector(item)
                if target.t0_mjd is None:
                    plan = {'ready': False, 'reason': 'No finite detection yet'}
                else:
                    plan = item['plan'] or plan_window(target)
                plans.append(dict(item=item['id'], orcus_id=item['orcus_id'],
                                  channel=target.channel, plan=plan, dry_run=True))
            return plans
        with file_lock(self.data / 'state' / 'supervisor.lock'):
            sha = git(self.repo, 'rev-parse', 'HEAD')
            self.autofix.tick()
            if git(self.repo, 'rev-parse', 'HEAD') != sha:
                return {'processed': 0, 'restart_required': True}
            self.ledger.recover_running()
            self.ledger.ready()
            processed = 0
            while maximum is None or processed < maximum:
                item = self.ledger.claim()
                if item is None:
                    break
                self.one(item)
                processed += 1
            self.autofix.tick()
            return {'processed': processed, 'counts': self.ledger.counts(),
                    'restart_required': git(self.repo, 'rev-parse', 'HEAD') != sha}
