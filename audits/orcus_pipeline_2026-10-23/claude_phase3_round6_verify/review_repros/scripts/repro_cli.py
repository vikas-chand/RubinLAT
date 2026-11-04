exec(open(__file__.rsplit("/",1)[0]+"/common.py").read())
import subprocess
from engine.tests.test_r5 import T0,state_target,prepared,bundle,MockStages,MockOrcus,NoAgent
from engine.tests.test_r5_round6 import with_sun
from engine import r5_daemon as d, r5_products as products
from engine.r5_runner import R5Runner
from engine.r5_policy import wall_from_met
from engine.rubinlat_orcus import main
def toy(p):
    repo=p/'repo';(repo/'engine/tests').mkdir(parents=True);(repo/'skills').mkdir()
    (repo/'.gitignore').write_text('RubinLAT_data/\n')
    (repo/'engine/ledger.py').write_text('x=1\n');(repo/'engine/profiles.py').write_text('T=1\n')
    for n in ('BUG_CATALOGUE.md','ASK_PI.md','AUTOFIX_BRIEF.md'):(repo/'skills'/n).write_text((SNAP/'skills'/n).read_text())
    for a in (['init','-q'],['config','user.name','t'],['config','user.email','t@e.invalid'],['add','.'],['commit','-qm','b']):
        subprocess.run(['git','-C',str(repo),*a],check=True,capture_output=True)
    return repo
p=fresh('cli');repo=toy(p)
from engine import pipeline_config as config
config.REPO=repo
state=state_target(p)  # data root = p/'data' == RUBINLAT_DATA
for i in state.items():
    if i['t_k']!=200000: state.update(i['id'],'done',finality='FINAL')
b=prepared(p/'adapter',bundle(p/'raw',stop=T0+600000))
with_sun(b['ft2'],30.,20.)   # ~18.8 deg from target (10,20)
d.OrcusClient=lambda **k:MockOrcus()
# A: schedule with CLI flag persists it
rc=main(['schedule','--sun-cut-deg','15'])
print('A schedule rc',rc,'saved',json.loads((p/'data/state/r5_policies.json').read_text()))
it=next(i for i in state.items() if i['t_k']==200000)
print('A item plan cum cut after schedule (not yet replanned):',it['plan']['windows']['cum']['recipe']['settings'].get('sun_cut_deg'))
# B: daemon without flags uses saved value
os.environ['RUBINLAT_AUTOFIX_COMMAND']='["/usr/bin/true"]'
runner=R5Runner(repo,state,stages=MockStages(b),autofix=NoAgent(),clock=lambda:wall_from_met(T0+2e6),lock_path=p/'fermi.lock')
orig=d.daemon
d.daemon=lambda data,**kw:orig(data,**kw,client=MockOrcus(),runner_factory=lambda *a:runner,clock=runner.clock)
rc=main(['daemon','--once','--max-per-cycle','1'])
r=products.current(state.data,'gcn:test',200000,'cum')
print('B daemon rc',rc,'record outcome',r and r['outcome'],'cut',r and r['numbers'].get('sun_cut_deg'),'removed',r and r['numbers'].get('sun_cut_livetime_s'),'settings cut',r and r['interval']['recipe']['settings']['sun_cut_deg'])
# C: out-of-range CLI -> 78 + heartbeat
rc=main(['daemon','--once','--sun-cut-deg','200'])
print('C rc',rc,json.loads((p/'data/state/daemon_heartbeat.json').read_text()))
try: main(['schedule','--sun-flag-deg','nan']);print('D accepted')
except Exception as e: print('D schedule nan ->',type(e).__name__,e)
