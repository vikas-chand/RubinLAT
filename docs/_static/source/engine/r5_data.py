"""Protected FSSC acquisitions, immutable deliveries, science digests and visibility."""
from pathlib import Path
from urllib.parse import urlparse
import http.client
import io
import json
import socket
import ssl
import time
import urllib.error
import uuid
import warnings
import numpy as np
import requests
from astropy.io import fits
from engine.fetch import PH_RE, SC_RE
from engine.pipeline_common import InfraError, write_json
from engine.product_store import digest, file_record, clean
from engine.r5_policy import met_from_wall
from engine.r5_safety import require_space, resolve_receipt, relative_receipt, log, retain_acquisitions, confined, validate_areas

TRANSPORT = (requests.RequestException, urllib.error.URLError, ssl.SSLError,
             socket.gaierror, socket.timeout, ConnectionError, TimeoutError, http.client.HTTPException)
SC_COLUMNS = ('START','STOP','LIVETIME','RA_SCZ','DEC_SCZ','RA_SCX','DEC_SCX',
              'RA_ZENITH','DEC_ZENITH','DATA_QUAL','LAT_CONFIG','RA_SUN','DEC_SUN','SC_POSITION')
PENDING_MAX_AGE = 21600
POLL_MAX_SECONDS = 120


class DataConflict(InfraError):
    """Conflicting acquisition/seam; retryable data delivery, never an agent fix."""


def check_url(url):
    p = urlparse(str(url))
    if p.scheme != 'https' or p.hostname != 'fermi.gsfc.nasa.gov':
        raise InfraError('FSSC response redirected off fermi.gsfc.nasa.gov')
    return str(url)


def check_response(response):
    check_url(response.url)
    if not 200 <= response.status_code < 300:
        raise InfraError(f'FSSC HTTP {response.status_code}')
    for prior in getattr(response, 'history', []):
        check_url(prior.url)
        location = prior.headers.get('Location')
        if location and location.startswith('http'): check_url(location)
    return response


class RateLimited(Exception):
    def __init__(self, retry_at): self.retry_at = retry_at


class QueryPending(Exception):
    def __init__(self, pending): self.pending = pending


class PendingFailed(InfraError):
    abandoned=True


def validate_download(content,role):
    try:
        if len(content)%2880: raise ValueError('truncated FITS block')
        with warnings.catch_warnings():
            warnings.simplefilter('error')
            with fits.open(io.BytesIO(content),checksum=True,memmap=False) as h:
                h.verify('exception')
                required=('EVENTS','GTI') if role=='ph' else ('SC_DATA',)
                for ext in required:
                    rows=h[ext].data
                    for name in rows.names: np.array(rows.field(name))
                    for name in (('TIME',) if ext=='EVENTS' else ('START','STOP')): rows[name]
                for hd in h:
                    info=hd.fileinfo()
                    if info['datLoc']+info['datSpan']>len(content): raise ValueError('truncated HDU')
    except Exception as exc:
        raise InfraError('FSSC returned non-FITS or incomplete FITS content: '+type(exc).__name__) from None


