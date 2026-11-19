"""Protected trigger clocks. Pure extraction; no localization or routing policy."""
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from engine.fetch import mjd_to_met

ISO = re.compile(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?Z?')


def notices(event):
    values = event.get('gcn_notices', []) if isinstance(event,dict) else []
    return [n for n in values if isinstance(n,dict)] if isinstance(values,(list,tuple)) else []


def stream_kind(notice):
    typ = str(notice.get('notice_type', '')).upper()
    stream = str(notice.get('stream', '')).upper()
    if typ in ('FERMI_GBM_FLT_POS', 'FERMI_GBM_GND_POS', 'FERMI_GBM_FIN_POS'): return 'GBM'
    if typ.startswith('SWIFT_BAT_GRB_POS'): return 'Swift'
    if typ.lower() == 'einstein_probe.wxt.alert': return 'WXT'
    if 'SVOM' in typ + stream and any(s in typ for s in ('ECLAIR', 'GRM')): return 'SVOM'
    if 'AMON' in typ + stream or 'ICECUBE' in typ: return 'AMON'
    return None


def _iso_content(content):
    root = ET.fromstring(content)
    # Event time only, never Who/Date (notice creation time).
    for element in root.iter():
        if element.tag.split('}')[-1] == 'WhereWhen':
            for node in element.iter():
                if node.tag.split('}')[-1] == 'ISOTime': return node.text
    return None


def _parsed(value, source, precision=None):
    from astropy.time import Time
    value = str(value).rstrip('Z')
    t = Time(value, scale='utc')
    decimals = len(value.rsplit('.', 1)[1]) if '.' in value else 0
    mjd = float(t.mjd)
    return dict(t0_mjd=mjd, t0_met=mjd_to_met(mjd), t0_source=source,
                t0_precision_s=precision if precision is not None else .5*10**(-decimals))


def trigger_time(event):
    """Never raises for malformed event data; unresolved detail is explicitly pending."""
    if not isinstance(event, dict): return dict(status='invalid', t0_met=None)
    fallback = None
    try:
        fallback = _parsed(event.get('dateobs'), 'dateobs', .5)
    except (ValueError, TypeError, OverflowError):
        pass
    pending = False
    for n in notices(event):
        kind = stream_kind(n)
        if kind is None: continue
        content, ivorn = n.get('content'), str(n.get('ivorn', ''))
        value = None; field = None
        try:
            if content:
                if isinstance(content, dict) or str(content).lstrip().startswith('{'):
                    obj = content if isinstance(content, dict) else json.loads(content)
                    # SVOM JSON is accepted only when it explicitly names trigger_time;
                    # absent field is not inferred from notice creation time.
                    field = 'trigger_time' if kind in ('WXT', 'SVOM') else 'event_time'
                    value = obj.get(field)
                else:
                    value = _iso_content(content)
                    field = 'WhereWhen/ISOTime'
            if not value and kind in ('GBM', 'AMON'):
                match = ISO.search(ivorn)
                if match: value = match.group(); field = 'IVORN'
            if value:
                result = _parsed(value, ivorn or str(n.get('notice_type')))
                result.update(status='resolved', t0_imprecise=False, t0_field=field,
                              response_sha256=hashlib.sha256(json.dumps(event, sort_keys=True).encode()).hexdigest())
                if fallback and abs(result['t0_met']-fallback['t0_met']) > 1:
                    result['t0_conflict'] = dict(dateobs=event['dateobs'], difference_s=result['t0_met']-fallback['t0_met'])
                return result
            pending |= not bool(content)
        except (ValueError, TypeError, OverflowError, ET.ParseError):
            # A malformed notice is not permission to use XRT/UVOT observation time.
            continue
    if fallback:
        fallback.update(status='pending' if pending else 'fallback', t0_imprecise=True)
        return fallback
    return dict(status='invalid', t0_met=None, t0_source='unavailable', t0_precision_s=None)
