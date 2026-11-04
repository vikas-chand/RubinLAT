import os,subprocess,json,time,concurrent.futures,xml.etree.ElementTree as ET
from pathlib import Path
V=Path(__file__).resolve().parents[1];W=V.parents[2]
PY='/Users/salim/anaconda3/bin/python'
def environment(label,catalog=True,repo=W):
 root=V/label;root.mkdir(exist_ok=True)
 for n in ('tmp','cache','mpl'):(root/n).mkdir(exist_ok=True)
 env={k:os.environ[k] for k in ('HOME','USER','LOGNAME','LANG') if k in os.environ}
 env.update(PATH='/Users/salim/anaconda3/bin:/usr/bin:/bin:/usr/sbin:/sbin',R12_VERIFY=str(V),PYTHONPATH=f'{V}/scripts:{repo}:{repo}/engine',PYTHONDONTWRITEBYTECODE='1',PYTEST_DISABLE_PLUGIN_AUTOLOAD='1',GIT_OPTIONAL_LOCKS='0',TMPDIR=str(root/'tmp'),MPLCONFIGDIR=str(root/'mpl'),XDG_CACHE_HOME=str(root/'cache'),RUBINLAT_DATA=str(root/'data'),RUBINLAT_ENV_FILE=str(root/'absent.env'),RUBINLAT_FSSC_RATE_STATE=str(root/'rate.json'),PYTHONWARNINGS='ignore:Experimental:UserWarning:astroquery.fermi')
 if catalog:env['RUBINLAT_FGL']='/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit'
 return env
def one(label):
 start=time.monotonic();root=V/label
 env=environment(label,label!='unset')
 args=[PY,'-B','-m','pytest','engine/tests','code/tests','-q',f'--basetemp={root}/pytest_tmp','-p','no:cacheprovider',f'--junitxml={root}/junit.xml']
 with (root/'suite.log').open('w') as f:
  rc=subprocess.call(['/bin/bash','--noprofile','--norc','-c','exec "$@"','bash',*args],cwd=W,env=env,stdout=f,stderr=subprocess.STDOUT)
 row=dict(label=label,exit=rc,seconds=time.monotonic()-start)
 if (root/'junit.xml').exists():row['junit']=ET.parse(root/'junit.xml').getroot()[0].attrib
 (root/'result.json').write_text(json.dumps(row,indent=2));print(json.dumps(row),flush=True)
 return row
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:rows=list(ex.map(one,['unset','set1','set2','set3']))
 (V/'suite_results.json').write_text(json.dumps(rows,indent=2))