class FSSC:
    def __init__(self, session=None, sleep=time.sleep, clock=time.time):
        self.session = session or requests.Session()
        self.sleep, self.clock = sleep, clock
        self.deadline = None; self.monotonic = time.monotonic
        self.stop = lambda: False; self.heartbeat = lambda: None
        self.pending = None

    @staticmethod
    def query_endpoint():
        """The configured submission endpoint, also used by the GET-only probe."""
        from astroquery.fermi import FermiLATClass
        return check_url(FermiLATClass.request_url)

    def remaining(self):
        return 2700 if self.deadline is None else max(0., self.deadline-self.monotonic())

    def submit(self, query):
        from astroquery import cache_conf
        from astroquery.fermi import FermiLATClass
        from astropy.coordinates import SkyCoord
        import astropy.units as u
        session = self.session; owner = self
        from engine.fssc_rate import reserve
        permitted = reserve(clock=self.clock,sleep=self.sleep,blocking=False)
        if permitted > self.clock(): raise RateLimited(permitted)
        class CheckedFermi(FermiLATClass):
            request_url = owner.query_endpoint()
            def _request(self, method, url, **kwargs):
                # Bypass BaseQuery's disk cache altogether; still set the public
                # cache switch so identical submits cannot reuse prior result URLs.
                kwargs.pop('cache', None)
                kwargs['timeout'] = min(45., max(.01, owner.remaining()))
                return check_response(session.request(method, check_url(url), allow_redirects=False, **kwargs))
        try:
            with cache_conf.set_temp('cache_active', False):
                url = CheckedFermi().query_object_async(SkyCoord(query['ra']*u.deg,query['dec']*u.deg,frame='fk5'),
                        searchradius=str(query['radius_deg']), obsdates=f"{query['met_start']}, {query['met_stop']}",
                        timesys='MET', energyrange_MeV=f"{query['emin']}, {query['emax']}",
                        LATdatatype='Photon', spacecraftdata=True)
            return check_url(url)
        except TRANSPORT as exc:
            raise InfraError('FSSC transport '+type(exc).__name__) from None
        except ValueError as exc:
            if 'did not contain a result url' in str(exc):
                raise InfraError('FSSC did not contain a result url') from None
            raise

    def get(self, url):
        clipped=False
        try:
            remaining=max(.01,self.remaining())
            clipped=remaining<70
            response=self.session.request('GET',check_url(url),
                timeout=(min(10.,remaining/2),min(35.,remaining/2)),allow_redirects=False,stream=True)
            if self.pending and 400<=response.status_code<500: raise PendingFailed(f'FSSC query HTTP {response.status_code}')
            response=check_response(response)
            if not hasattr(response,'iter_content'): return response
            chunks=[]
            try:
                for chunk in response.iter_content(1024*1024):
                    self.heartbeat()
                    if self.stop() or self.remaining()<=0: raise QueryPending(self.pending)
                    chunks.append(chunk)
                response._content=b''.join(chunks);response._content_consumed=True
            finally: response.close()
            return response
        except PendingFailed: raise
        except (InfraError, *TRANSPORT) as exc:
            if clipped and isinstance(exc,(requests.Timeout,TimeoutError)) and self.pending: raise QueryPending(self.pending) from None
            if self.pending and (self.stop() or self.remaining()<=0): raise QueryPending(self.pending) from None
            error=InfraError('FSSC transport '+type(exc).__name__) if not isinstance(exc,InfraError) else exc
            error.pending=self.pending
            raise error from None

    def acquire(self, query, dest, max_wait=2700, pending=None):
        dest = Path(dest)
        if pending:
            url, submitted = pending['query_url'], pending['submit_met']
        else:
            submitted = met_from_wall(self.clock())
            url = self.submit(query)
        dest.mkdir(parents=True,exist_ok=True)
        pending = dict(pending or {},query=query,query_url=url,submit_met=submitted,dest=str(dest),
                       first_submit_wall=(pending or {}).get('first_submit_wall',self.clock()-(met_from_wall(self.clock())-submitted)))
        self.pending=pending
        write_json(dest/'pending.json',pending)
        if self.clock()-pending['first_submit_wall']>=PENDING_MAX_AGE or pending.get('abandoned'):
            pending['abandoned']=True;write_json(dest/'pending.json',pending)
            raise PendingFailed('FSSC pending query expired')
        started = self.monotonic()
        def checkpoint():
            self.heartbeat()
            if self.stop() or self.remaining()<=0 or self.monotonic()-started>=max_wait:
                raise QueryPending(pending)
        while True:
            checkpoint()
            try:
                html = self.get(url).text
                import re
                if re.search(r'(?:query|request)\s+(?:has\s+)?(?:failed|expired|not found|does not exist)|unknown\s+query|query\s+error',html,re.I):
                    raise PendingFailed('FSSC query failed or unknown')
            except PendingFailed:
                pending['abandoned']=True;write_json(dest/'pending.json',pending);raise
            photons, spacecraft = sorted(set(PH_RE.findall(html))), sorted(set(SC_RE.findall(html)))
            if photons and spacecraft: break
            wake = self.monotonic()+min(45.,self.remaining())
            while self.monotonic()<wake:
                checkpoint(); self.sleep(min(1.,wake-self.monotonic()))
        ph, sc = [], []
        for role, urls, paths in (('ph',photons,ph),('sc',spacecraft,sc)):
            for i, link in enumerate(urls):
                checkpoint()
                path = dest/f'{role}_{i:04d}.fits'
                try:
                    content=path.read_bytes() if path.exists() else self.get(link).content
                    validate_download(content,role)
                    if not path.exists(): path.write_bytes(content)
                except InfraError as exc:
                    if path.exists(): path.unlink()
                    if not getattr(exc,'abandoned',False): exc.pending=pending
                    raise
                paths.append(str(path))
        receipt = dict(query=query,query_url=url,submit_met=submitted,ph_files=ph,sc_files=sc,
                       files=[file_record(p) for p in ph+sc],**horizons(ph,sc))
        write_json(dest/'receipt.json',receipt)
        return receipt


