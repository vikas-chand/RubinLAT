"""V-P4-01: one revision across the page, catalogue and archived manifest."""
from pathlib import Path
import copy
import json
import re
import shutil
import tarfile
import zipfile
import pytest
from engine.product_render import render_event_pages,build_index,build_site
from engine.tests.test_products import event,make_product


def revisions(page):
    text=page.read_text()
    return int(re.search(r', revision r(\d+)',text)[1]),int(re.search(r'Revision: (\d+)',text)[1])


def stored(event,tk,rev,product='SUMMARY'):
    return dict(event=event,product=product,t_k=tk,revision=rev,
                generated_utc='2026-11-05T00:00:00Z',finality='FINAL',
                numbers={'TS_g2':float(rev)},files=[],code={})


def render(tmp_path,event,records):
    base=tmp_path/'site/event'
    render_event_pages(tmp_path,event,base,records,plot=False)
    build_index(tmp_path)
    return base


def test_V_P4_01_product_header_footer_choose_same_record(tmp_path,event):
    base=render(tmp_path,event,[stored(event,1000,5),stored(event,2000,1)])
    assert revisions(base/'summary.html')==(1,1)
    assert revisions(base/'index.html')==(5,5)


def test_V_P4_01_new_checkpoint_advances_event_counter(tmp_path,event):
    first=stored(event,1000,1)
    base=render(tmp_path,event,[first])
    assert revisions(base/'index.html')==(1,1)
    first=stored(event,1000,2)
    render(tmp_path,event,[first])
    assert revisions(base/'index.html')==(2,2)
    render(tmp_path,event,[first,stored(event,2000,1)])
    for page in ('index.html','data.html','lightcurve.html'):
        assert revisions(base/page)==(3,3)
    assert revisions(base/'summary.html')==(1,1)


def test_V_P4_01_any_product_change_and_withdrawal_advance_site(tmp_path,event):
    records=[stored(event,2000,5),stored(event,1000,1,'IMAGE')]
    base=render(tmp_path,event,records)
    assert revisions(base/'index.html')==(5,5)
    records[1]=stored(event,1000,2,'IMAGE')
    render(tmp_path,event,records)
    assert revisions(base/'index.html')==(6,6)
    assert revisions(base/'summary.html')==(5,5)
    assert revisions(base/'image.html')==(2,2)
    render(tmp_path,event,records[:1])
    assert revisions(base/'index.html')==(7,7)
    render(tmp_path,event,[])
    assert revisions(base/'index.html')==(8,8)


@pytest.mark.parametrize('coverage,expected',[
    ({'met_start':100.,'met_stop':1100.,'ft1_horizon':1100.,'ft2_horizon':2100.},'Recorded LAT coverage ends at MET 1100.0 (T0+1000.0 s)'),
    ({'met_stop':1100.},'Recorded LAT coverage ends at MET 1100.0 (T0+1000.0 s)'),
    ({'ft1_horizon':1100.},'Recorded LAT horizon: ft1_horizon MET 1100.0'),
    ({'ft1_horizon':2100.,'ft2_horizon':1100.},'Recorded LAT coverage ends at MET 1100.0 (T0+1000.0 s)'),
])
def test_V_P4_01_header_uses_stored_horizon(tmp_path,event,coverage,expected):
    r=make_product(tmp_path,event)
    r['parameters']['coverage']=coverage
    path=tmp_path/'products/AT2026nlu/SUMMARY/SUMMARY.json'
    path.write_text(json.dumps(r));before=path.read_bytes()
    build_site(tmp_path)
    page=tmp_path/'site/AT2026nlu/summary.html'
    assert expected in page.read_text()
    assert 'checkpoint: not recorded for this product' in page.read_text()
    assert path.read_bytes()==before
    del r['parameters']['coverage'];path.write_text(json.dumps(r));build_site(tmp_path)
    assert 'LAT data horizon / checkpoint: not recorded for this product' in page.read_text()


def test_V_P4_01_manifest_and_catalogue_match_every_page(tmp_path,event):
    r=make_product(tmp_path,event,product='LIGHTCURVE')
    # This minimal stored fixture does not contain time bins.
    r['numbers']['rows']=[]
    (tmp_path/'products/AT2026nlu/LIGHTCURVE/LIGHTCURVE.json').write_text(json.dumps(r))
    for value in range(5):make_product(tmp_path,event,value=value)
    build_site(tmp_path);base=tmp_path/'site/AT2026nlu'
    assert revisions(base/'lightcurve.html')==(1,1)
    manifest=json.loads((base/'bundle_manifest.json').read_text())
    assert manifest['site_revision']==5
    descriptor=json.loads(next((tmp_path/'site/events').glob('*.json')).read_text())
    assert descriptor['revision']==manifest['site_revision']
    assert descriptor['page_revisions']==manifest['pages']
    for product,version in manifest['pages'].items():
        if version['revision'] is None:continue
        page=base/('index.html' if product=='EVENT' else product.lower()+'.html')
        assert revisions(page)==(version['revision'],)*2
    index=(tmp_path/'site/index.html').read_text()
    assert 'event-site revision r5' in index
    assert re.search(r'lightcurve.html[^>]*>Light curve</a> <span[^>]*>r1</span>',index)
    assert re.search(r'summary.html[^>]*>Summary</a> <span[^>]*>r5</span>',index)
    with tarfile.open(base/'products.tar.gz') as tar,zipfile.ZipFile(base/'products.zip') as z:
        assert tar.extractfile('bundle_manifest.json').read()==z.read('bundle_manifest.json')==(base/'bundle_manifest.json').read_bytes()


def test_V_P4_01_pure_render_relocation_and_record_order_keep_counter(tmp_path,event):
    records=[stored(event,1000,3),stored(event,2000,1)]
    original=copy.deepcopy(records);base=render(tmp_path,event,records)
    assert revisions(base/'index.html')==(3,3)
    state=(base/'page_revisions.json').read_bytes()
    render(tmp_path,event,list(reversed(records)))
    assert (base/'page_revisions.json').read_bytes()==state
    before=(base/'products.zip').read_bytes()
    relocated=tmp_path/'relocated';shutil.copytree(tmp_path/'site',relocated/'site')
    newbase=render(relocated,event,records)
    assert revisions(newbase/'index.html')==(3,3)
    assert (newbase/'page_revisions.json').read_bytes()==state
    assert (newbase/'products.zip').read_bytes()==before
    assert records==original
