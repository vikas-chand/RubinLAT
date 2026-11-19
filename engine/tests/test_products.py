from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote,urlsplit
import json
import re
import pytest
import numpy as np
from engine.product_store import (publish,file_record,digest,current_products,retention,maturity,
                                  validate_record,sha256,slug)
from engine.product_render import build_report,build_site,payloads
from engine.product_likelihood import profile_crossing
from engine.product_science import flagged,time_edges,flash
from engine.coincidences import query_coincidences
from engine.pipeline_common import ConfigError
from engine.supervisor import failure_category,Supervisor
from engine.ledger import Ledger
from engine.products import parse_products


def test_spectrum_metadata_selects_its_own_window():
    from engine.products import summary_for_window
    r={'numbers':{'rows':[{'window':'early','gamma':2.1},{'window':'late','gamma':3.2}]}}
    assert summary_for_window(r,'late')['gamma']==3.2
    assert summary_for_window(r,'early')['gamma']==2.1
    with pytest.raises(ConfigError):summary_for_window(r,'missing')
    r['numbers']['rows'].append({'window':'early','gamma':4.})
    with pytest.raises(ConfigError):summary_for_window(r,'early')


def test_profile_recovery_requires_converged_path_and_keeps_original_failures():
    from engine.product_likelihood import recover_profile
    grid=[1.,10.,100.,1000.];calls=[]
    def evaluate(flux,factor):
        calls.append((flux,factor));return {1.:0.,10.:-1.,100.:-2.}[flux],0
    values,codes,trace=recover_profile(grid,[-.1,-1.1,-2.1,-400.],[156,156,156,0],0.,0.,evaluate)
    assert profile_crossing(grid,values,0.,fit_status=codes)[0]==pytest.approx(10*10**.355)
    assert codes==[0,0,0,0] and len(calls)==3
    assert [x['original_status'] for x in trace]==[156,156,156]
    assert [x['original_loglike'] for x in trace]==[-.1,-1.1,-2.1]


def test_profile_recovery_does_not_retry_failed_tail_after_valid_crossing():
    from engine.product_likelihood import recover_profile
    def forbidden(*args):raise AssertionError('Failed tail cannot affect an established UL')
    assert recover_profile([1.,10.,100.,1000.],[0.,-1.,-2.,-400.],[0,0,0,156],0.,1.,forbidden)[2]==[]


@pytest.fixture
def event():
    return dict(name='AT 2026nlu',source_name='ZTF26aayhboi',orcus_id='ZTF26aayhboi',ra=20.,dec=30.,
                t0_met=100.,channel='sn',**{'class':''},window='sn')


def make_product(tmp_path,event,value=3.,product='SUMMARY'):
    artifact=tmp_path/'values.json';artifact.write_text(json.dumps({'value':value}))
    row=dict(TS_g2=value,TS_raw=value,TS_free=None,window='sn',photon_flux=1e-8,energy_flux=1e-11,
             ul95_profile=2e-8,ul95_bayesian=2.2e-8,fit_qc={'status':'PASS'})
    return publish(tmp_path,event,product,numbers={'rows':[row]},method='Test method',parameters={'emin':100,'emax':1e5},
                   inputs=[file_record(artifact)],files=[file_record(artifact)],
                   stamp={'dep_set_sha':'a'*64,'git_commit':'b'*40,'tree_dirty':True,'diff_sha256':'c'*64},env={})


def test_record_provenance_and_content_revision(tmp_path,event):
    r=make_product(tmp_path,event);assert validate_record(r)
    prov=json.loads(Path(r['provenance']).read_text())
    assert prov['inputs'][0]['sha256']==sha256(tmp_path/'values.json')
    assert prov['generator']['tree_dirty'] is True and 'T' in prov['utc']
    again=make_product(tmp_path,event);assert again==r
    old=Path(r['provenance']).read_bytes()
    changed=make_product(tmp_path,event,4.)
    assert changed['revision']==2 and changed['content_sha256']!=r['content_sha256']
    assert Path(r['provenance']).read_bytes()==old
    with pytest.raises(ValueError):validate_record({**r,'created_utc':'2026-10-24'})


