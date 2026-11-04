"""Independent haversine check at three native SN-archive FT2 epochs; no fits."""
from pathlib import Path
import json
import math
import sys
import numpy as np
from astropy.io import fits

ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'RubinLAT_data/test_tmp_phase3/round5_replay'
sys.path.insert(0,str(ROOT))
from engine.r5_data import sun_separation
from engine.r5_policy import recipe

def haversine(ra,dec,ra2,dec2):
    d1,d2=math.radians(dec),math.radians(dec2)
    h=math.sin((d2-d1)/2)**2+math.cos(d1)*math.cos(d2)*math.sin(math.radians(ra2-ra)/2)**2
    return math.degrees(2*math.atan2(math.sqrt(h),math.sqrt(max(0,1-h))))

def main():
    raw=BASE/'science/archive/SN_field';ra,dec=186.609,8.394
    with fits.open(raw/'ft2.fits',memmap=False) as h:rows=h['SC_DATA'].data.copy()
    with fits.open(raw/'ph_0000.fits',memmap=False) as h:gti=h['GTI'].data.copy()
    good=(rows['DATA_QUAL']>0)&(rows['LAT_CONFIG']==1)&(rows['LIVETIME']>0)
    inds=np.flatnonzero(good)
    angles=np.array([haversine(ra,dec,float(rows['RA_SUN'][i]),float(rows['DEC_SUN'][i])) for i in inds])
    checks=[]
    for desired in (10.,20.,160.):
        for j in np.argsort(abs(angles-desired)):
            i=int(inds[j]);r=rows[i];a,b=float(r['START']),float(r['STOP'])
            overlap=sum(max(0,min(b,float(y))-max(a,float(x))) for x,y in zip(gti['START'],gti['STOP']) if y>a and x<b)
            zen=haversine(ra,dec,float(r['RA_ZENITH']),float(r['DEC_ZENITH']))
            if overlap<=0 or zen>75:continue
            w=dict(met_start=a,met_stop=b,recipe=recipe(200000))
            measured=sun_separation(raw/'ft2.fits',w,ra,dec,[raw/'ph_0000.fits'])
            # Native FT2 Sun columns are float32; vector arccos retains that
            # precision. Compare within 0.18 arcsec, well below page precision.
            expected=float(angles[j]);assert math.isclose(measured['sun_min_deg'],expected,rel_tol=0,abs_tol=5e-5),(measured,expected)
            assert math.isclose(measured['sun_mean_deg'],expected,rel_tol=0,abs_tol=5e-5),(measured,expected)
            assert bool(measured['sun_warning'])==(expected<25)
            checks.append(dict(start_met=a,stop_met=b,RA_SUN=float(r['RA_SUN']),DEC_SUN=float(r['DEC_SUN']),
                target_ra=ra,target_dec=dec,zenith_deg=zen,gti_overlap_s=overlap,LIVETIME=float(r['LIVETIME']),
                manual_haversine_deg=expected,minimum_difference_deg=measured['sun_min_deg']-expected,implementation=measured));break
        else:raise AssertionError(f'No good FT2 epoch near {desired} degrees')
    result=dict(method='Scalar haversine/atan2 versus implementation dot-product/arccos; one native FT2 row per epoch, FT1 GTI overlap and MEDIUM ROI-zenith cut applied.',epochs=checks)
    (BASE/'sun_epoch_validation.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
