"""X1–X10: stored-page contracts and the P3 verifier's withdrawal regression."""
from pathlib import Path
from urllib.parse import urlsplit,unquote
from xml.etree import ElementTree as ET
import hashlib
import json
import tarfile
import zipfile
import pytest
from engine.product_render import build_site
from engine.r5_render import render
from engine import r5_products
from engine.tests.test_products import make_product,event
from engine.tests.test_r5_tsmaps_p3 import fixture,execute,record


def text(path):return Path(path).read_text()
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def r5(tmp_path,toy_repo):
    state,runner,stages=fixture(tmp_path,toy_repo,{(10000,'bin'):(5.,'PASS')})
    execute(state,runner,10000)
    return state,runner,stages,r5_products.event_root(state.data,'gcn:test')


def test_X1_index_years_order_and_held_reason(tmp_path,event):
    from engine.tests.test_r5 import state_target
    state=state_target(tmp_path)
    with state.connect() as db:db.execute("update r5_events set status='held_config',config_message='test scope rule'")
    with state.connect() as db:
        for row in db.execute('select id,payload from r5_snapshots').fetchall():
            payload=json.loads(row['payload']);payload['meta'].pop('t0_met',None);payload['t0_mjd']=60000.
            db.execute('update r5_snapshots set payload=? where id=?',(json.dumps(payload),row['id']))
        db.execute('update r5_events set anchor_revision=NULL')
    tmp_path=state.data
    make_product(tmp_path,event)
    older=dict(event,name='Older',orcus_id='old',t0_met=0.)
    make_product(tmp_path,older)
    build_site(tmp_path);page=text(tmp_path/'site/index.html')
    assert 'aria-label="Year"' in page and 'year-2023.html' in page and 'year-2001.html' in page and '>All</a>' in page
    assert page.index('AT 2026nlu')<page.index('Older')
    assert 'T0 (UTC / MET)' in page and 'Status / last checkpoint' in page
    assert 'Events with no LAT data yet or held by scope rules' in page and 'test scope rule' in page
    assert 'not built' in page and 'No stored Position product.' in page and '--products tsmap' in page


def test_X2_header_uses_record_revision_and_versions(tmp_path,toy_repo):
    state,runner,stages,base=r5(tmp_path,toy_repo)
    page=text(base/'position.html');rec=max([record(state,10000,role) for role in ('bin','cum')],key=lambda r:r['generated_utc'])
    assert 'Last updated after the LAT data horizon reached T0+10000 s (checkpoint 10000 s), revision r1' in page
    assert 'Orcus ID: gcn:test' in page and 'Fermitools:' in page and 'Pipeline:' in page
    assert rec['generated_utc'] in page


def test_X3_related_bar_stored_source_and_gcn(tmp_path,event):
    e=dict(event,channel='grb',source_url='https://orcus.example/source/stored',gcn_circulars=[12345])
    make_product(tmp_path,e);build_site(tmp_path)
    for page in (tmp_path/'site/AT2026nlu').glob('*.html'):
        s=text(page);assert 'aria-label="Related pages"' in s
        assert 'https://orcus.example/source/stored' in s and 'https://gcn.nasa.gov/circulars/12345' in s
        assert all(p+'.html' in s for p in ('summary','position','lightcurve','spectrum','image','flash','coincidences','data'))


def test_X4_quality_notices_windows_reasons(tmp_path,event):
    r=make_product(tmp_path,event,product='LIGHTCURVE');p=tmp_path/'products/AT2026nlu/LIGHTCURVE/LIGHTCURVE.json'
    rows=[]
    for i,outcome in enumerate(('no_exposure','excluded_sun','fit_failed','waiting_data')):
        rows.append(dict(met_start=100+i*10,met_stop=110+i*10,outcome=outcome,fit_qc={'status':'FAIL' if i==2 else 'PASS'},qc_reason='optimizer diagnostic',moon_warning='near Moon',neighbour_warnings=['variable neighbour'],TS_g2=1.,ul95_profile=None))
    r['numbers']['rows']=rows;p.write_text(json.dumps(r));build_site(tmp_path)
    s=text(tmp_path/'site/AT2026nlu/lightcurve.html')
    assert 'Data-quality notices' in s and '[0, 10] s since T0' in s
    assert all(x in s for x in ('not in LAT view','Sun-excluded','QC-failed','optimizer diagnostic','waiting for data','Moon','neighbour-flare'))
    assert 'kept as diagnostics, not plotted' in s