def union_gti(intervals):
    out = []
    for a,b in sorted((float(a),float(b)) for a,b in intervals if b>a):
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1],b)
        else: out.append([a,b])
    return out


def horizons(ph_files, sc_files):
    phstop, scstop = [], []
    for p in ph_files:
        with fits.open(p,memmap=False) as h: phstop.extend(h['GTI'].data['STOP'])
    for p in sc_files:
        with fits.open(p,memmap=False) as h: scstop.extend(h['SC_DATA'].data['STOP'])
    return dict(ft1_horizon=float(max(phstop,default=-1)),ft2_horizon=float(max(scstop,default=-1)))


def join_spacecraft(paths, dest):
    """Join one delivery's FT2 chunks, preserving ColDefs and decoded fields."""
    with fits.open(paths[0], memmap=False) as h:
        output = fits.HDUList([x.copy() for x in h])
    from engine.r5_moon import geometry_metadata
    geometry=geometry_metadata(output['SC_DATA'],output[0].header)
    columns = output['SC_DATA'].columns
    def effective_columns(table_columns, metadata):
        # TUNITn may live in the primary HDU. Compare the resolved position
        # unit while retaining every other column-definition check verbatim.
        resolved = {key: list(values) for key, values in table_columns.info(output=False).items()}
        if 'SC_POSITION' in table_columns.names:
            resolved['unit'][table_columns.names.index('SC_POSITION')] = metadata['position_unit']
        return resolved
    schema = effective_columns(columns, geometry)
    fields = {c.name: [] for c in columns}
    for path in paths:
        with fits.open(path, memmap=False) as h:
            current=geometry_metadata(h['SC_DATA'],h[0].header)
            differences=[k for k in geometry if current[k]!=geometry[k]]
            if differences:
                raise DataConflict('FT2 chunk effective geometry/time metadata differ: '+', '.join(differences)+' in '+str(path))
            if effective_columns(h['SC_DATA'].columns, current) != schema:
                raise DataConflict('FT2 chunk column definitions differ')
            for c in columns:
                fields[c.name].append(np.array(h['SC_DATA'].data.field(c.name)))
    fields = {k: np.concatenate(v) for k,v in fields.items()}
    order = np.argsort(fields['START'], kind='stable')
    keep = np.ones(len(order), dtype=bool)
    for i in np.flatnonzero(np.diff(fields['START'][order]) == 0) + 1:
        if any(not np.array_equal(v[order[i]],v[order[i-1]]) for v in fields.values()):
            raise DataConflict('FT2 duplicate identity has conflicting values')
        keep[i] = False
    order = order[keep]
    if np.any(fields['START'][order][1:] < fields['STOP'][order][:-1]-1e-6):
        raise DataConflict('FT2 rows overlap')
    table = fits.BinTableHDU.from_columns(columns, nrows=len(order),
                header=output['SC_DATA'].header, name='SC_DATA')
    for c in columns: table.data[c.name] = fields[c.name][order]
    output['SC_DATA'] = table
    dest=Path(dest)
    if dest.exists(): raise FileExistsError(dest)
    temporary=dest.with_name(dest.name+'.'+uuid.uuid4().hex+'.tmp')
    output.writeto(temporary,checksum=True);output.close();temporary.replace(dest)
    return str(Path(dest).resolve())


def acquisition_bundle(receipt, dest):
    """Original delivery bytes remain immutable. Only FT2 chunks need a join."""
    dest = Path(dest); dest.mkdir(parents=True, exist_ok=True)
    listing = dest/'ph_list.txt'
    listing.write_text(''.join(str(Path(p).resolve())+'\n' for p in receipt['ph_files']))
    if len(receipt['sc_files'])==1: ft2=receipt['sc_files'][0]
    else:
        joined=dest/'joined_ft2.fits'
        ft2=str(joined.resolve()) if joined.exists() else join_spacecraft(receipt['sc_files'],joined)
    files = [file_record(p) for p in receipt['ph_files']+receipt['sc_files']]
    files.append(file_record(listing))
    if len(receipt['sc_files'])>1: files.append(file_record(ft2))
    return dict(receipt, ph_list=str(listing.resolve()), ft2=ft2, files=files,
                **horizons(receipt['ph_files'],receipt['sc_files']))