def test_report_revisions_metadata_and_payloads(tmp_path,event):
    from PyPDF2 import PdfReader
    r=make_product(tmp_path,event);records={'SUMMARY':r}
    report=build_report(tmp_path,event,records)
    path=tmp_path/'products/AT2026nlu/REPORT'/report['pdf_filename'];old=path.read_bytes()
    assert report['revision']==1
    meta=PdfReader(path).metadata
    for key in ('/Title','/Subject','/Keywords'):assert 'AT 2026nlu' in meta[key]
    assert 'AT2026nlu' in meta['/Keywords']
    assert build_report(tmp_path,event,records)==report and path.read_bytes()==old
    records['SUMMARY']=make_product(tmp_path,event,12.)
    assert build_report(tmp_path,event,records)['revision']==2 and path.read_bytes()==old
    a,c=payloads(event,records,report['pdf_filename'],tmp_path)
    assert set(a)=={'origin','data'} and a['origin']=='fermilat'
    assert all(not isinstance(v,(dict,list)) for v in a['data'].values())
    assert report['pdf_filename'] in c['text']


class Links(HTMLParser):
    def __init__(self):super().__init__();self.urls=[]
    def handle_starttag(self,tag,attrs):
        self.urls += [v for k,v in attrs if k in ('href','src')]


def test_site_structure_links_and_idempotency(tmp_path,event):
    make_product(tmp_path,event);build_site(tmp_path)
    root=tmp_path/'site';before={p:p.read_text() for p in root.rglob('*.html')}
    assert 'not built' in before[root/'index.html'] and '--products tsmap' in before[root/'index.html']
    assert 'Light curve' in before[root/'index.html']
    build_site(tmp_path)
    for p,old in before.items():
        scrub=lambda s:re.sub(r'Generated UTC: [^|]+','Generated UTC: ',s)
        assert scrub(old)==scrub(p.read_text())
        links=Links();links.feed(p.read_text())
        for url in links.urls:
            if not urlsplit(url).scheme:
                parsed=urlsplit(url);target=p.parent/unquote(parsed.path)
                assert target.exists(),url
                if parsed.fragment:assert 'id="'+parsed.fragment+'"' in target.read_text(),url
    text=next((root/'AT2026nlu').glob('summary.html')).read_text()
    assert 'Provenance' in text and 'Test method' in text


def test_retention_requires_verified_products_and_ownership(tmp_path,event):
    run=tmp_path/'runs/owned';run.mkdir(parents=True)
    src=run/'srcmaps.fits';src.write_bytes(b'unique source maps')
    keep=run/'ccube.fits';keep.write_bytes(b'keep')
    (run/'prep_meta.json').write_text('{"edisp_bins":-2}')
    r=make_product(tmp_path,event)
    original=sha256(src)
    result=retention(tmp_path,run,[r]);assert not src.exists() and keep.exists()
    assert result['file']['sha256']==original and result['file']['bytes']==18
    assert 'edisp_bins=-2' in result['gtsrcmaps_command']
    assert 'regenerate-srcmaps' in result['regenerate_command']
    assert retention(tmp_path,run,[r])==result
    outside=tmp_path/'reference';outside.mkdir();(outside/'srcmaps.fits').write_bytes(b'read only')
    assert retention(tmp_path,outside,[r])['status']=='read_only_reference'
    assert (outside/'srcmaps.fits').exists()
    src.write_bytes(b'new');Path(r['files'][0]['path']).write_text('tampered')
    with pytest.raises(ValueError):retention(tmp_path,run,[r])
    assert src.exists()


