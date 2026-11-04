"""R1 Orcus localization membership. GET only; injected client supports offline tests."""
from datetime import datetime, timezone
from pathlib import Path
from engine.product_store import digest,file_record
from engine.pipeline_common import write_json


def instant(value):
    if isinstance(value,(float,int)):
        from astropy.time import Time
        return Time(value,format='mjd',scale='utc').to_datetime(timezone=timezone.utc).isoformat()
    d=datetime.fromisoformat(str(value).replace('Z','+00:00'))
    if d.tzinfo is None: d=d.replace(tzinfo=timezone.utc)
    return d.astimezone(timezone.utc).isoformat()


def query_coincidences(client,oid,start,end,out,*,saved_start=None,saved_end=None):
    """dateobs bracket and source-save dates are DIFFERENT filters.

    The API requires both source-save dates. A broad source-save interval avoids
    excluding a source saved after its first detection. Membership is by ID, not
    guessed circular containment. Hash every page of the actual responses.
    """
    start,end=instant(start),instant(end)
    if start>end: raise ValueError('Invalid coincidence bracket')
    saved_start=saved_start or '2001-01-01T00:00:00+00:00'
    saved_end=saved_end or datetime.now(timezone.utc).isoformat()
    if not saved_start or not saved_end: raise ValueError('startDate and endDate required')
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    files=[];queries=[]
    def pages(endpoint,key,params):
        rows=[];page=1;seen=set()
        while True:
            p={**params,'numPerPage':100,'pageNumber':page}
            response=client._get(endpoint,p)
            fp=digest(dict(endpoint=endpoint,params=p,response=response))
            path=out/(fp+'.json');write_json(path,dict(endpoint=endpoint,params=p,response=response))
            files.append(file_record(path,'HTTP response'));queries.append(dict(endpoint=endpoint,params=p))
            batch=response if isinstance(response,list) else response[key]
            if not isinstance(batch,list): raise ValueError('Malformed Orcus page')
            signature=digest(batch)
            if batch and signature in seen: raise ValueError('Repeated Orcus page')
            seen.add(signature);rows.extend(batch)
            total=response.get('totalMatches') if isinstance(response,dict) else None
            if not batch or (total is not None and len(rows)>=int(total)) or (total is None and len(batch)<100): break
            page+=1
        return rows
    events=pages('/api/gcn_event','events',{})
    matches=[];missing=[]
    for e in events:
        if not start<=instant(e['dateobs'])<=end: continue
        localizations=e.get('localizations') or []
        if not localizations: missing.append(e['dateobs'])
        for loc in localizations:
            name=loc.get('localization_name',loc.get('name')) if isinstance(loc,dict) else str(loc)
            if not name: missing.append(e['dateobs']);continue
            params=dict(localizationDateobs=e['dateobs'],localizationName=name,localizationCumprob=.9,
                        startDate=saved_start,endDate=saved_end)
            sources=pages('/api/sources','sources',params)
            if any(str(s.get('id',s.get('obj_id')))==str(oid) for s in sources):
                matches.append(dict(dateobs=e['dateobs'],localization=name,aliases=e.get('aliases',[]),cumprob=.9))
    return dict(status='incomplete' if missing else 'complete',matches=matches,
                unqueried_localizations=missing,bracket=[start,end],queries=queries),files