def window_inputs(bundle, window):
    """Read decoded columns, never concatenate the FITS raw storage dtype."""
    a,b = window['met_start'],window['met_stop']; events = []; sc = []; gt = []
    versions = {'FT1':set(), 'FT2':set()}; moon_geometry = set()
    for role,paths,ext in (('FT1',bundle['ph_files'],'EVENTS'),('FT2',bundle['sc_files'],'SC_DATA')):
        for path in paths:
            with fits.open(path,memmap=False) as h:
                rows = h[ext].data
                mask = ((rows['TIME']>=a)&(rows['TIME']<b) if role=='FT1' else
                        (rows['STOP']>a)&(rows['START']<b))
                clipped = []
                if role=='FT1':
                    clipped = [(max(a,float(x)),min(b,float(y))) for x,y in
                               zip(h['GTI'].data['START'],h['GTI'].data['STOP']) if y>a and x<b]
                    gt.extend(clipped)
                if np.any(mask) or clipped:
                    versions[role].add(str(h[ext].header.get('PROC_VER',h[0].header.get('PROC_VER','UNKNOWN'))))
                    if role=='FT2' and 'SC_POSITION' in rows.names:
                        from engine.r5_moon import geometry_metadata
                        moon_geometry.add(json.dumps(geometry_metadata(h[ext],h[0].header),sort_keys=True))
                cols = rows.names if role=='FT1' else [n for n in SC_COLUMNS if n in rows.names]
                (events if role=='FT1' else sc).append({n:np.array(rows.field(n)[mask]) for n in cols})
    def canonical(parts, keys):
        fields = {n:np.concatenate([p[n] for p in parts]) for n in parts[0]}
        order = np.lexsort(tuple(fields[k] for k in reversed(keys)))
        if keys==('START',):
            keep=np.ones(len(order),dtype=bool)
            for i in np.flatnonzero(np.diff(fields['START'][order])==0)+1:
                if any(not np.array_equal(v[order[i]],v[order[i-1]]) for v in fields.values()):
                    raise DataConflict('FT2 duplicate identity has conflicting values')
                keep[i]=False
            order=order[keep]
        return {n:clean(v[order].tolist()) for n,v in fields.items()}
    return dict(events=canonical(events,('RUN_ID','EVENT_ID')),gti=union_gti(gt),
                ft2=canonical(sc,('START',)),proc_ver={k:sorted(v) for k,v in versions.items()},
                moon_geometry=[json.loads(v) for v in sorted(moon_geometry)])


def window_digest(bundle, window, anchor, dep_set_sha):
    parts = window_inputs(bundle,window)
    parts.update(anchor={k:anchor[k] for k in ('t0_met','ra','dec','delta_s')},dep_set_sha=dep_set_sha,
                 recipe=window['recipe'])
    return digest(parts)


