"""R4 follow-up protections; no Fermitools or ephemeris calls in unit tests."""
import json
import shutil
from pathlib import Path
import numpy as np
import pytest
from astropy.io import fits
from engine.r5_policy import recipe
from engine.r5_recipes import measurement
from engine.tests.test_r5 import bundle,T0


def test_R4_1_free_index_refit_preserves_Gamma2_XML(tmp_path):
    b=bundle(tmp_path/'run',count=1);run=tmp_path/'run';shutil.copyfile(b['ph_files'][0],run/'gtmktime.fits')
    def fit(wd,name,*,out,free_index,**kw):
        out=Path(out);(out/'model_g2.xml').write_text('rerun' if free_index else 'original Gamma=2')
        if free_index:(out/'model_free.xml').write_text('free index')
        return dict(TS_g2=15.,TS_free=20.,gamma=2.3,gamma_err=.2,gamma_fixed=not free_index,fit_qc={'status':'PASS'})
    result=measurement(run,{'source_name':'target'}, {'recipe':recipe(200000)},100.,fit=fit,exposure=200.)
    assert (run/'model_g2.xml').read_text()=='original Gamma=2'
    assert (run/'model_free.xml').read_text()=='free index'
    assert result['model_g2_sha256_before_refit']==result['model_g2_sha256_after_refit']
    assert result['TS_g2']==15 and result['TS_free']==20 and result['gamma_err']==.2


@pytest.mark.parametrize('epoch,ra,dec,expected',[(0,20.,0.,20.),(1,0.,90.,90.),(2,180.,0.,180.)])
def test_R4_2_three_hand_checked_FT2_epochs(tmp_path,epoch,ra,dec,expected):
    from engine.r5_data import sun_separation
    b=bundle(tmp_path/'raw',start=T0,stop=T0+3000)
    with fits.open(b['sc_files'][0],mode='update') as h:
        cols=h['SC_DATA'].columns+fits.ColDefs([fits.Column(name='RA_SUN',format='D',array=[20.,0.,180.]),fits.Column(name='DEC_SUN',format='D',array=[0.,90.,0.])])
        h['SC_DATA']=fits.BinTableHDU.from_columns(cols,name='SC_DATA')
    w=dict(met_start=T0+epoch*1000,met_stop=T0+(epoch+1)*1000,recipe=recipe(1000))
    r=sun_separation(b['sc_files'][0],w,0,0,b['ph_files'])
    assert r['sun_min_deg']==pytest.approx(expected) and r['sun_mean_deg']==pytest.approx(expected)
    assert bool(r['sun_warning'])==(expected<25)
    w.update(met_start=T0+500,met_stop=T0+3000)
    r=sun_separation(b['sc_files'][0],w,0,0,b['ph_files'])
    assert r['sun_mean_deg']==pytest.approx((20*500+90*1000+180*1000)/2500)
    with fits.open(b['sc_files'][0],mode='update') as h:h['SC_DATA'].data['DATA_QUAL'][0]=0
    r=sun_separation(b['sc_files'][0],w,0,0,b['ph_files'])
    assert r['sun_min_deg']==pytest.approx(90) and r['sun_mean_deg']==pytest.approx(135)
