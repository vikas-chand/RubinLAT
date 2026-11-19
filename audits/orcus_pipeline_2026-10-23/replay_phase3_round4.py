"""C4 real fits from copied FSSC archives; serial, offline, scratch only."""
from pathlib import Path
import hashlib
import json
import os
import shutil
import socket
import sys
import time
import traceback
from xml.etree import ElementTree as ET

ROOT=Path(__file__).resolve().parents[2]
AUDIT=Path(__file__).parent
DATA=ROOT/'RubinLAT_data/test_tmp_phase3/round4_replay'
os.environ.update(RUBINLAT_DATA=str(DATA),RUBINLAT_FSSC_RATE_STATE=str(DATA/'quota/fssc_rate.json'),
                  RUBINLAT_AUTOFIX_COMMAND='["/usr/bin/true"]',PYTHONDONTWRITEBYTECODE='1',
                  RUBINLAT_FGL=str(DATA/'archive/gll_psc_v35.fit'),RUBINLAT_OFFLINE='1')
sys.path[:0]=[str(ROOT),str(ROOT/'engine'),str(AUDIT)]
import requests
def forbidden(*a,**k):raise RuntimeError('C4 network forbidden')
requests.sessions.Session.request=forbidden
socket.create_connection=forbidden
socket.socket.connect=forbidden
socket.socket.connect_ex=forbidden

import replay_phase3_round2 as core
from engine import prep, r5_products as products
from engine.pipeline_common import file_lock,write_json
from engine.product_store import file_record,clean
from engine.r5_runner import R5Runner,FollowupStages
from engine.r5_data import Acquisitions
from engine.r5_daemon import initialize
from engine.r5_policy import wall_from_met
from engine.r5_identity import code_stamp,same_execution
from engine.r5_safety import cleanup_runs,retain_acquisitions,products_verified,verified_record
from engine.tests.phase3_archive import MockFSSC
from astropy.io import fits
import numpy as np

RESULT=dict(schema='phase3-round4-real-replay',status='running',measurements=[],products=[],
            checkpoints=[],archives=[],cleanup=[],events={},network_calls=[],
            note='13 requested MEDIUM fits, one LONG boundary fit; eight supporting SHORT bins keep the ordinary checkpoint lifecycle intact.')
core.COSTS=RESULT
core.save=lambda:save()

def save():write_json(AUDIT/'phase3_round4_progress.json',RESULT)
def size(root):return sum(p.stat().st_size for p in root.rglob('*') if p.is_file())


class RealStages(FollowupStages):
    def measure(self,event,plan,role,bundle,live,run,*,lock_held):
        assert same_execution(RESULT['execution'],code_stamp(ROOT)), 'Execution changed before fit'
        commands=[];original=prep.run_gt
        def tool(name,**params):
            start=time.monotonic();original(name,**params)
            commands.append(dict(tool=name,arguments=params,wall_seconds=time.monotonic()-start,exit_status=0))
        prep.run_gt=tool;start=time.monotonic()
        try:numbers=super().measure(event,plan,role,bundle,live,run,lock_held=lock_held)
        finally:prep.run_gt=original
        elapsed=time.monotonic()-start
        models={}
        for path in run.glob('model*.xml'):
            free=[dict(source=s.attrib['name'],parameter=p.attrib['name'])
                  for s in ET.parse(path).getroot().findall('source')
                  for p in s.iter('parameter') if p.attrib.get('free')=='1']
            models[path.name]=dict(file=file_record(path),free_parameters=free)
            if plan['windows'][role]['recipe']['name']=='MEDIUM':
                assert all(p['source']==event['source_name'] for p in free)
        cube_counts=None
        if plan['windows'][role]['recipe']['name']!='SHORT':
            with fits.open(run/'ccube.fits') as h:cube_counts=float(np.sum(h[0].data))
        receipt=clean(dict(event=event['orcus_id'],t_k=plan['t_k'],role=role,
            recipe=plan['windows'][role]['recipe']['name'],interval=plan['windows'][role],
            wall_seconds=elapsed,run_dir=str(run),commands=commands,numbers=numbers,
            model_xml=models,cube_counts=cube_counts,execution=RESULT['execution'],
            real_fermitools=True,real_likelihood=numbers['n_events']>0))
        RESULT['measurements'].append(receipt);write_json(run/'real_fit_receipt.json',receipt);save()
        print('FIT',event['orcus_id'],plan['t_k'],role,receipt['recipe'],numbers['outcome'],
              numbers.get('TS_g2'),numbers.get('ul95_profile'),round(elapsed,3),flush=True)
        assert same_execution(RESULT['execution'],code_stamp(ROOT)), 'Execution changed during fit'
        return numbers

    def product(self,product,event,run,out,summary,*,lock_held):
        start=time.monotonic();result=super().product(product,event,run,out,summary,lock_held=lock_held)
        RESULT['products'].append(dict(event=event['orcus_id'],product=product,
                                      wall_seconds=time.monotonic()-start,out=str(out)))
        save();return result


def track_cleanup(data,state,oid=None):
    before={str(p):size(p) for p in (Path(data)/'r5_runs').glob('*/*/*') if p.is_dir()}
    result=cleanup_runs(data,state,oid=oid)
    for path,n in before.items():
        p=Path(path);after=size(p)
        if n!=after:
            meta=json.loads((p/'prep_meta.json').read_text()) if (p/'prep_meta.json').exists() else {}
            RESULT['cleanup'].append(dict(run_dir=path,before_bytes=n,after_bytes=after,
                recipe=meta.get('recipe',{}).get('name'),manifest=str(p/'run_manifest.json')))
    save();return result


