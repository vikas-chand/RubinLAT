"""Independent recount of the round-6 MEDIUM Sun-cut controls.
Primitives differ from codex's check (numpy haversine/atan2) and from production (dot product/arccos):
separations come from astropy SkyCoord.separation (Vincenty) on ICRS angles; photon identity from (RUN_ID, EVENT_ID).
Usage: python -I check_r6_sun.py <replay science dir> <out.json>"""
import json, sys
from pathlib import Path
import numpy as np
from astropy.io import fits
from astropy.coordinates import SkyCoord
import astropy.units as u

S = Path(sys.argv[1]); OUT = Path(sys.argv[2])
RA, DEC = 189.885406494141, 4.72840023040771
A, B = 807835611.0, 809835611.0
CUT = 25.0
tgt = SkyCoord(RA * u.deg, DEC * u.deg, frame='icrs')
res = {}


def sc(path):
    with fits.open(path, memmap=False) as h:
        return h['SC_DATA'].data.copy()


def sep(ra, dec):
    return SkyCoord(np.asarray(ra, float) * u.deg, np.asarray(dec, float) * u.deg, frame='icrs').separation(tgt).deg


def gtis(path):
    with fits.open(path, memmap=False) as h:
        g = h['GTI'].data
        return np.array(g['START'], float), np.array(g['STOP'], float)


def overlap(rows, starts, stops):
    length = np.zeros(len(rows))
    for x, y in zip(starts, stops):
        l, r = max(A, x), min(B, y)
        if r > l:
            length += np.maximum(0, np.minimum(r, rows['STOP']) - np.maximum(l, rows['START']))
    return length


native_raw = sc(S / 'r5_runs/medium_native/cum/ft2.fits')
for ctl in ('medium_partial', 'medium_all'):
    edited = sc(S / f'r5_runs/{ctl}/cum/ft2.fits')
    assert len(edited) == len(native_raw)
    changed_cols = [c for c in native_raw.names
                    if not np.array_equal(np.asarray(native_raw[c]), np.asarray(edited[c]), equal_nan=True)]
    changed_rows = np.zeros(len(edited), bool)
    for c in changed_cols:
        changed_rows |= ~np.isclose(np.asarray(native_raw[c], float), np.asarray(edited[c], float), rtol=0, atol=0)
    # photon GTIs (pre-cut) from the raw photon file, as visibility() uses them
    gs, ge = gtis(S / f'r5_data/{ctl}/raw/ph_0000.fits')
    rows = edited
    in_window = (rows['STOP'] > A) & (rows['START'] < B)
    theta = sep(rows['RA_SCZ'], rows['DEC_SCZ'])
    good = (rows['DATA_QUAL'] > 0) & (rows['LAT_CONFIG'] == 1) & (theta < 65)
    length = overlap(rows, gs, ge)
    w = rows['LIVETIME'] * length / (rows['STOP'] - rows['START']) * good * in_window
    s_sun = sep(rows['RA_SUN'], rows['DEC_SUN'])
    removed = float(np.sum(w[s_sun <= CUT]))
    before = float(np.sum(w))
    survived = float(np.sum(w[s_sun > CUT]))
    edited_inview = changed_rows & good & (length > 0)
    # gtmktime output GTIs must lie inside rows with DATA_QUAL>0, LAT_CONFIG==1, sun sep > CUT
    ms, me = gtis(S / f'r5_runs/{ctl}/cum/gtmktime.fits')
    ok_rows = (rows['DATA_QUAL'] > 0) & (rows['LAT_CONFIG'] == 1) & (s_sun > CUT)
    order = np.argsort(rows['START'])
    rs, re_, ok = rows['START'][order], rows['STOP'][order], ok_rows[order]
    bad_gti = 0
    for x, y in zip(ms, me):
        i0 = np.searchsorted(re_, x, side='right'); i1 = np.searchsorted(rs, y, side='left')
        if i1 > i0 and not ok[i0:i1].all():
            # allow edge rows touching only at a boundary
            inner = [(rs[k], re_[k], ok[k]) for k in range(i0, i1) if min(y, re_[k]) - max(x, rs[k]) > 1e-6]
            if any(not o for _, _, o in inner):
                bad_gti += 1
    # rows that pass but whose time is not in any output GTI (within pre-cut photon GTIs and window)
    res[ctl] = dict(changed_columns=changed_cols, changed_rows=int(changed_rows.sum()),
                    edited_inview_rows=int(edited_inview.sum()),
                    edited_met_range=[float(rows['START'][changed_rows].min()), float(rows['STOP'][changed_rows].max())] if changed_rows.any() else None,
                    edited_sun_sep_range=[float(s_sun[changed_rows].min()), float(s_sun[changed_rows].max())] if changed_rows.any() else None,
                    pre_cut_inview_livetime_s=before, removed_livetime_s=removed, surviving_livetime_s=survived,
                    removed_fraction=removed / before if before else None,
                    pre_cut_sun_min_deg=float(s_sun[w > 0].min()),
                    gtmktime_gti_count=int(len(ms)), gtmktime_gti_total_s=float(np.sum(me - ms)),
                    gtmktime_gtis_violating_cut=bad_gti)

# photons: native vs partial gtmktime events, by identity
def events(path):
    with fits.open(path, memmap=False) as h:
        d = h['EVENTS'].data
        return {(int(r), int(e)): float(t) for r, e, t in zip(d['RUN_ID'], d['EVENT_ID'], d['TIME'])}

nat = events(S / 'r5_runs/medium_native/cum/gtmktime.fits')
par = events(S / 'r5_runs/medium_partial/cum/gtmktime.fits')
allc = events(S / 'r5_runs/medium_all/cum/gtmktime.fits')
removed_ids = set(nat) - set(par); added_ids = set(par) - set(nat)
edited = sc(S / 'r5_runs/medium_partial/cum/ft2.fits')
s_sun = sep(edited['RA_SUN'], edited['DEC_SUN'])
cut_rows = s_sun <= CUT
cs, ce = edited['START'][cut_rows], edited['STOP'][cut_rows]
o = np.argsort(cs); cs, ce = cs[o], ce[o]
def in_cut(t):
    i = np.searchsorted(cs, t, side='right') - 1
    return i >= 0 and t < ce[i]
removed_in_cut = sum(in_cut(nat[k]) for k in removed_ids)
kept_in_cut = sum(in_cut(t) for t in par.values())
native_in_cut = sum(in_cut(t) for t in nat.values())
res['photons'] = dict(native=len(nat), partial=len(par), all=len(allc), removed=len(removed_ids), added=len(added_ids),
                      removed_inside_cut_rows=int(removed_in_cut), kept_inside_cut_rows=int(kept_in_cut),
                      native_events_inside_cut_rows=int(native_in_cut))
# records
recs = {}
for p in S.glob('r5_products/*/*_cum/SUMMARY/r1/record.json'):
    r = json.loads(p.read_text()); n = r['numbers']
    recs[p.parts[-5]] = {k: n.get(k) for k in ('outcome', 'livetime', 'TS_g2', 'TS_free', 'gamma', 'gamma_err', 'photon_flux', 'ul95_profile',
                                               'sun_min_deg', 'sun_mean_deg', 'sun_warning', 'sun_cut_deg', 'sun_cut_livetime_s', 'sun_cut_fraction', 'pre_sun_livetime_s')}
    recs[p.parts[-5]]['recipe'] = r['plan']['windows']['cum']['recipe']['name'] if 'windows' in r['plan'] else None
res['records'] = recs
OUT.write_text(json.dumps(res, indent=2, default=str))
print(json.dumps(res, indent=2, default=str))
