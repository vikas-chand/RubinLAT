"""Bounded diagnostic retries of failed SN band-4 profile points; no publication."""
from pathlib import Path
import json
import sys
import time

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
sys.path.insert(0,str(ROOT/'engine'))
from engine.pipeline_common import file_lock,write_json,utcnow
from engine.product_store import file_record,clean

def main():
    data=ROOT/'RubinLAT_data';audit=Path(__file__).resolve().parent
    with file_lock(data/'state/fermitools.lock'):
        from engine.rubinlat_search import fermi_env
        from engine.product_likelihood import open_likelihood,fit_g2
        print('PROFILE_PROBE acquired Fermitools lock',flush=True)
        record_path=data/'products/SN2017egm/SPECTRUM/SPECTRUM.json'
        record=json.loads(record_path.read_text());row=record['numbers']['rows'][4]
        fitted=next(f['path'] for f in record['files'] if f['role']=='band 4 fitted model')
        costs=json.loads((audit/'SN2017egm_final_refit.json').read_text())['costs']
        wd=Path(next(c['work_dir'] for c in costs if c['product']=='SPECTRUM'))/'run'
        out=audit/'profile_retry_probe';out.mkdir(exist_ok=True)
        fermi_env(pfiles_dir=out/'pfiles');started=time.monotonic()
        from LikelihoodState import LikelihoodState
        import pyLikelihood as pyLike
        name=record['event']['source_name'];a,b=row['emin_mev'],row['emax_mev']
        like=open_likelihood(wd,model=fitted,emin=a,emax=b)
        initial=fit_g2(like,name,emin=a,emax=b,limits=False,free_index=False,out=out)
        base=LikelihoodState(like);peak=float(like.logLike.value())
        norm=like.model[name].funcs['Spectrum'].getParam('Prefactor')
        factor=initial['photon_flux']/float(norm.value());results=[]
        for index in (0,4,8,10,12):
            flux=row['profile_flux'][index];attempts=[]
            for nuisance_factor,covar in ((1.,False),(.5,False),(2.,False),(1.,True)):
                base.restore()
                for source in like.sourceNames():
                    p=like.normPar(source)
                    if source==name:
                        lo,hi=p.getBounds();p.setBounds(0.,max(hi,flux/factor*1.01))
                        p.setValue(flux/factor);p.setFree(False)
                    elif p.isFree():
                        lo,hi=p.getBounds();p.setValue(min(hi,max(lo,p.getValue()*nuisance_factor)))
                    like.syncSrcParams(source)
                opt=pyLike.NewMinuit(like.logLike);error=None
                try:
                    like.fit(verbosity=0,covar=covar,optObject=opt);code=int(opt.getRetCode())
                except RuntimeError as exc:code=-1;error=str(exc)
                attempts.append(dict(factor=nuisance_factor,covar=covar,status=code,error=error,
                                     loglike=float(like.logLike.value()),delta=float(like.logLike.value())-peak))
            results.append(dict(grid_index=index,flux=flux,attempts=attempts))
            print(json.dumps(results[-1]),flush=True)
        receipt=dict(utc=utcnow(),initial=initial,peak_loglike=peak,results=results,
                     inputs=[file_record(record_path),file_record(fitted),file_record(__file__)],
                     wall_seconds=time.monotonic()-started,no_publication=True)
        write_json(out/'diagnostics.json',clean(receipt))

if __name__=='__main__':main()