def test_finality_demands_refetch_evidence():
    assert maturity({},10)=='WAITING_DATA'
    e=dict(ft1_horizon=400000,ft2_horizon=400000)
    assert maturity(e,10)=='PROVISIONAL'
    assert maturity(dict(e,ft2_refetched_met=300000,snapshot_met=300000),10)=='FINAL'


def test_profile_first_downward_crossing_and_no_endpoint():
    ul,status=profile_crossing([1.,10.,100.],[0.,-1.,-2.],0)
    assert status=='ok' and ul==pytest.approx(10*10**.355)
    assert profile_crossing([1,10],[0,-.1],0)==(None,'NO_CROSSING')
    assert profile_crossing([1,10,100],[0,1,0],0)==(None,'NO_CROSSING')
    ul,status=profile_crossing([1,10,100,1000],[0,-1,-2,-400],0,fit_status=[0,0,0,156])
    assert status=='ok' and ul==pytest.approx(10*10**.355)
    assert profile_crossing([1,10,100],[0,-1,-2],0,fit_status=[0,156,0])==(None,'FIT_FAILED')


def test_dropout_rule_has_no_wraparound():
    a=np.ones((5,5))*.1;a[0,0]=.4;a[0,1]=0;a[-1,-1]=0
    m=flagged(a);assert m[0,1] and not m[-1,-1]


@pytest.mark.parametrize('choice,n',[('n:3',3),('3',3),('fixed:4',3),('log:4',4)])
def test_time_edges_cover_span_without_overlap(choice,n):
    edges,info=time_edges(100,110,100,choice,'sn')
    assert len(edges)==n+1 and edges[0]==100 and edges[-1]==110 and np.all(np.diff(edges)>0)


def test_sn_flash_does_not_read_or_run_triplets(tmp_path,event):
    r,f=flash(tmp_path,event);assert r['status']=='not_applicable' and f==[]


def test_coincidence_date_bracket_membership_and_hashed_pages(tmp_path):
    calls=[]
    class Client:
        def _get(self,endpoint,params):
            calls.append((endpoint,params))
            if endpoint=='/api/gcn_event':
                return {'events':[{'dateobs':'2026-10-22T00:00:00','localizations':[{'name':'large_circle'}]},
                                  {'dateobs':'2026-10-24T00:00:00','localizations':[{'name':'outside'}]}],'totalMatches':2}
            assert params['startDate'] and params['endDate'] and params['localizationCumprob']==.9
            return {'sources':[{'id':'TARGET'}],'totalMatches':1}
    result,files=query_coincidences(Client(),'TARGET','2026-10-21','2026-10-23',tmp_path,
                                    saved_start='2001-01-01',saved_end='2026-10-25')
    assert len(result['matches'])==1 and len(calls)==2 and len(files)==2
    assert all(sha256(f['path'])==f['sha256'] for f in files)
    assert calls[1][1]['startDate']=='2001-01-01'  # not the optical detection bracket


def test_config_category_never_opens_agent_and_requeue(toy_repo):
    class Agent:
        def open(self,*a):raise AssertionError('Config must not reach autofix')
    ledger=Ledger(toy_repo/'RubinLAT_data');item=ledger.add(dict(orcus_id='A',channel='sn'))
    supervisor=Supervisor(toy_repo,ledger,autofix=Agent())
    for e in (ConfigError('RUBINLAT_FGL missing'),FileNotFoundError('catalog'),NotADirectoryError('path'),ImportError('env')):
        assert failure_category(e)=='ENV/CONFIG'
        supervisor.failure(item,'prep',e)
        row=ledger.get(item['id']);assert row['state']=='held_config' and row['config_message']
        ledger.ready();assert ledger.get(item['id'])['state']=='held_config'
    row=ledger.requeue(item['id']);assert row['state']=='queued' and row['config_message'] is None
    with pytest.raises(ValueError):ledger.requeue(item['id'])
    with pytest.raises(ValueError):ledger.requeue(987654)


