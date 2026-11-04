from pathlib import Path
import fcntl,json,time,os
S=Path(__file__).resolve().parents[1]; W=S.parents[2]
with open(W/'RubinLAT_data/state/fermitools.lock','r') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 import pyLikelihood as p
 factory=p.FunctionFactory();p.AppHelpers_addFunctionPrototypes(factory)
 names=p.StringVector();factory.getFunctionNames(names);print(list(names))
 f=factory.create('EblAtten::PowerLaw2');pars=p.StringVector();f.getParamNames(pars)
 print('EBL parameters',list(pars))
 for name in pars: print(name,f.getParam(name).getValue(),f.getParam(name).getBounds())
 f.setParam('ebl_model',10);f.setParam('redshift',1.);f.setParam('tau_norm',1.)
 print('function 100GeV',f(p.dArg(1e5)))
 import sys
 sys.path.insert(0,str(W));sys.path.insert(0,str(W/'engine'))
 from engine.product_likelihood import open_likelihood
 cfg=json.loads((S/'outputs/windows.json').read_text())['short']
 t=time.monotonic();like=open_likelihood(cfg['run'],cfg['model']);print('opened',time.monotonic()-t,like.sourceNames(),like.logLike.value())
 src=p.PointSource_cast(like.logLike.getSource(cfg['target']))
 print('exposure methods',[x for x in dir(src) if any(y in x.lower() for y in ['expos','energ','npred'])])
 print('energies',list(src.energies()) if hasattr(src,'energies') else 'no')
 print('exposure',list(src.exposure())[:5])
 print('SHORT',like.flux(cfg['target']),like.NpredValue(cfg['target']))