def test_X5_lightcurve_panels_table_downloads_and_bin_link(tmp_path,toy_repo):
    state,runner,stages,base=r5(tmp_path,toy_repo)
    page=text(base/'lightcurve.html');rec=record(state,10000)
    assert 'TS_g2 versus time' in page and 'Per-bin measurements' in page and '95% upper limits' in page
    for name in ('flux_data','ts_g2_data'):
        assert (base/(name+'.csv')).is_file() and (base/(name+'.json')).is_file()
    assert 'Livetime [s]' in page and 'Flags' in page and '>1e-08</a>' in page
    assert '10000_bin/POSITION/r1/index.html' in text(base/'lightcurve.svg')


def test_X6_position_windows_estimator_and_systematics(tmp_path,toy_repo):
    state,runner,stages,base=r5(tmp_path,toy_repo)
    s=text(base/'position.html')
    assert 'cumulative [0, 10000]' in s and 'bin [9000, 10000]' in s
    assert 'not a localization' in s and 'Estimator:' in s and 'about.html#systematics' in s
    assert 'about.html#systematics' in text(Path(record(state,10000)['record_path']).with_name('index.html'))


def test_X7_bundles_and_individual_sha256(tmp_path,event):
    make_product(tmp_path,event);build_site(tmp_path);base=tmp_path/'site/AT2026nlu'
    assert (base/'products.tar.gz').is_file() and (base/'products.zip').is_file()
    manifest=json.loads(text(base/'downloads.json'))
    with tarfile.open(base/'products.tar.gz') as tar,zipfile.ZipFile(base/'products.zip') as z:
        for m in manifest:
            assert hashlib.sha256(tar.extractfile(m['name']).read()).hexdigest()==m['sha256']
            assert hashlib.sha256(z.read(m['name'])).hexdigest()==m['sha256']
    for p in base.glob('*.html'):
        assert 'Data products' in text(p) and sha(base/'products.zip') in text(p)
    before=sha(base/'products.zip');build_site(tmp_path);assert sha(base/'products.zip')==before


def test_X8_all_docs_anchors_and_no_adopted_systematic_number(tmp_path,event):
    make_product(tmp_path,event);build_site(tmp_path);doc=tmp_path/'site/about.html'
    assert doc.exists()
    for anchor in ('products','not-in-lat-view','upper-limits','ts-map-estimator','quality-flags','ebl-labelling','systematics','revisions'):
        assert 'id="'+anchor+'"' in text(doc)
        assert 'about.html#'+anchor in text(tmp_path/'site/AT2026nlu/summary.html')
    assert 'calibration is being finalized in the LAT localization-systematics project' in text(doc)
    assert 'until the PI adopts one' in text(doc)