def test_product_names_and_unsafe_events():
    assert parse_products('summary,tsmap,lc,sed')==['SUMMARY','POSITION','LIGHTCURVE','SPECTRUM']
    with pytest.raises(ValueError):parse_products('wrong')
    with pytest.raises(ValueError):slug('..')


def test_json_schema_rejects_corrupt_digest(tmp_path,event):
    import jsonschema
    schema=json.loads((Path(__file__).parents[1]/'product.schema.json').read_text())
    r=make_product(tmp_path,event)
    jsonschema.validate(r,schema)
    with pytest.raises(jsonschema.ValidationError):jsonschema.validate({**r,'content_sha256':'bad'},schema)


def test_half_up_numeric_formatter():
    from engine.product_render import format_number
    assert format_number(1.235)=='1.24'
    assert format_number(2.345e-9)=='2.35E-9'
    assert format_number(None)=='unavailable'
    from engine.product_policy import verdict
    records={'SUMMARY':{'finality':'PROVISIONAL','numbers':{'rows':[{'TS_g2':2.675,'fit_qc':{'status':'PASS'}}]}}}
    assert 'TS_g2=2.68' in verdict(records)


def test_unavailable_preparation_is_published_without_fermitools(tmp_path,event,monkeypatch):
    from engine import products
    run=tmp_path/'runs/empty';run.mkdir(parents=True)
    monkeypatch.setattr(products,'environment',lambda *args:{})
    monkeypatch.setattr(products,'code_stamp',lambda *args:{'dep_set_sha':'a'*64})
    result=products.build_unavailable_event(tmp_path,event,run,'FAIL_too_few_events')
    assert Path(result['site']).exists()
    records=current_products(tmp_path,event['name'])
    assert records['SUMMARY']['status']=='pending'
    assert records['SUMMARY']['numbers']['rows']==[]


def test_phase2_cli_routes_without_ledger_mutation(monkeypatch,tmp_path,event,capsys):
    from engine import rubinlat_orcus,products,product_render
    monkeypatch.setattr(products,'resolve_event',lambda data,identifier:(event,tmp_path))
    calls=[]
    monkeypatch.setattr(products,'build_event',lambda *a,**kw:calls.append((a,kw)) or {'ok':True})
    assert rubinlat_orcus.main(['products','ZTF26aayhboi','--products','lc','--lc-bins','n:3','--emin','100'])==0
    assert calls[0][1]['products']=='lc' and calls[0][1]['lc_bins']=='n:3'
    assert not (tmp_path/'data/state/ledger.sqlite3').exists()


def test_gtfindsrc_parser_refuses_missing_or_nonphysical_results():
    from engine.product_science import parse_gtfindsrc
    assert parse_gtfindsrc('1 2 3 .12\nfinal values: 154.77 46.45\n')==(154.77,46.45,.12)
    with pytest.raises(ValueError):parse_gtfindsrc('no convergence')
    with pytest.raises(ValueError):parse_gtfindsrc('1 2 3 -1\nfinal values: 154.77 46.45\n')


def test_provisional_and_qc_verdicts_never_claim_detection():
    from engine.product_policy import verdict
    r={'SUMMARY':{'finality':'PROVISIONAL','numbers':{'rows':[{'TS_g2':32.,'window':'test','fit_qc':{'status':'PASS'}}]}}}
    assert 'watch' in verdict(r) and 'DETECTION' not in verdict(r)
    r['SUMMARY']['numbers']['rows'][0]['fit_qc']['status']='FAIL'
    assert 'no scientific claim' in verdict(r)


def test_product_files_with_same_basename_remain_distinct(tmp_path,event):
    paths=[]
    for i in range(3):
        d=tmp_path/str(i);d.mkdir();p=d/'fit.json';p.write_text(json.dumps({'bin':i}));paths.append(p)
    r=publish(tmp_path,event,'LIGHTCURVE',numbers={'rows':[]},method='test',parameters={},
              inputs=[],files=[file_record(p,f'bin {i}') for i,p in enumerate(paths)],
              stamp={'dep_set_sha':'a'*64},env={})
    assert len({f['path'] for f in r['files']})==3
    assert all(sha256(f['path'])==f['sha256'] for f in r['files'])


