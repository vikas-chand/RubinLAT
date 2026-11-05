# usage: python -I e2e.py <snap> <scratch> <case>
# case: both_fail | fixed_pass_free_fail
import os,sys,json,shutil,re,html
from pathlib import Path
SNAP=Path(sys.argv[1]).resolve(); SCR=Path(sys.argv[2]).resolve(); CASE=sys.argv[3]
sys.path.insert(0,str(SNAP))
if SCR.exists(): shutil.rmtree(SCR)
SCR.mkdir(parents=True)
os.environ['RUBINLAT_DATA']=str(SCR/'data'); os.environ.pop('RUBINLAT_R5_POLICIES',None); os.environ.pop('ORCUS_TOKEN',None)
import socket
def _nc(self,addr): raise AssertionError('socket blocked')
socket.socket.connect=_nc
from engine.tests.test_r5 import bundle,state_target
from engine.r5_recipes import measurement
from engine import r5_products as products
from engine.tests import test_r5 as T
from dataclasses import asdict
AlertTarget=T.AlertTarget; met_to_mjd=T.met_to_mjd; T0=T.T0
meta=dict(kind='source',t0_met=T0,t0_source='fixture',t0_status='resolved',
          photometry=[dict(mjd=met_to_mjd(T0-500),mag=None,limiting_mag=20,filter='g'),dict(mjd=met_to_mjd(T0),mag=18,filter='g')])
t=AlertTarget('sn:test',10.,20.,met_to_mjd(T0),'sn','orcus','SLSN-I',orcus_id='sn:test',meta=meta)
state=T.initialize(SCR/'data'); state.reconcile(state.snapshot(t,{'x':1},T0+3000000+259200+43200+7200))
item=next(i for i in state.items() if i['t_k']==3000000)
window=item['plan']['windows']['cum']
print('snap',SNAP.name,'recipe',window['recipe']['name'],'duration',window['met_stop']-window['met_start'],
      'threshold',window['recipe']['settings'].get('free_index_refit_ts'))
run=SCR/'run'; b=bundle(run,count=1); shutil.copyfile(b['ph_files'][0],run/'gtmktime.fits')
calls=[]
def fit(wd,name,*,out,free_index,**kw):
    calls.append(('free' if free_index else 'g2',os.path.relpath(out,run)))
    if not free_index:(Path(out)/'model_g2.xml').write_text('orig')
    else:(Path(out)/'model_free.xml').write_text('free')
    fixed={'status':'PASS'} if CASE=='fixed_pass_free_fail' else {'status':'FAIL','bad_errors':['4FGL X:Prefactor']}
    bad={'status':'FAIL','bad_errors':['4FGL X:Prefactor']}
    r=dict(TS_g2=442.,TS_free=None,gamma=2.,gamma_err=0.,gamma_fixed=True,fit_qc=fixed,photon_flux=1e-7,ul95_profile=None,
           display='flux' if fixed['status']=='PASS' else 'QC_FAIL')
    if free_index: r.update(TS_free=478.,TS_free_raw=478.,gamma=2.38,gamma_err=.064,gamma_fixed=False,free_fit_qc=bad,free_fit_status=0)
    return r
nums=measurement(run,{'source_name':'t','ra':10,'dec':20},window,100.,fit=fit,exposure=200.)
print('fit calls',calls)
print('record',{k:nums.get(k) for k in ('outcome','display','TS_g2','TS_free','gamma','gamma_err','gamma_fixed','free_index_refit_requested')},
      'fit_qc',nums['fit_qc']['status'],'free_fit_qc',(nums.get('free_fit_qc') or {}).get('status'))
products.publish(state.data,{'orcus_id':item['orcus_id']},item['plan'],'cum','SUMMARY',nums,evidence={},inputs=[],
                 science_digest='s',stamp={'dep_set_sha':'x'},finality='FINAL',run_dir=run)
state.update(item['id'],'done',finality='FINAL')
page=Path(products.render(state.data,state,item['orcus_id'],plot=False)).read_text()
rows=re.findall(r'<tr>(.*?)</tr>',page,re.S); hdr=re.findall(r'<th>(.*?)</th>',rows[0])
for r in rows[1:]:
    d=dict(zip(hdr,[html.unescape(c) for c in re.findall(r'<td>(.*?)</td>',r,re.S)]))
    if d['t_k']=='3000000' and d['role']=='cum':
        print('page row',{k:d.get(k) for k in ('outcome','qc','qc_reason','TS_g2','TS_free','gamma','gamma_err','flux','UL95','recipe')})
print('free_fit_qc text on page:', 'free_fit_qc' in page or 'free QC' in page)
