"""Orcus CLI: python engine/rubinlat_orcus.py --help (or python -m engine.rubinlat_orcus)."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import json
import os
import sys

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from engine import pipeline_config as config
from engine.autofix import AutoFix
from engine.ledger import Ledger
from engine.orcus import OrcusClient, gcn_target
from engine.pipeline_common import redact
from engine.supervisor import Supervisor


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    poll = sub.add_parser('poll')
    poll.add_argument('--groups', default='13', help='comma-separated Orcus group ids')
    poll.add_argument('--since', help='SkyPortal savedAfter timestamp (sources only)')
    run = sub.add_parser('run')
    run.add_argument('--max', type=int, dest='maximum')
    run.add_argument('--dry-run', action='store_true')
    sub.add_parser('status')
    probe_parser = sub.add_parser('fssc-probe', help='one read-only FSSC reachability GET')
    probe_parser.add_argument('--timeout', type=float, default=10., help='whole-call seconds, >0 and <=60')
    schedule_parser = sub.add_parser('schedule')
    schedule_parser.add_argument('--dry-run',action='store_true')
    schedule_parser.add_argument('--live',action='store_true')
    daemon_parser = sub.add_parser('daemon')
    daemon_parser.add_argument('--interval',type=float,default=600)
    daemon_parser.add_argument('--once',action='store_true')
    daemon_parser.add_argument('--max-per-cycle',type=int)
    daemon_parser.add_argument('--max-cycle-seconds',type=float,default=1800)
    daemon_parser.add_argument('--live',action='store_true')
    daemon_parser.add_argument('--workers',type=int,help='parallel checkpoint worker processes (default RUBINLAT_R5_WORKERS, else 1 = serial)')
    daemon_parser.add_argument('--fssc-concurrency',type=int,help='concurrent FSSC queries across workers (default RUBINLAT_FSSC_CONCURRENCY, else 2)')
    for p in (schedule_parser,daemon_parser):
        p.add_argument('--sun-flag-deg',type=float)
        p.add_argument('--sun-cut-deg',type=float)
    sub.add_parser('incidents')
    for name in ('approve', 'reject'):
        sub.add_parser(name).add_argument('id')
    sub.add_parser('site')
    recovery=sub.add_parser('requeue')
    recovery.add_argument('item_id',type=int)
    recovery.add_argument('--r5',action='store_true')
    for command in ('products','build'):
        builder=sub.add_parser(command)
        if command=='products':builder.add_argument('id')
        else:
            for flag in ('name','t0'):builder.add_argument('--'+flag,required=True)
            for flag in ('ra','dec'):builder.add_argument('--'+flag,type=float,required=True)
            builder.add_argument('--run-dir',help='Cached prepared run (no download)')
            builder.add_argument('--classification',default='',help='Explicit class for LC defaults, e.g. SLSN-I, SN IIb, nova')
            builder.add_argument('--tstart',type=float,help='Seconds relative to t0')
            builder.add_argument('--tstop',type=float,help='Seconds relative to t0')
        builder.add_argument('--products',default='auto')
        builder.add_argument('--lc-bins',help='fixed:SECONDS, log:N, n:N or N')
        builder.add_argument('--emin',type=float,default=100.,help='MeV')
        builder.add_argument('--emax',type=float,default=1e5,help='MeV')
        builder.add_argument('--flash-cap',type=float,default=100.)
        builder.add_argument('--live-coincidences',action='store_true',help='Enable GET-only Orcus membership queries')
        builder.add_argument('--keep-srcmaps',action='store_true')
    args = parser.parse_args(argv)
    if args.command == 'fssc-probe':
        from engine.fssc_probe import probe
        output, code = probe(args.timeout)
        print(json.dumps(output))
        return code
    if args.command == 'run' and args.maximum is not None and args.maximum < 0:
        parser.error('--max must be nonnegative')
    if args.command in ('products','build','site'):
        from engine.products import resolve_event,on_demand_event,build_event
        from engine.product_render import build_site
        data=config.data_root()
        if args.command=='site':output={'site':build_site(data)}
        else:
            event,source=(resolve_event(data,args.id) if args.command=='products' else on_demand_event(args,data))
            output=build_event(data,event,source,products=args.products,lc_bins=args.lc_bins,
                               emin=args.emin,emax=args.emax,flash_cap=args.flash_cap,
                               live_coincidences=args.live_coincidences,
                               automatic=args.products=='auto',retain=False if args.keep_srcmaps else None)
        print(redact(json.dumps(output,indent=2,default=str)))
        return 0
    if args.command in ('schedule','daemon','status'):
        from engine import r5_daemon
        policies={key:getattr(args,key) for key in ('sun_flag_deg','sun_cut_deg') if getattr(args,key,None) is not None}
        if args.command=='daemon':
            if args.fssc_concurrency is not None:  # inherited by spawned workers
                os.environ['RUBINLAT_FSSC_CONCURRENCY']=str(config.fssc_concurrency(args.fssc_concurrency))
            return r5_daemon.daemon(config.data_root(),interval=args.interval,once=args.once,
                                    max_per_cycle=args.max_per_cycle,live=args.live,max_cycle_seconds=args.max_cycle_seconds,policies=policies,
                                    workers=args.workers)
        output=(r5_daemon.schedule(config.data_root(),dry_run=args.dry_run,live=args.live,policies=policies)
                if args.command=='schedule' else r5_daemon.status(config.data_root()))
        if args.command=='status' and not output.get('r5') and not output.get('events'):
            output=output.get('legacy',{})  # retain the legacy-only status output contract
        print(redact(json.dumps(output,indent=2,default=str)))
        return 0
    if args.command=='requeue' and args.r5:
        from engine.r5_state import R5State
        print(json.dumps(R5State(config.data_root()).requeue(args.item_id),indent=2))
        return 0
    ledger = Ledger(config.data_root())
    supervisor = Supervisor(config.REPO, ledger)
    if args.command == 'poll':
        client = OrcusClient(data=ledger.data)
        sources = client.list_sources([int(g) for g in args.groups.split(',')], args.since)
        def ingest(source):
            oid = str(source['id'])
            return supervisor.ingest(oid, lambda: client.source_target(oid))
        with ThreadPoolExecutor(max_workers=client.workers) as pool:
            items = list(pool.map(ingest, sources))
        events = client.list_gcn_events()
        from engine.r5_daemon import legacy_gcn_poll
        gcn_count = legacy_gcn_poll(ledger,client,events)
        output = dict(sources_seen=len(sources), gcn_seen=len(events), gcn_eligible=gcn_count,
                      source_failures=sum(i['state'] in ('failed_infra', 'parked', 'held', 'held_config') for i in items),
                      counts=ledger.counts())
        print(redact(json.dumps(output, indent=2, default=str)))
        return 0
    if args.command == 'run':
        output = supervisor.run(args.maximum, args.dry_run)
    elif args.command == 'requeue':
        output = ledger.requeue(args.item_id)
    elif args.command == 'status':
        output = ledger.counts()
    elif args.command == 'incidents':
        output = ledger.incidents(all_owners=True)
    else:
        incident=next((r for r in ledger.incidents(all_owners=True) if r['id']==args.id),None)
        if incident and ledger.incident_owner(incident)=='r5':
            from engine.r5_state import R5State
            from engine.r5_runner import R5AutoFix
            output=R5AutoFix(config.REPO,R5State(ledger.data)).decide(args.id,args.command=='approve')
        else: output = supervisor.autofix.decide(args.id, args.command == 'approve')
    print(redact(json.dumps(output, indent=2, default=str)))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception as exc:
        from engine.pipeline_common import ConfigError
        print(redact(f'{type(exc).__name__}: {exc}'), file=sys.stderr)
        sys.exit(78 if isinstance(exc,ConfigError) else 1)
