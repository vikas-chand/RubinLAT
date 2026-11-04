"""GET-only Orcus/SkyPortal connector. No broker or science policy lives here."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict
from pathlib import Path
from urllib.parse import quote
import hashlib
import json
import math
import os
import re
import time
import requests

from engine.connector import AlertTarget
from engine import pipeline_config as config
from engine.pipeline_common import InfraError, ConfigError, register_secret, write_json

BASE_URL = 'https://orcusgate.org'


def finite(value):
    try:
        number = float(value)
        return number if math.isfinite(number) else None
    except (ValueError, TypeError):
        return None


def classify_channel(classifications=(), tags=(), *, gcn=False, error_radius_deg=None):
    """Single Orcus routing rule; None means an ineligible GCN localization."""
    if gcn:
        radius = finite(error_radius_deg)
        return 'grb' if radius is not None and 0 <= radius <= 1 else None
    values = []
    for value in [*(classifications or ()), *(tags or ())]:
        if isinstance(value, dict):
            value = value.get('classification', value.get('name', value.get('text', '')))
        values.append(str(value))
    return 'grb' if re.search(r'grb|afterglow|orphan', ' '.join(values), re.I) else 'sn'


def photometry_summary(points):
    detections = [p for p in points if finite(p.get('mjd')) is not None
                  and finite(p.get('mag')) is not None]
    first = min((float(p['mjd']) for p in detections), default=None)
    nondets = [float(p['mjd']) for p in points if finite(p.get('mjd')) is not None
               and finite(p.get('mag')) is None and finite(p.get('limiting_mag')) is not None
               and first is not None and float(p['mjd']) < first]
    peak = min(detections, key=lambda p: float(p['mag'])) if detections else None
    return dict(first_det_mjd=first, t_last_nondet_mjd=max(nondets, default=None),
                peak={k: peak.get(k) for k in ('mjd', 'mag', 'filter', 'instrument_name')}
                if peak else None,
                instruments=sorted({str(p['instrument_name']) for p in points
                                    if p.get('instrument_name')}))


def load_token():
    """Read just ORCUS_TOKEN; never load or expose other .env values."""
    token = os.environ.get('ORCUS_TOKEN')
    if not token:
        path = Path(os.environ.get('RUBINLAT_ENV_FILE', config.DEFAULT_ENV_FILE))
        try:
            lines = path.read_text().splitlines()
        except OSError:
            raise ConfigError('Orcus credential file unavailable') from None
        for line in lines:
            match = re.match(r'^\s*(?:export\s+)?ORCUS_TOKEN\s*=\s*(.*?)\s*$', line)
            if match:
                token = match.group(1).strip('"\x27')
                break
    if not token:
        raise ConfigError('Orcus credential unavailable')
    register_secret(token)
    return token


class OrcusClient:
    def __init__(self, token=None, *, data=None, get=None, sleep=time.sleep,
                 workers=config.HTTP_WORKERS, cache_ttl=config.CACHE_TTL_SECONDS):
        self._token = token or load_token()
        register_secret(self._token)
        self.cache = Path(data or config.data_root()) / 'cache' / 'orcus'
        self.get = get or requests.get  # individual calls; no shared mutable Session
        self.sleep = sleep
        self.workers = max(1, min(int(workers), 4))
        self.cache_ttl = cache_ttl

    def _get(self, endpoint, params=None, *, cache=False):
        key = hashlib.sha256(json.dumps([endpoint, params], sort_keys=True).encode()).hexdigest()
        path = self.cache / (key + '.json')
        if cache and path.exists() and time.time() - path.stat().st_mtime < self.cache_ttl:
            try:
                return json.loads(path.read_text())
            except (ValueError, OSError):
                pass
        for attempt in range(config.HTTP_ATTEMPTS):
            remaining=45.
            if getattr(self,'_r5_deadline',None) is not None:
                remaining=min(45.,self._r5_deadline-self._r5_monotonic())
                if remaining<=0 or self._r5_stop(): raise InfraError('Orcus poll budget exhausted or stopping')
            retry = False
            delay = min(2 ** attempt, 30)
            try:
                response = self.get(BASE_URL + endpoint, params=params,
                                    headers={'Authorization': 'token ' + self._token},
                                    timeout=(min(10.,remaining/2),min(35.,remaining/2)), allow_redirects=False)
                status = response.status_code
                retry = status == 429 or status >= 500
                if retry:
                    delay = min(60, max(delay, finite(response.headers.get('Retry-After')) or 0))
                if status != 200:
                    error = f'Orcus HTTP {status}'  # never include response body or request
                else:
                    payload = response.json()
                    if isinstance(payload, dict) and payload.get('status') == 'error':
                        raise InfraError('Orcus API returned an error')
                    data = payload.get('data', payload) if isinstance(payload, dict) else payload
                    if cache and self.cache_ttl>0:
                        write_json(path, data)
                    return data
            except requests.RequestException:
                retry, error = True, 'Orcus network failure'
            if not retry or attempt + 1 == config.HTTP_ATTEMPTS:
                raise InfraError(error) from None
            if getattr(self,'_r5_deadline',None) is None: self.sleep(delay)
            else:
                wake=min(self._r5_monotonic()+delay,self._r5_deadline)
                while self._r5_monotonic()<wake and not self._r5_stop():
                    self.sleep(min(1.,wake-self._r5_monotonic()))

    def _pages(self, endpoint, key, params):
        rows, page = [], 1
        while True:
            data = self._get(endpoint, {**params, 'numPerPage': 100, 'pageNumber': page})
            batch = data if isinstance(data, list) else data[key]
            if not isinstance(batch, list):
                raise ValueError('Orcus page is not a list')
            rows.extend(batch)
            total = data.get('totalMatches') if isinstance(data, dict) else None
            if not batch or (total is not None and len(rows) >= int(total)):
                break
            if total is None and len(batch) < 100:
                break
            page += 1
        return rows

    def list_sources(self, group_ids=(13,), saved_after=None):
        params = {'group_ids': ','.join(map(str, group_ids))}
        if saved_after:
            params['savedAfter'] = saved_after
        return self._pages('/api/sources', 'sources', params)

    def get_source(self, orcus_id):
        return self._get('/api/sources/' + quote(str(orcus_id), safe=''), cache=True)

    def photometry(self, orcus_id):
        data = self._get('/api/sources/' + quote(str(orcus_id), safe='') + '/photometry', cache=True)
        return data['photometry'] if isinstance(data, dict) else data

    def list_gcn_events(self):
        return self._pages('/api/gcn_event', 'events', {})

    def source_target(self, orcus_id, *, source=None, photometry=None):
        source = self.get_source(orcus_id) if source is None else source
        summary = photometry_summary(self.photometry(orcus_id) if photometry is None else photometry)
        ra, dec = finite(source.get('ra')), finite(source.get('dec'))
        if ra is None or dec is None or not (0 <= ra < 360 and -90 <= dec <= 90):
            raise ValueError('Orcus source has no valid position')
        classifications = source.get('classifications') or []
        groups = [g['id'] if isinstance(g, dict) else g for g in source.get('groups', [])]
        return AlertTarget(
            str(orcus_id), ra, dec, summary['first_det_mjd'],
            classify_channel(classifications, source.get('tags')), 'orcus',
            '; '.join(str(c.get('classification', '')) for c in classifications),
            origin='orcus', orcus_id=str(orcus_id), redshift=finite(source.get('redshift')),
            classifications=classifications, group_ids=groups,
            t_last_nondet_mjd=summary['t_last_nondet_mjd'],
            meta={**summary, 'tns_name': source.get('tns_name'),
                  'redshift_origin': source.get('redshift_origin'), 'kind': 'source'})

    def resolve_sources(self, sources):
        """Bounded detail/photometry fan-out; errors remain attached to their source."""
        def resolve(source):
            oid = str(source['id'])
            try:
                return oid, self.source_target(oid), None
            except Exception as exc:
                return oid, None, exc
        with ThreadPoolExecutor(max_workers=self.workers) as pool:
            yield from pool.map(resolve, sources)


def _gcn_target(event):
    """Circle localization names encode RA_dec_radius in degrees; no skymap inference.

    Unknown localization formats are skipped, never guessed. The live list schema
    remains a phase-1 smoke-check obligation (tests use representative fixtures).
    """
    circles = []
    for loc in event.get('localizations') or []:
        name = loc.get('localization_name', loc.get('name', '')) if isinstance(loc, dict) else str(loc)
        match = re.fullmatch(r'([\d.+-]+)_([\d.+-]+)_([\d.+-]+)', name)
        if match:
            ra, dec, radius = map(finite, match.groups())
            if (ra is not None and dec is not None and 0 <= ra < 360 and -90 <= dec <= 90
                    and classify_channel(gcn=True, error_radius_deg=radius)):
                circles.append((radius, ra, dec, name))
    if not circles:
        return None
    radius, ra, dec, name = min(circles)
    from engine.trigger_clock import trigger_time, notices, stream_kind
    clock = trigger_time(event)
    if clock.get('t0_mjd') is None:
        return None
    dateobs = event['dateobs']
    mjd = clock['t0_mjd']
    oid = 'gcn:' + str(event.get('id', dateobs))
    return AlertTarget(oid, ra, dec, mjd, 'grb', 'orcus', 'GCN', origin='orcus', orcus_id=oid,
                       meta={'kind': 'gcn', 'dateobs': dateobs, 'aliases': event.get('aliases', []),
                             'tags': event.get('tags', []), 'localization': name,
                             'error_radius_deg': radius, **{k:v for k,v in clock.items() if k!='status'},
                             't0_status': clock['status'],
                             'streams': sorted({str(n.get('stream','')) for n in notices(event)}),
                             'trigger_streams': sorted({stream_kind(n) for n in notices(event) if stream_kind(n)})})


def gcn_target(event):
    """Malformed events cannot abort polling; the circle selection is unchanged."""
    try:
        return _gcn_target(event)
    except (ValueError, TypeError, KeyError, AttributeError, OverflowError):
        return None