def visibility(ft2, window, ra, dec, ph_files=()):
    a,b = window['met_start'],window['met_stop']
    with fits.open(ft2,memmap=False) as h: rows = h['SC_DATA'].data.copy()
    horizon = float(rows['STOP'].max()) if len(rows) else -1
    if horizon < b: return dict(status='waiting_data',livetime=None)
    rows = rows[np.argsort(rows['START'])]; rows = rows[(rows['STOP']>a)&(rows['START']<b)]
    coverage = union_gti(zip(rows['START'],rows['STOP']))
    gti=[]
    for p in ph_files:
        with fits.open(p,memmap=False) as h:
            for x,y in zip(h['GTI'].data['START'],h['GTI'].data['STOP']):
                left,right = max(a,float(x)),min(b,float(y))
                if right<=left: continue
                gti.append((left,right))
                covered = sum(max(0,min(right,v)-max(left,u)) for u,v in coverage)
                if covered < right-left-1e-5: return dict(status='ft2_gap',livetime=None)
    def angle(r,d):
        r,d=np.asarray(r,dtype=float),np.asarray(d,dtype=float)
        return np.degrees(np.arccos(np.clip(np.sin(np.radians(dec))*np.sin(np.radians(d))+
                   np.cos(np.radians(dec))*np.cos(np.radians(d))*np.cos(np.radians(r-ra)),-1,1)))
    good = (rows['DATA_QUAL']>0)&(rows['LAT_CONFIG']==1)&(angle(rows['RA_SCZ'],rows['DEC_SCZ'])<65)
    settings=window['recipe']['settings']
    if str(settings['roicut']).lower()=='yes':
        good &= angle(rows['RA_ZENITH'],rows['DEC_ZENITH']) <= settings['zmax_deg']-settings['select_radius_deg']
    intervals=union_gti(gti) if ph_files else [(a,b)]
    length = np.zeros(len(rows))
    for left,right in intervals:
        length += np.maximum(0,np.minimum(right,rows['STOP'])-np.maximum(left,rows['START']))
    weight=rows['LIVETIME']*length/(rows['STOP']-rows['START'])*good
    before=float(np.sum(weight));removed=0.;live=before
    cut=settings.get('sun_cut_deg',25.) if window['recipe']['name'] in ('MEDIUM','LONG') else None
    if cut is not None:
        from engine.pipeline_common import ConfigError
        if not {'RA_SUN','DEC_SUN'}.issubset(rows.names): raise ConfigError('Sun cut requires FT2 RA_SUN/DEC_SUN')
        angles=angle(rows['RA_SUN'],rows['DEC_SUN'])
        if np.any((weight>0)&~np.isfinite(angles)): raise ConfigError('Nonfinite FT2 Sun coordinates')
        removed=float(np.sum(np.where(angles<=cut,weight,0.)))
        # Sum surviving rows directly: subtracting large sums can leave a tiny
        # positive residual even when every in-view row was removed.
        live=float(np.sum(np.where(angles>cut,weight,0.)))
    return dict(status='ok' if live>0 else 'excluded_sun' if before>0 else 'no_exposure',livetime=live,
                pre_sun_livetime_s=before,sun_cut_deg=cut,sun_cut_livetime_s=removed,
                sun_cut_fraction=removed/before if before>0 else 0.,
                data_qual_2_fraction=float(np.sum(length*(rows['DATA_QUAL']==2))/max(b-a,1e-30)))


def diagnostic_rows(ft2,window,ra,dec,ph_files=()):
    """Shared Sun/Moon good time, before the Sun cut (no in-view restriction)."""
    a,b=window['met_start'],window['met_stop']
    with fits.open(ft2,memmap=False) as h:
        table=h['SC_DATA']
        rows=table.data[(table.data['STOP']>a)&(table.data['START']<b)].copy()
        from engine.r5_moon import geometry_metadata
        geometry=geometry_metadata(table,h[0].header)
    intervals=[]
    for p in ph_files:
        with fits.open(p,memmap=False) as h:
            intervals.extend((max(a,x),min(b,y)) for x,y in zip(h['GTI'].data['START'],h['GTI'].data['STOP']) if y>a and x<b)
    intervals=union_gti(intervals) if ph_files else [(a,b)]
    length=np.zeros(len(rows))
    for left,right in intervals: length+=np.maximum(0,np.minimum(right,rows['STOP'])-np.maximum(left,rows['START']))
    def angle(r,d):
        r,d=np.asarray(r,dtype=float),np.asarray(d,dtype=float)
        return np.degrees(np.arccos(np.clip(np.sin(np.radians(dec))*np.sin(np.radians(d))+
            np.cos(np.radians(dec))*np.cos(np.radians(d))*np.cos(np.radians(r-ra)),-1,1)))
    good=(rows['DATA_QUAL']>0)&(rows['LAT_CONFIG']==1)
    p=window['recipe']['settings']
    if str(p['roicut']).lower()=='yes': good &= angle(rows['RA_ZENITH'],rows['DEC_ZENITH'])<=p['zmax_deg']-p['select_radius_deg']
    weight=rows['LIVETIME']*length/(rows['STOP']-rows['START'])*good
    return rows,weight,geometry


