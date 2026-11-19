"""C2 FINAL replay: real fit windows, explicitly mocked archive coverage after day 1."""
from pathlib import Path
import sys,os,json,shutil,time
import numpy as np
from astropy.io import fits
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay_phase3_round2 as replay
from engine.r5_runner import R5Runner
from engine.r5_data import Acquisitions
from engine.r5_daemon import initialize
from engine.r5_policy import wall_from_met
from engine.tests.phase3_archive import MockFSSC
from engine.pipeline_common import file_lock,write_json
from engine.product_store import file_record
from engine import r5_products as products

DATA=replay.DATA;AUDIT=replay.AUDIT;T0=813352628.162212;OID='GRB261010A_R5'


def append_table(original,extra,ext,after,stop):
    with fits.open(original,memmap=False) as h,fits.open(extra,memmap=False) as e:
        output=fits.HDUList([x.copy() for x in h]);old=h[ext].data;new=e[ext].data
        mask=(new['STOP']>after)&(new['START']<stop)
        if ext=='SC_DATA':mask&=new['START']>=after
        table=fits.BinTableHDU.from_columns(h[ext].columns,nrows=len(old)+int(mask.sum()),header=h[ext].header,name=ext)
        for col in h[ext].columns:
            values=np.array(new.field(col.name)[mask])
            if ext=='GTI' and col.name=='START':values=np.maximum(after,values)
            if ext=='GTI' and col.name=='STOP':values=np.minimum(stop,values)
            table.data[col.name]=np.concatenate([np.array(old.field(col.name)),values])
        output[ext]=table
    return output


