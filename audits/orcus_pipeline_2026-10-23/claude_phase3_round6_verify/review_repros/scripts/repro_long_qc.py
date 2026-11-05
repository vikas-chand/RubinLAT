exec(open(__file__.rsplit("/",1)[0]+"/common.py").read())
from engine.tests.test_r5 import bundle
from engine.r5_policy import recipe
from engine.r5_recipes import measurement
p=fresh('longqc');run=p/'run'
b=bundle(run,count=1);shutil.copyfile(b['ph_files'][0],run/'gtmktime.fits')
calls=[]
def fit(wd,name,*,out,free_index,**kw):
    calls.append(('free' if free_index else 'g2',str(Path(out).relative_to(run)) if Path(out)!=run else '.'))
    (Path(out)/'model_g2.xml').write_text('g2-'+('refit' if free_index else 'orig'))
    if free_index:(Path(out)/'model_free.xml').write_text('free')
    bad={'status':'FAIL','bad_errors':['4FGL X:Prefactor']}
    return dict(TS_g2=442.,TS_free=478. if free_index else None,gamma=2.38 if free_index else 2.,
                gamma_err=.064 if free_index else 0.,gamma_fixed=not free_index,fit_qc=bad,
                **({'free_fit_qc':bad,'free_fit_status':0} if free_index else {}))
w={'recipe':recipe(3000000)}
r=measurement(run,{'source_name':'t'},w,100.,fit=fit,exposure=200.)
print('recipe',w['recipe']['name'],'threshold',w['recipe']['settings']['free_index_refit_ts'])
print('calls',calls)
print({k:r.get(k) for k in ('outcome','display','TS_g2','TS_free','gamma','gamma_err','free_index_refit_requested')},'fit_qc',r['fit_qc']['status'],'free_fit_qc',r.get('free_fit_qc',{}).get('status'))
# page masking rule from r5_render (verbatim logic): only TS_g2/flux/UL95 masked on qc FAIL
row=dict(qc=r['fit_qc']['status'],TS_g2=r['TS_g2'],TS_free=r['TS_free'],gamma=r['gamma'],gamma_err=r['gamma_err'],flux=r.get('photon_flux'),UL95=r.get('ul95_profile'))
shown=dict(row)
if row['qc']=='FAIL':
    for k in ('TS_g2','flux','UL95'): shown[k]='QC_FAIL (diagnostic)'
print('page cells',shown)