def test_X9_regeneration_follows_stored_revision(tmp_path,event,monkeypatch):
    r=make_product(tmp_path,event);build_site(tmp_path);page=tmp_path/'site/AT2026nlu/summary.html'
    assert 'revision r1' in text(page)
    r=make_product(tmp_path,event,value=5.);build_site(tmp_path)
    assert 'revision r2' in text(page) and r['created_utc'] in text(page)
    build_site(tmp_path);assert 'revision r2' in text(page)
    # A slow first writer must not overwrite a catalogue containing a newly arrived event.
    import threading
    from concurrent.futures import ThreadPoolExecutor
    from engine import product_render as renderer
    entered=threading.Event();release=threading.Event();started=threading.Event();done=threading.Event()
    original=renderer.html_page
    def delayed(path,*args,**kwargs):
        if Path(path)==tmp_path/'site/index.html' and not entered.is_set():
            entered.set();assert release.wait(10)
        return original(path,*args,**kwargs)
    monkeypatch.setattr(renderer,'html_page',delayed)
    def second():
        started.set();renderer.build_index(tmp_path);done.set()
    with ThreadPoolExecutor(max_workers=2) as pool:
        first=pool.submit(renderer.build_index,tmp_path)
        try:
            assert entered.wait(5)
            descriptor=json.loads(next((tmp_path/'site/events').glob('*.json')).read_text())
            descriptor.update(event=dict(event,name='New arrival',orcus_id='new',t0_met=200.),has_lat=False,available={},base=None)
            (tmp_path/'site/events/new.json').write_text(json.dumps(descriptor))
            later=pool.submit(second);assert started.wait(5)
            assert not done.wait(1), 'Concurrent index writer escaped publication lock'
        finally:release.set()
        first.result(timeout=10);later.result(timeout=10)
    assert 'New arrival' in text(tmp_path/'site/index.html')


def test_X10_render_changes_no_records_plans_or_identity(tmp_path,toy_repo):
    state,runner,stages,base=r5(tmp_path,toy_repo)
    files=list((state.data/'r5_products').rglob('record.json'))+list((state.data/'r5_products').rglob('current.json'))
    before={p:sha(p) for p in files};plans=[i['plan'] for i in state.items()];calls=list(stages.calls)
    render(state.data,state,'gcn:test');build_site(state.data)
    assert (base/'data.html').exists() and (base/'products.tar.gz').exists()
    assert before=={p:sha(p) for p in files} and plans==[i['plan'] for i in state.items()] and calls==stages.calls


def test_V_P3_01_final_to_empty_replaces_current_plot(tmp_path,toy_repo):
    from engine.tests.test_r5 import prepared,bundle,T0
    state,runner,stages,base=r5(tmp_path,toy_repo)
    old=record(state,10000);oldbytes=Path(old['record_path']).read_bytes();svg=(base/'lightcurve.svg').read_bytes()
    stages.b=prepared(tmp_path/'empty_bundle',bundle(tmp_path/'empty_raw',stop=T0+400000,zero=slice(None)))
    stages.b['evidence'].update(full_window_refetch=True,ft2_refetched_met=T0+400000,provisional_query_url='offline://earlier-query')
    execute(state,runner,10000)
    assert record(state,10000) is None and Path(old['record_path']).read_bytes()==oldbytes
    assert (base/'lightcurve.svg').read_bytes()!=svg
    assert not [n for n in ET.parse(base/'lightcurve.svg').iter() if n.tag.endswith('}a')]
    assert 'No current plottable bins' in text(base/'lightcurve.svg')
    for page in ('index.html','lightcurve.html'):
        assert '10000_bin/POSITION/r1/index.html' not in text(base/page)


def test_V_P3_01_revised_flux_does_not_link_old_map(tmp_path,toy_repo):
    state,runner,stages,base=r5(tmp_path,toy_repo)
    prior=record(state,10000);summary=record(state,10000,'bin','SUMMARY')
    r5_products.publish(state.data,summary['event'],summary['plan'],'bin','SUMMARY',
        dict(summary['numbers'],photon_flux=2e-8),evidence=summary['evidence'],inputs=summary['inputs'],
        science_digest='new-delivery-awaiting-map',stamp=summary['code'],finality=summary['finality'])
    render(state.data,state,'gcn:test')
    assert r5_products.current(state.data,'gcn:test',10000,'bin','POSITION')['record_path']==prior['record_path']
    assert not [n for n in ET.parse(base/'lightcurve.svg').iter() if n.tag.endswith('}a')]
    assert 'No stored POSITION for this bin' in text(base/'lightcurve.html')
    assert 'bin [9000, 10000]' not in text(base/'position.html')
