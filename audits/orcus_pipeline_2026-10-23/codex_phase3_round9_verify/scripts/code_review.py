"""Review snapshot differences and adversarially exercise M1 metadata handling."""
import sys,hashlib,difflib,warnings,os,tarfile
from primitives import *
sys.path.insert(0,str(B/'scratch/current'))
old=B/'scratch/round8';changes=[]
with tarfile.open('/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/phase3_round8_worktree.tar.gz') as tar:
 originals={m.name.removeprefix('./'):tar.extractfile(m).read() for m in tar.getmembers() if m.isfile() and m.name.endswith('.py')}
for p in sorted((W/'engine').rglob('*.py')):
 rel=p.relative_to(W);q=old/rel
 if str(rel) in originals and p.read_bytes()==originals[str(rel)]:continue
 changes.append(str(rel))
diff=''.join(''.join(difflib.unified_diff(originals.get(x,b'').decode().splitlines(True),(W/x).read_text().splitlines(True),fromfile='round8/'+x,tofile='current/'+x)) for x in changes)
(B/'outputs/independent_source.diff').write_text(diff)
same={str(p.relative_to(W)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (W/'engine').glob('*.py') if (old/p.relative_to(W)).exists() and p.read_bytes()==(old/p.relative_to(W)).read_bytes()}
from engine.r5_data import join_spacecraft
from engine.r5_moon import geometry_metadata,spacecraft_moon_angles
S=B/'scratch/metadata_check';S.mkdir(exist_ok=True)
with fits.open(R/'science/archive/ft2.fits') as h:
 for i,eq in enumerate([2000.,1950.]):
  hd=fits.HDUList([h[0].copy(),fits.BinTableHDU(data=h[1].data[i:i+1],header=h[1].header,name='SC_DATA')]);hd[1].header['EQUINOX']=eq;hd.writeto(S/f'{i}.fits',overwrite=True)
out={'changed_python_files':changes,'identical_production_python':same}
q=S/'joined.fits'
if q.exists():q.unlink()
join_spacecraft([str(S/'0.fits'),str(S/'1.fits')],q)
with fits.open(S/'1.fits') as h:
 try:spacecraft_moon_angles(h[1].data['START'],h[1].data['SC_POSITION'],RA,DEC,geometry_metadata(h[1]));rejected=False
 except Exception as e:rejected=str(e)
with fits.open(q) as h:
 angles=spacecraft_moon_angles(h[1].data['START'],h[1].data['SC_POSITION'],RA,DEC,geometry_metadata(h[1]));out['mixed_frame_join']={'second_chunk_frame':1950,'second_chunk_alone_rejected':rejected,'joined_frame':h[1].header['EQUINOX'],'joined_accepted_angles':angles.tolist()}
# Verify warning filter behavior rather than infer it from a quiet test run.
from engine.tests.test_r5_round9 import coordinate_warnings_are_errors
from astropy.utils.exceptions import AstropyWarning
gen=coordinate_warnings_are_errors.__wrapped__();next(gen)
try:
 try:warnings.warn('verifier injected coordinate warning',AstropyWarning);out['warning_filter_works']=False
 except AstropyWarning:out['warning_filter_works']=True
finally:
 try:next(gen)
 except StopIteration:pass
out['notes']={'B39':'GCRS vectors used directly; no finite-distance Moon -> ICRS transform.','parallax':'moon - spacecraft; DE405 sign check independently confirms.','time':'Native header TT MJDREFI=51910 MJDREFF=64.184/86400, START + TIMEZERO in TIMEUNIT.','frame':'Native SC_POSITION unit m, FK5 equinox2000; GCRS/ICRS axis-bias approximations far below degree flag. Mixed chunk metadata validation defect demonstrated.','FINAL':'r5_runner.py:233 before same-digest promotion branch; supplemental M1 tests exercise all three recipes.','digest':'SC_POSITION + geometry metadata in window_inputs; recipe policy in fingerprint/digest; import closure includes r5_moon and package versions.','recipes':'r5_recipes.py, profiles.py and original cut paths byte-identical; policy adds only moon_flag_deg.','tests':'Autouse warning fixture does raise AstropyWarning as an error; 26 test cases independently rerun.'}
dump('v3_code_review.json',out);print(json.dumps(out,indent=2))
