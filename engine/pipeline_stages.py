"""Adapters to the existing CLI. No Fermitools import occurs during planning."""
from dataclasses import asdict
from pathlib import Path
import sys
import os
from engine.connector import AlertTarget
from engine.profiles import PROFILE_GRB_R3, PROFILE_SN_R3
from engine.pipeline_common import ConfigError, InfraError, LatencyError

# Legacy modules use sibling imports. Preserve the existing script invocation.
ENGINE = Path(__file__).resolve().parent
if str(ENGINE) not in sys.path:
    sys.path.insert(0, str(ENGINE))


def plan_window(target, now=None):
    from engine.fetch import mjd_to_met, met_now
    now = met_now() if now is None else now
    if target.t0_mjd is None:
        raise LatencyError('No finite photometric detection yet')
    t0 = mjd_to_met(target.t0_mjd, scale=target.epoch_scale)
    profile = PROFILE_GRB_R3 if target.channel == 'grb' else PROFILE_SN_R3
    latency = 12 * 3600.0  # rubinlat_run.py LATENCY_S
    if target.channel == 'grb':
        start, stop = t0 + profile['tstart_rel_s'], t0 + profile['tstop_rel_s']
        ready = now - latency >= stop
    elif target.channel == 'sn':
        start, stop = t0, min(t0 + profile['monitor_days'] * 86400, now - latency)
        ready = stop - start >= 86400
    else:
        raise ValueError('Unknown channel')
    return dict(t0_met=t0, met_start=start, met_stop=stop, ready=ready,
                radius=profile['select_radius_deg'], profile=profile['release'],
                window_label=target.channel, channel=target.channel)


class ExistingStages:
    def __init__(self, data, client=None):
        self.data, self.client = Path(data), client

    def connector(self, item):
        payload = item['payload']
        if payload.get('unresolved') or payload.get('t0_mjd') is None:
            if self.client is None:
                from engine.orcus import OrcusClient
                self.client = OrcusClient(data=self.data)
            return self.client.source_target(item['orcus_id'])
        return AlertTarget(**payload)

    def fetch(self, ctx):
        from engine.product_config import preflight
        preflight(ctx['target'].channel, self.data)
        from engine.fetch import fetch
        t, p = ctx['target'], ctx['plan']
        result = fetch(ctx['slug'], t.ra, t.dec, p['radius'], p['met_start'], p['met_stop'],
                       self.data / 'fetch' / ctx['slug'])
        if result.status not in ('ok', 'cached'):
            # fetch.py reports LAT pending/network errors as status strings.
            raise InfraError('LAT fetch: ' + result.status)
        ctx['input_paths'] = [str(Path(result.dest) / 'ph_list.txt'), str(result.ft2)]
        return result

    def prep(self, ctx):
        from engine.product_config import preflight
        preflight(ctx['target'].channel, self.data)
        from engine.prep import prep_grb, prep_sn
        from engine.rubinlat_search import fermi_env
        t, p, fr, wd = ctx['target'], ctx['plan'], ctx['fetch'], ctx['run_dir']
        fermi_env(pfiles_dir=wd / 'pfiles')
        kwargs = dict(ph_list=Path(fr.dest) / 'ph_list.txt', ft2=Path(fr.ft2))
        if t.channel == 'grb':
            prof = PROFILE_GRB_R3
            return prep_grb(wd, ctx['name'], t.ra, t.dec, p['t0_met'], **kwargs,
                            tstart_rel=prof['tstart_rel_s'], tstop_rel=prof['tstop_rel_s'], roi=p['radius'])
        prof = PROFILE_SN_R3
        return prep_sn(wd, ctx['name'], t.ra, t.dec, p['met_start'], p['met_stop'], **kwargs,
                       select_rad=p['radius'], zmax=prof['zmax_deg'], edisp_bins=prof['edisp_bins'],
                       gal_norm=prof['gal_norm'], free_radius=prof['free_radius_deg'],
                       free_sources=prof['free_sources'])

    def search(self, ctx):
        from engine.rubinlat_search import run_search
        t = ctx['target']
        return asdict(run_search(ctx['run_dir'], t.ra, t.dec, ctx['plan']['t0_met'],
                                 name=ctx['name'], channel=t.channel))

    def report(self, ctx):
        from engine.rubinlat_search import SearchReport, write_report
        if ctx['search'].get('prep_status'):
            from engine.pipeline_common import write_json
            path = ctx['run_dir'] / 'rubinlat_report' / 'report.json'
            write_json(path, ctx['search'])
            return str(path)
        return str(write_report(SearchReport(**ctx['search']), ctx['run_dir'] / 'rubinlat_report'))

    def products(self, ctx):
        # Supervisor already holds the single Fermitools lock.
        from engine.products import build_event, event_from_target, build_unavailable_event
        event=event_from_target(ctx['target'],ctx['plan'],ctx['name'])
        if ctx['search'].get('prep_status'):
            return build_unavailable_event(self.data,event,ctx['run_dir'],ctx['search']['prep_status'])
        return build_event(self.data,event,ctx['run_dir'],automatic=True,
                           client=self.client,lock_held=True,
                           live_coincidences=os.environ.get('RUBINLAT_OFFLINE','0')!='1')