def sun_separation(ft2,window,ra,dec,ph_files=(),flag_deg=25.):
    """FT2 Sun positions weighted by good-time LIVETIME before the Sun cut."""
    rows,weight,_=diagnostic_rows(ft2,window,ra,dec,ph_files)
    if not {'RA_SUN','DEC_SUN'}.issubset(rows.names):
        return dict(sun_min_deg=None,sun_mean_deg=None,sun_status='FT2 Sun columns unavailable')
    def angle(r,d):
        r,d=np.asarray(r,dtype=float),np.asarray(d,dtype=float)
        return np.degrees(np.arccos(np.clip(np.sin(np.radians(dec))*np.sin(np.radians(d))+
            np.cos(np.radians(dec))*np.cos(np.radians(d))*np.cos(np.radians(r-ra)),-1,1)))
    angles=angle(rows['RA_SUN'],rows['DEC_SUN']); use=(weight>0)&np.isfinite(angles)
    minimum=float(angles[use].min()) if use.any() else None
    mean=float(np.average(angles[use],weights=weight[use])) if use.any() else None
    return dict(sun_min_deg=minimum,sun_mean_deg=mean,sun_status='ok' if use.any() else 'no_good_time',
                sun_flag_deg=flag_deg,sun_warning=(f'Sun within {minimum:.1f}° of the target during this window; the background model omits solar emission.'
                if minimum is not None and minimum<flag_deg else None))


