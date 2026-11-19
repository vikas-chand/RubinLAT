"""Spacecraft lunar angles; offline builtin ephemeris, diagnostic only, no cut."""
import numpy as np
from astropy import units as u
from astropy.coordinates import GCRS, SkyCoord, get_body
from astropy.time import Time
from engine.pipeline_common import ConfigError


def _header_geometry(header, position_key):
    """Normalize each keyword family within one HDU, before inheritance."""
    h = header or {}
    result = {}
    if any(k in h for k in ('MJDREF', 'MJDREFI', 'MJDREFF')):
        # A partial split representation has a zero missing component; never
        # assemble an epoch out of components from two different HDUs.
        split = float(h.get('MJDREFI', 0.)) + float(h.get('MJDREFF', 0.))
        ref = float(h['MJDREF']) if 'MJDREF' in h else split
        if 'MJDREF' in h and any(k in h for k in ('MJDREFI', 'MJDREFF')):
            # Allow only the rounding of one floating-point MJD, not a
            # relative tolerance that would hide sub-day epoch conflicts.
            tolerance = abs(np.spacing(max(abs(ref), abs(split))))
            if not np.isfinite(split) or abs(ref - split) > tolerance:
                raise ConfigError('Conflicting FT2 MJDREF and MJDREFI/MJDREFF')
        if not np.isfinite(ref):
            raise ConfigError('Invalid FT2 MJDREF')
        result['mjdref'] = ref
    frames = [str(h[k]).strip().upper() for k in ('RADESYS', 'RADECSYS') if k in h]
    if frames:
        if len(set(frames)) != 1:
            raise ConfigError('Conflicting FT2 RADESYS/RADECSYS')
        result['radecsys'] = frames[0]
    for key in ('EQUINOX', 'TIMEZERO'):
        if key in h:
            result[key.lower()] = float(h[key])
    for key in ('TIMESYS', 'TIMEREF', 'TIMEUNIT'):
        if key in h:
            value = str(h[key]).strip()
            result[key.lower()] = value.lower() if key == 'TIMESYS' else value.upper() if key == 'TIMEREF' else value
    if position_key and h.get(position_key):
        result['position_unit'] = str(h[position_key]).strip()
    return result


def geometry_metadata(table, primary=None):
    """Resolve extension families first, then primary, then native FT2 defaults.

    Joining, science digests and Moon geometry all use this resolver. Validate
    aliases within each scope even if that scope is subsequently overridden.
    SC_POSITION inherits its column's TUNITn using the same scope rule.
    """
    names = table.columns.names
    position_key = 'TUNIT'+str(names.index('SC_POSITION')+1) if 'SC_POSITION' in names else None
    result = dict(mjdref=51910.+64.184/86400, timesys='tt', timeref='LOCAL',
                  timezero=0., timeunit='s', position_unit='m' if position_key else None,
                  equinox=2000., radecsys='FK5')
    result.update(_header_geometry(primary, position_key))
    result.update(_header_geometry(table.header, position_key))
    ref = result.pop('mjdref')
    result.update(mjdrefi=float(np.floor(ref)), mjdreff=float(ref-np.floor(ref)))
    return result


def spacecraft_moon_angles(start,position,ra,dec,geometry):
    """FT2 START, geocentric J2000 spacecraft metres; vector subtraction in GCRS.

    The target at infinity is transformed into the Moon's geocentric frame.
    Never transform the finite-distance Moon to the target's ICRS frame.
    Explicit 'builtin' uses ERFA moon98, with no JPL/network ephemeris access.
    """
    if geometry['equinox']!=2000. or geometry['radecsys'].upper() not in ('FK5','ICRS'):
        raise ConfigError('Moon diagnostics require J2000 FT2 spacecraft positions')
    xyz=np.asarray(position,dtype=float)
    if xyz.shape!=(len(start),3) or not np.isfinite(xyz).all():
        raise ConfigError('Nonfinite or malformed FT2 SC_POSITION')
    try:
        seconds=(np.asarray(start,dtype=float)+geometry['timezero'])*u.Unit(geometry['timeunit']).to(u.s)
        xyz=xyz*u.Unit(geometry['position_unit']).to(u.km)
        t=Time(geometry['mjdrefi'],geometry['mjdreff']+seconds/86400,format='mjd',scale=geometry['timesys'])
    except (ValueError,TypeError) as exc:
        raise ConfigError('Invalid FT2 Moon time/position units') from exc
    moon=get_body('moon',t,ephemeris='builtin').cartesian.xyz.to_value(u.km).T
    source=SkyCoord(ra*u.deg,dec*u.deg,frame='icrs').transform_to(GCRS(obstime=t)).cartesian.xyz.value.T
    relative=moon-xyz
    relative/=np.linalg.norm(relative,axis=1)[:,None]
    # atan2 remains accurate for both conjunction and opposition.
    return np.degrees(np.arctan2(np.linalg.norm(np.cross(relative,source),axis=1),np.sum(relative*source,axis=1)))


def moon_separation(ft2,window,ra,dec,ph_files=(),flag_deg=15.):
    from engine.r5_data import diagnostic_rows
    rows,weight,geometry=diagnostic_rows(ft2,window,ra,dec,ph_files)
    result=dict(moon_min_deg=None,moon_mean_deg=None,moon_flag_deg=flag_deg,
                moon_warning=None,moon_ephemeris='builtin (ERFA moon98)',moon_status='no_good_time')
    if 'SC_POSITION' not in rows.names:
        result['moon_status']='FT2 SC_POSITION unavailable'
        return result
    use=weight>0
    if not use.any(): return result
    angles=spacecraft_moon_angles(rows['START'][use],rows['SC_POSITION'][use],ra,dec,geometry)
    minimum=float(angles.min())
    result.update(moon_min_deg=minimum,moon_mean_deg=float(np.average(angles,weights=weight[use])),moon_status='ok')
    if minimum<flag_deg:
        result['moon_warning']=f'Moon within {minimum:.1f}° of the target during this window; the background model omits lunar emission.'
    return result