def test_product_fit_qc_uses_actual_optimizer_validity(monkeypatch):
    from types import SimpleNamespace
    from engine import rubinlat_search
    from engine.product_likelihood import fit_quality
    valid=[True]
    opt=SimpleNamespace(userIsValid=lambda:valid[0],userHasCovariance=lambda:True,
                        userCovarianceStatus=lambda:3,minuitIsValid=lambda:True,
                        minuitIsAccurate=lambda:True,userEdm=lambda:1e-8)
    like=SimpleNamespace(optObject=opt)
    def fake(*a,**k):return 0,dict(free_params=[],bad_errors=[],covariance_available=True)
    monkeypatch.setattr(rubinlat_search,'_fit_with_status',fake)
    assert fit_quality(like,'TARGET')[1]['status']=='PASS'
    valid[0]=False
    assert fit_quality(like,'TARGET')[1]['status']=='FAIL'


def test_class_defaults_and_explicit_ccsn_override():
    _,s=time_edges(0,20*86400,0,None,'sn','SLSN-I')
    assert s['specification']=='fixed:1296000' and not s['companion_fixed_seconds']
    _,c=time_edges(0,20*86400,0,None,'sn','SN IIb')
    assert c['specification']=='fixed:86400' and c['companion_fixed_seconds']==[259200.,604800.]
    _,n=time_edges(0,20*86400,0,'n:3','sn','SN IIb')
    assert not n['default'] and not n['companion_fixed_seconds']


def test_slsn_neighbor_census_restores_and_frees_only_above_threshold(monkeypatch):
    from types import SimpleNamespace
    from engine import product_science,product_likelihood
    import sys
    class Param:
        def __init__(self,free=False):self.free=free
        def isFree(self):return self.free
        def setFree(self,v):self.free=v
    params={n:Param(n=='4FGL already') for n in ('TARGET','Galactic','4FGL high','4FGL threshold','4FGL low','4FGL already')}
    values={'4FGL high':16.1,'4FGL threshold':16.,'4FGL low':2.,'4FGL already':1.}
    like=SimpleNamespace(sourceNames=lambda:list(params),normPar=lambda n:params[n],
                         syncSrcParams=lambda n:None,Ts=lambda n,**kw:values[n])
    class State:
        def __init__(self,like):self.free={n:p.free for n,p in params.items()}
        def restore(self):
            for n,v in self.free.items():params[n].free=v
    monkeypatch.setitem(sys.modules,'LikelihoodState',SimpleNamespace(LikelihoodState=State))
    monkeypatch.setattr(product_science,'fit_g2',lambda *a,**kw:{})
    monkeypatch.setattr(product_likelihood,'fit_quality',lambda *a:(0,{}))
    rows=product_science.slsn_neighbor_policy(like,'TARGET',100,1e5)
    assert len(rows)==4
    assert {n for n,p in params.items() if p.free}=={'4FGL high','4FGL already'}


def test_analytic_flux_checker_catches_measurement_mutations(tmp_path):
    from engine.product_validate import check_fit
    import math
    xml=tmp_path/'model.xml'
    xml.write_text('''<source_library><source name="TARGET"><spectrum type="PowerLaw">
      <parameter name="Prefactor" value="2" scale="1e-12" error="0.2" free="1"/>
      <parameter name="Index" value="-2" scale="1" free="0"/>
      <parameter name="Scale" value="1000" scale="1" free="0"/>
    </spectrum></source></source_library>''')
    # Integral of E^-2 and E^-1, evaluated independently of the renderer or LAT API.
    x=np.geomspace(100,100000,100);f=2e-6*np.trapz(1/x,np.log(x))
    x=np.geomspace(100,100000,1000);fe=.2e-6*np.trapz(1/x,np.log(x))
    e=2e-6*math.log(1000)*1.602176634e-6
    row=dict(emin_mev=100.,emax_mev=100000.,photon_flux=f,energy_flux=e,
             photon_flux_err=fe,energy_flux_err=.1*e,TS_raw=-.4,TS_g2=0.,TS_free=None)
    assert check_fit(row,xml,'TARGET')==[]
    for key in ('photon_flux','energy_flux','photon_flux_err','energy_flux_err'):
        assert any(key in error for error in check_fit({**row,key:row[key]*1.1},xml,'TARGET'))
    assert any('TS_g2' in error for error in check_fit({**row,'TS_g2':3.},xml,'TARGET'))


