exec(open(__file__.rsplit("/",1)[0]+"/common.py").read())
from engine import r5_daemon as d
from engine.pipeline_common import write_json
p=fresh('policy');path=p/'data/state/r5_policies.json'
print('1 fresh default merge:',d.policy_config(p/'data')['sun_cut_deg'],'saved=',path.read_text().strip())
os.environ['RUBINLAT_R5_POLICIES']='{"sun_cut_deg":20,"no_bracket":"10 d floor"}'
v=d.policy_config(p/'data',{'sun_flag_deg':40.})
print('2 env+cli merged:',{k:v[k] for k in ('sun_cut_deg','sun_flag_deg','no_bracket')},'saved=',json.loads(path.read_text()))
os.environ.pop('RUBINLAT_R5_POLICIES')
r5={'unmapped stream':'hold','unmapped class':'hold','no_bracket':'hold','sun_flag_deg':25.0}
write_json(path,r5)
d.POLICIES['sun_flag_deg']=30.;d.POLICIES['sun_cut_deg']=27.
v=d.policy_config(p/'data')
print('3 round5 file, code default flag->30 cut->27: merged flag',v['sun_flag_deg'],'cut',v['sun_cut_deg'],'saved==r5',json.loads(path.read_text())==r5)
d.POLICIES['sun_flag_deg']=25.;d.POLICIES['sun_cut_deg']=25.
for bad in ({'sun_cut_deg':-1},{'sun_cut_deg':float('nan')},{'sun_cut_deg':181},{'bogus':1}):
    try: d.policy_config(p/'data',bad,persist=False);print('4 accepted',bad)
    except Exception as e: print('4 rejected',bad,type(e).__name__)