def main():
    with file_lock(replay.ROOT/'RubinLAT_data/state/fermitools.lock'):
        replay.COSTS.update(json.loads((AUDIT/'phase3_round2_progress.json').read_text()))
        state=initialize(DATA)
        native=DATA/'archive/GRB261010A';globaldata=DATA/'archive/SN_field'
        dest=DATA/'archive/GRB261010A_FINAL_mock_extension';dest.mkdir(parents=True,exist_ok=True)
        with fits.open(native/'ph_0000.fits') as h:phend=float(max(h['GTI'].data['STOP']))
        with fits.open(native/'ft2.fits') as h:scend=float(max(h['SC_DATA'].data['STOP']))
        ph=append_table(native/'ph_0000.fits',globaldata/'ph_0000.fits','GTI',phend,T0+500000)
        ph.writeto(dest/'ph_0000.fits',overwrite=True,checksum=True);ph.close()
        sc=append_table(native/'ft2.fits',globaldata/'ft2.fits','SC_DATA',scend,T0+500000)
        sc.writeto(dest/'ft2.fits',overwrite=True,checksum=True);sc.close()
        disclosure=dict(status='MOCK_ARCHIVE_EXTENSION',native_photon_horizon=phend,
            description='GRB-region photons exist only through T0+86400 s. Beyond this point only global GTIs and spacecraft rows from the copied SN field archive are supplied. No GRB-region photon coverage or measurement beyond the native horizon is claimed. All fitted windows end by T0+80000 s and preserve native rows exactly.',
            sources=[file_record(p) for p in (native/'ph_0000.fits',native/'ft2.fits',globaldata/'ph_0000.fits',globaldata/'ft2.fits')])
        write_json(dest/'DISCLOSURE.json',disclosure)
        replay.COSTS['final_disclosure']=disclosure
        target=replay.event(OID,T0,248.748,26.582,'gcn')
        fetch=MockFSSC(dest/'ph_0000.fits',dest/'ft2.fits',lambda:replay.clock[0])
        stages=replay.RealStages(DATA,acquisitions=Acquisitions(DATA,fetch))
        runner=R5Runner(replay.ROOT,state,stages=stages,autofix=replay.NoAgent(),
                        clock=lambda:wall_from_met(replay.clock[0]),lock_held=True)
        confirmations=[]
        for tk in (1000,5000,20000):
            row=next(r for r in state.items() if r['orcus_id']==OID and r['t_k']==tk)
            required=T0+tk+259200;replay.clock[0]=required+43200+7200
            state.snapshot(target,dict(harness='C2',target=vars(target)),replay.clock[0])
            before={role:products.current(DATA,OID,tk,role) for role in ('cum','bin')}
            n=len(replay.COSTS['measurements']);runner.one(row);after=state.get(row['id'])
            records={role:products.current(DATA,OID,tk,role) for role in ('cum','bin')}
            with fits.open(dest/'ft2.fits') as h:
                r=h['SC_DATA'].data;in_gap=not np.any((r['START']<=required)&(r['STOP']>required))
                gap=None
                if in_gap:
                    previous_stop=float(max(r['STOP'][r['STOP']<=required]))
                    next_start=float(min(r['START'][r['START']>required]))
                    gap=dict(previous_stop_met=previous_stop,next_start_met=next_start,
                             duration_seconds=next_start-previous_stop)
            result=dict(t_k=tk,required_met=required,threshold_inside_real_SAA=bool(in_gap),
                        threshold_gap=gap,
                        finality=after['finality'],new_real_fits=len(replay.COSTS['measurements'])-n,
                        revisions={role:[before[role]['revision'],records[role]['revision']] for role in before},
                        evidence=records['cum']['evidence'],records={k:v['record_path'] for k,v in records.items()})
            confirmations.append(result);replay.COSTS['final_promotions']=confirmations;replay.save()
            assert after['finality']=='FINAL' and result['new_real_fits']==0,result
            assert all(records[r]['fit_reference'] for r in records)
            print('IDENTICAL FINAL PROMOTED',tk,'SAA',in_gap,flush=True)
        assert any(r['threshold_inside_real_SAA'] for r in confirmations)
        # A cold acquisition cache represents a newly requested corrected delivery;
        # it prevents the valid previous acquisition from satisfying the request.
        row=next(r for r in state.items() if r['orcus_id']==OID and r['t_k']==1000)
        with fits.open(dest/'ft2.fits') as h:
            r=h['SC_DATA'].data
            dec=np.deg2rad(26.582);ra=248.748
            def angle(rra,rdec):return np.degrees(np.arccos(np.clip(np.sin(dec)*np.sin(np.deg2rad(rdec))+np.cos(dec)*np.cos(np.deg2rad(rdec))*np.cos(np.deg2rad(rra-ra)),-1,1)))
            mask=(r['START']>T0)&(r['STOP']<T0+1000)&(r['DATA_QUAL']>0)&(r['LAT_CONFIG']==1)&(angle(r['RA_SCZ'],r['DEC_SCZ'])<65)&(angle(r['RA_ZENITH'],r['DEC_ZENITH'])<=93)
            changed=r[np.flatnonzero(mask)[0]];changed_met=float((changed['START']+changed['STOP'])/2)
        replay.clock[0]=max(replay.clock[0]+3600,T0+1000+259200+43200+10000)
        corrected=MockFSSC(dest/'ph_0000.fits',dest/'ft2.fits',lambda:replay.clock[0]);corrected.modify_met=changed_met
        runner.stages.acquisitions=Acquisitions(DATA/'corrected_delivery',corrected)
        state.snapshot(target,dict(harness='C2',target=vars(target)),replay.clock[0])
        before={role:products.current(DATA,OID,1000,role) for role in ('cum','bin')};n=len(replay.COSTS['measurements'])
        runner.one(row);after={role:products.current(DATA,OID,1000,role) for role in ('cum','bin')}
        result=dict(t_k=1000,changed_column='DATA_QUAL',changed_row_midpoint_met=changed_met,
                    old_value=int(changed['DATA_QUAL']),new_value=0,new_real_fits=len(replay.COSTS['measurements'])-n,
                    revisions={role:[before[role]['revision'],after[role]['revision']] for role in before},
                    records={k:v['record_path'] for k,v in after.items()})
        replay.COSTS['final_changed_ft2']=result
        assert result['new_real_fits']==2 and all(after[r]['revision']>before[r]['revision'] for r in after),result
        replay.COSTS['pages']={oid:products.render(DATA,state,oid) for oid in (OID,'SN_field_R5')}
        replay.COSTS['status']='provisional and FINAL replays complete';replay.save()
        write_json(AUDIT/'phase3_costs.json',replay.COSTS)
        print('CORRECTED FT2 REAL REFIT',json.dumps(result),flush=True)


if __name__=='__main__':main()