def run_item(state,runner,item,phase):
    count=len(RESULT['measurements']);start=time.monotonic()
    runner.one(state.get(item['id']));row=state.get(item['id'])
    RESULT['checkpoints'].append(dict(event=row['orcus_id'],t_k=row['t_k'],phase=phase,
        state=row['state'],outcome=row['outcome'],finality=row['finality'],
        fits=len(RESULT['measurements'])-count,wall_seconds=time.monotonic()-start))
    save();print('CHECKPOINT',phase,row['orcus_id'],row['t_k'],row['state'],row['finality'],row['outcome'],flush=True)
    assert row['state'] in ('done','waiting_data') and row['outcome'] in ('ok','fit_failed','no_exposure','ok_zero_counts'),row
    assert products_verified(DATA,row)
    return row


def replay(state,target,archive,checkpoints):
    t0=target.meta['t0_met'];core.clock[0]=t0+checkpoints[0]+43200+6001
    state.reconcile(state.snapshot(target,{'harness':'C4'},core.clock[0]))
    fetch=MockFSSC(archive/'ph_0000.fits',archive/'ft2.fits',lambda:core.clock[0])
    runner=R5Runner(ROOT,state,stages=RealStages(DATA,acquisitions=Acquisitions(DATA,fetch)),
        autofix=core.NoAgent(),clock=lambda:wall_from_met(core.clock[0]),lock_held=True)
    items=[i for i in state.items(orcus_id=target.orcus_id) if i['t_k'] in checkpoints]
    assert len(items)==len(checkpoints)
    for item in items:
        core.clock[0]=t0+item['t_k']+43200+6001
        state.snapshot(target,{'harness':'C4'},core.clock[0])
        run_item(state,runner,item,'PROVISIONAL')
    count=len(RESULT['measurements'])
    core.clock[0]=t0+max(checkpoints)+259200+43200+7200
    state.snapshot(target,{'harness':'C4'},core.clock[0])
    for item in items:
        row=run_item(state,runner,item,'FINAL')
        assert row['state']=='done' and row['finality']=='FINAL'
    RESULT['events'][target.orcus_id]=dict(t0_met=t0,checkpoints=checkpoints,submits=len(fetch.calls),
        FINAL_extra_fits=len(RESULT['measurements'])-count,
        queries=[dict(query=r['query'],submit_met=r['submit_met'],query_url=r['query_url']) for r in fetch.calls],
        page=products.render(DATA,state,target.orcus_id))
    save()


def tree_outside():
    files={str(p.relative_to(DATA)):file_record(p)['sha256'] for p in DATA.rglob('*') if p.is_file()
           and p.relative_to(DATA).parts[0] not in ('r5_data','r5_runs')}
    return dict(files=files,sha256=hashlib.sha256(json.dumps(files,sort_keys=True).encode()).hexdigest())


def main():
    if DATA.exists():raise RuntimeError('C4 requires a fresh scratch root')
    DATA.mkdir(parents=True)
    archive=core.archive('SN_field',ROOT/'RubinLAT_data/fetch/2f7f0812261c1232_sn_797139160_814503373')
    catalog=DATA/'archive/gll_psc_v35.fit'
    shutil.copyfile('/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit',catalog)
    stamp=code_stamp(ROOT);RESULT['execution']=stamp
    snapshot=DATA/'execution'/stamp['dep_set_sha'];snapshot.mkdir(parents=True)
    for name,sha in stamp['source_files'].items():
        dest=snapshot/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,dest)
        assert file_record(dest)['sha256']==sha
    write_json(snapshot/'identity.json',stamp)
    RESULT['harness_sources']={str(p.relative_to(ROOT)):file_record(p)['sha256'] for p in
        (Path(__file__),AUDIT/'replay_phase3_round2.py',ROOT/'engine/tests/phase3_archive.py')}
    save()
    state=initialize(DATA)
    import engine.r5_runner as runner_module
    runner_module.cleanup_runs=track_cleanup
    with file_lock(ROOT/'RubinLAT_data/state/fermitools.lock'):
        print('LIVE FERMITOOLS LOCK ACQUIRED',flush=True)
        replay(state,core.event('SN_field_C4',813000000.,186.609,8.394,'source'),archive,
               [200000,300000,400000,500000,600000,700000,800000,864000])
        replay(state,core.event('SN_boundary_C4',810000000.,186.609,8.394,'source'),archive,
               [1000000,2000000,2678400])
        before=tree_outside();retain_acquisitions(DATA,state);cleanup_runs(DATA,state);after=tree_outside()
        RESULT['retention']=dict(before=before,after=after,unchanged_outside=before==after,
            manifests=[str(p) for p in (DATA/'r5_data').rglob('retention_manifest.json')],
            run_manifests=[str(p) for p in (DATA/'r5_runs').rglob('run_manifest.json')])
        assert before==after
    assert same_execution(stamp,code_stamp(ROOT))
    RESULT['final_execution']=code_stamp(ROOT)
    RESULT['status']='complete';save()


if __name__=='__main__':
    try:main()
    except BaseException as exc:
        RESULT['error']=repr(exc);save();traceback.print_exc();raise