def test_printed_measurement_checker_is_mutation_sensitive():
    from engine.product_validate import check_printed_summary
    row={'TS_g2':1.235,'photon_flux':2.345e-9,'TS_free':None}
    text='TS_g2: 1.24\nphoton_flux: 2.35E-9\nTS_free: unavailable\n'
    assert check_printed_summary(text,row)==[]
    assert check_printed_summary(text.replace('1.24','1.23'),row)==['Printed numeric mismatch: TS_g2']
    assert check_printed_summary(text.replace('2.35E-9','2.35E-8'),row)==['Printed numeric mismatch: photon_flux']


def test_grb_default_lc_refuses_impossible_probability_count(monkeypatch,tmp_path,event):
    from astropy.io import fits
    from engine import product_science as science
    monkeypatch.setattr(science,'coverage',lambda source:{'met_start':0.,'met_stop':100.})
    def fake_gt(tool,**params):
        assert tool=='gtsrcprob'
        cols=[fits.Column(name='TIME',array=[1.,2.,3.],format='D'),
              fits.Column(name=event['source_name'],array=[.95,.96,.4],format='D')]
        fits.HDUList([fits.PrimaryHDU(),fits.BinTableHDU.from_columns(cols,name='EVENTS')]).writeto(params['outfile'])
    monkeypatch.setattr(science,'run_gt',fake_gt)
    def forbidden(*a,**kw):raise AssertionError('No eligible bin may be prepared')
    monkeypatch.setattr(science,'prepare_time_bin',forbidden)
    result,files=science.lightcurve(tmp_path,{**event,'channel':'grb'},tmp_path,None,100.,1e5)
    assert result['status']=='pending' and result['rows']==[] and result['n_prob_gt09']==2
    assert len(files)==1


def test_refresh_preserves_grid_recovers_valid_ul_and_is_idempotent(monkeypatch,tmp_path,event):
    from engine import products
    row=dict(bin=0,TS_g2=0.,emin_mev=100.,emax_mev=1e5,profile_flux=[1.,10.,100.,1000.],
             profile_loglike=[0.,-1.,-2.,-400.],profile_fit_status=[0,0,0,156],
             profile_peak_delta=0.,profile_status='FIT_FAILED',ul95_profile=None,fit_qc={'status':'PASS'})
    stale=tmp_path/'fit.json';stale.write_text('{"stale":true}')
    r=publish(tmp_path,event,'LIGHTCURVE',numbers={'rows':[row]},method='test',parameters={},
              inputs=[],files=[file_record(stale,'bin 0 fit')],stamp={'dep_set_sha':'a'*64},env={})
    original=Path(r['provenance']).read_bytes()
    monkeypatch.setattr(products,'figure',lambda *a:[])
    monkeypatch.setattr(products,'build_report',lambda *a:{})
    monkeypatch.setattr(products,'build_site',lambda *a:'site')
    products.refresh_artifacts(tmp_path,event['name'])
    updated=current_products(tmp_path,event['name'])['LIGHTCURVE']
    value=updated['numbers']['rows'][0]
    assert value['profile_status']=='ok' and value['ul95_profile']==pytest.approx(10*10**.355)
    assert value['profile_fit_status']==[0,0,0,156] and value['profile_failed_indices']==[3]
    assert Path(r['provenance']).read_bytes()==original
    assert all(sha256(f['path'])==f['sha256'] for f in updated['files'])
    prov=json.loads(Path(updated['provenance']).read_text())
    assert any(f['role']=='pre-refresh product record' for f in prov['inputs'])
    products.refresh_artifacts(tmp_path,event['name'])
    assert current_products(tmp_path,event['name'])['LIGHTCURVE']==updated