class Acquisitions:
    def __init__(self,data,fetcher=None):
        self.data = Path(data); self.fetcher = fetcher or FSSC()

    def obtain(self,item,anchor,snapshot_met,now_met):
        from engine.rubinlat_run import LATENCY_S
        require_space(self.data);validate_areas(self.data)
        geometry = dict(ra=anchor['ra'],dec=anchor['dec'],radius_deg=item['plan']['radius_deg'],emin=100.,emax=1e5)
        root = self.data/'r5_data'/digest(dict(oid=item['orcus_id'],**geometry))[:24]
        stop = item['plan']['windows']['cum']['met_stop']; final = item['phase']=='FINAL'
        required = stop+72*3600 if final else stop
        if final and now_met < required+LATENCY_S: return None
        query = dict(geometry,met_start=anchor['t0_met']-1000.,
                     met_stop=max(required,now_met-LATENCY_S) if final else max(stop+6000.,now_met-LATENCY_S))
        candidates=[]
        result=item.get('result') or {}
        provisional_submit=result.get('provisional_submit_met',result.get('submit_met',0))
        # Backward-compatible recovery from the retained provisional receipt.
        for p in root.glob('acq_*/receipt.json'):
            r=json.loads(p.read_text())
            if r.get('query_url')==result.get('provisional_query_url'):
                provisional_submit=max(provisional_submit,r['submit_met'])
        for p in sorted(root.glob('acq_*/receipt.json')):
            try: r=resolve_receipt(self.data,p,json.loads(p.read_text()))
            except (ValueError,OSError) as exc:
                log(self.data,'receipt_refused',path=str(p),error=str(exc)); continue
            if r.get('ft2_gap') or r.get('delivery_conflict'): continue
            q=r['query']
            if (all(q.get(k)==v for k,v in geometry.items()) and q['met_start']<=query['met_start']
                and min(r['ft1_horizon'],r['ft2_horizon'])>=required
                and all(Path(f).exists() for f in r['ph_files']+r['sc_files'])
                and (not final or (r['submit_met']>=max(required,provisional_submit) and
                     r['query_url']!=(item.get('result') or {}).get('provisional_query_url')))):
                candidates.append((p,r))
        if candidates: receipt_path,receipt=max(candidates,key=lambda pr:pr[1]['submit_met'])
        else:
            pending=result.get('pending_query')
            if pending:
                try:
                    dest=Path(pending['dest'])
                    if not dest.is_absolute(): dest=self.data/dest
                    confined(self.data,root,dest/'pending.json','r5_data')
                    disk_pending=json.loads((dest/'pending.json').read_text()) if (dest/'pending.json').exists() else pending
                    pending=None if disk_pending.get('abandoned') else disk_pending
                except (KeyError,ValueError,OSError) as exc:
                    log(self.data,'pending_refused',error=str(exc));pending=None
            if not pending:
                # Durable event/geometry-level discovery survives SIGKILL and is
                # shared by sibling checkpoints. Never resume insufficient queries.
                for pp in (sorted(root.glob('acq_*/pending.json')) if isinstance(self.fetcher,FSSC) else []):
                    confined(self.data,root,pp,'r5_data')
                    q=json.loads(pp.read_text());params=q.get('query',{})
                    if q.get('abandoned') or (pp.parent/'receipt.json').exists() or (pp.parent/'retention_manifest.json').exists(): continue
                    if (all(params.get(k)==v for k,v in geometry.items()) and params.get('met_start',float('inf'))<=query['met_start']
                        and params.get('met_stop',0)>=required and (not final or
                        (q.get('submit_met',0)>=max(required,provisional_submit) and q.get('query_url')!=result.get('provisional_query_url')))):
                        pending=q;dest=pp.parent;break
            if not pending: dest=root/('acq_'+str(time.time_ns())+'_'+uuid.uuid4().hex[:8])
            confined(self.data,root,dest/'pending.json','r5_data')
            if pending: query=pending['query']
            from engine.fssc_rate import query_slot,SlotBusy
            remaining=getattr(self.fetcher,'remaining',None)
            budget=min(POLL_MAX_SECONDS,remaining()/2) if callable(remaining) else POLL_MAX_SECONDS
            try:
                # Parallel workers: at most FSSC_CONCURRENCY acquisitions talk to FSSC at once.
                with query_slot(data=self.data,stop=getattr(self.fetcher,'stop',lambda:False),budget=budget):
                    receipt=(self.fetcher.acquire(query,dest,pending=pending,
                             max_wait=min(POLL_MAX_SECONDS,self.fetcher.remaining()/2)) if isinstance(self.fetcher,FSSC)
                             else self.fetcher.acquire(query,dest))
            except SlotBusy:
                # Same deferral as the shared submit quota; a pending query stays in the item result.
                raise RateLimited((self.fetcher.clock if isinstance(self.fetcher,FSSC) else time.time)()+45) from None
            except (QueryPending,InfraError) as exc:
                if getattr(exc,'pending',None):
                    exc.pending=dict(exc.pending,dest=str(dest.relative_to(self.data)),orcus_id=item['orcus_id'])
                    write_json(dest/'pending.json',exc.pending)
                if getattr(exc,'abandoned',False) and (dest/'pending.json').exists():
                    q=json.loads((dest/'pending.json').read_text());q.update(abandoned=True,orcus_id=item['orcus_id'])
                    write_json(dest/'pending.json',q)
                raise
            receipt.update(phase=item['phase'],t_k=item['t_k'],orcus_id=item['orcus_id'])
            receipt_path=dest/'receipt.json';write_json(receipt_path,relative_receipt(self.data,receipt))
            write_json(root/'latest.json',dict(receipt_path=str(receipt_path.relative_to(self.data))))
        try: bundle=acquisition_bundle(receipt,receipt_path.parent/'adapter')
        except DataConflict:
            raw=json.loads(receipt_path.read_text());raw['delivery_conflict']=True;write_json(receipt_path,raw)
            raise
        evidence=dict(ft1_horizon=bundle['ft1_horizon'],ft2_horizon=bundle['ft2_horizon'],snapshot_met=snapshot_met,
                      query_url=receipt['query_url'],query=receipt['query'],submit_met=receipt['submit_met'])
        if final:
            evidence.update(ft2_refetched_met=receipt['submit_met'],full_window_refetch=True,
                            provisional_query_url=(item.get('result') or {}).get('provisional_query_url'))
        bundle.update(evidence=evidence,acquisition=str(receipt_path.relative_to(self.data)))
        return bundle



def reject_gap(data,bundle):
    if not bundle.get('acquisition'): return
    p=Path(bundle['acquisition']); p=p if p.is_absolute() else Path(data)/p
    r=json.loads(p.read_text());r['ft2_gap']=True;write_json(p,r)


def cached_digest(data,bundle,window,anchor,dep_set_sha):
    """Once per acquisition/window/anchor/code, including correction propagation."""
    if not bundle.get('acquisition'): return window_digest(bundle,window,anchor,dep_set_sha)
    p=Path(bundle['acquisition']);p=p if p.is_absolute() else Path(data)/p
    cache=p.parent/'window_digests.json'
    values=json.loads(cache.read_text()) if cache.exists() else {}
    key=digest([window['met_start'],window['met_stop'],window['recipe'],{k:anchor[k] for k in ('t0_met','ra','dec','delta_s')},dep_set_sha])
    if key not in values:
        try: values[key]=window_digest(bundle,window,anchor,dep_set_sha)
        except DataConflict:
            raw=json.loads(p.read_text());raw['delivery_conflict']=True;write_json(p,raw);raise
        write_json(cache,values)
    return values[key]