def test_normalization_retries_optimizer_failure_without_shopping_for_qc(monkeypatch):
    from types import SimpleNamespace
    from engine import product_likelihood as likelihood
    import sys
    class Param:
        def __init__(self,value):self.v=value
        def getValue(self):return self.v
        def setValue(self,value):self.v=value
        def isFree(self):return True
        def getBounds(self):return (0.,100.)
    pars={'T':Param(1.),'B':Param(2.)};starts=[]
    like=SimpleNamespace(normPar=lambda n:pars[n],sourceNames=lambda:list(pars),syncSrcParams=lambda n:None)
    class State:
        def __init__(self,like):self.values={n:p.v for n,p in pars.items()}
        def restore(self):
            for n,v in self.values.items():pars[n].v=v
    monkeypatch.setitem(sys.modules,'LikelihoodState',SimpleNamespace(LikelihoodState=State))
    def fake(*a):
        starts.append(pars['T'].v)
        if len(starts)<3:raise RuntimeError('No convergence')
        return 0,{'status':'FAIL','bad_errors':['B']}
    monkeypatch.setattr(likelihood,'fit_quality',fake)
    rc,q,attempts=likelihood.fit_normalization(like,'T')
    assert rc==0 and q['status']=='FAIL' and starts==[1.,.001,.01]
    assert pars['B'].v==2. and [r['status'] for r in attempts]==[-1,-1,0]


def test_spectrum_retains_successful_bands_around_a_failed_fit(monkeypatch,tmp_path,event):
    from engine import product_science as science
    monkeypatch.setattr(science,'open_likelihood',lambda *a,**kw:None)
    calls=[]
    def fake(like,name,**kw):
        calls.append(kw['emin'])
        if len(calls)==2:raise RuntimeError('All starts failed')
        (Path(kw['out'])/'model_g2.xml').write_text('<model/>')
        return dict(TS_g2=1.,photon_flux=1e-9,photon_flux_err=1e-10,ul95_profile=2e-9,
                    emin_mev=kw['emin'],emax_mev=kw['emax'],fit_qc={'status':'PASS'})
    monkeypatch.setattr(science,'fit_g2',fake)
    result,files=science.spectrum(tmp_path,event,tmp_path,{},100.,1e5)
    assert len(result['rows'])==6 and result['failed_bands']==1 and result['status']=='failed'
    assert result['rows'][1]['TS_g2'] is None and result['rows'][-1]['TS_g2']==1.
    assert len(list(tmp_path.glob('band_*/fit.json')))==6
    assert (tmp_path/'partial_spectrum.json').is_file()
    assert all(sha256(f['path'])==f['sha256'] for f in files)


def test_cached_lc_preparation_must_match_requested_edges(monkeypatch,tmp_path,event):
    from engine import product_science as science
    source=tmp_path/'source';cached=tmp_path/'cached';out=tmp_path/'out'
    for p in (source,cached,out):p.mkdir()
    monkeypatch.setattr(science,'coverage',lambda p:{'met_start':0.,'met_stop':100.} if p==source else {'met_start':0.,'met_stop':99.})
    def forbidden(*a,**kw):raise AssertionError('No likelihood call on mismatched cached edges')
    monkeypatch.setattr(science,'open_likelihood',forbidden)
    with pytest.raises(ConfigError,match='time edges'):
        science.lightcurve(source,event,out,'n:1',100.,1e5,prepared=cached)
