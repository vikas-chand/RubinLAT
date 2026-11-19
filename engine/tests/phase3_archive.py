"""Offline FSSC archive double, also used by the separate real-fit C2 harness."""
from pathlib import Path
import uuid
import numpy as np
from astropy.io import fits
from engine.r5_data import horizons
from engine.product_store import file_record
from engine.pipeline_common import write_json


def select_hdu(hdu,mask):
    """Decode and re-encode each original column, including X and L fields."""
    import copy
    columns=[]
    for c in hdu.columns:
        column=copy.copy(c);column.array=np.array(hdu.data.field(c.name)[mask]);columns.append(column)
    return fits.BinTableHDU.from_columns(columns,nrows=int(np.count_nonzero(mask)),header=hdu.header,name=hdu.name)


class MockFSSC:
    def __init__(self,ph,sc,clock,*,latency=43200):
        self.ph,self.sc=Path(ph),Path(sc);self.clock=clock;self.latency=latency
        self.calls=[];self.modify_met=None;self.extension=None

    def acquire(self,query,dest):
        dest=Path(dest);dest.mkdir(parents=True,exist_ok=False)
        now=self.clock();a=query['met_start'];b=min(query['met_stop'],now-self.latency)
        with fits.open(self.ph,memmap=False) as src:
            h=fits.HDUList([x.copy() for x in src]);ev=src['EVENTS'].data
            h['EVENTS']=select_hdu(src['EVENTS'],(ev['TIME']>=a)&(ev['TIME']<b))
            g=src['GTI'].data;mask=(g['STOP']>a)&(g['START']<b)
            h['GTI']=select_hdu(src['GTI'],mask)
            h['GTI'].data['START']=np.maximum(a,h['GTI'].data['START'])
            h['GTI'].data['STOP']=np.minimum(b,h['GTI'].data['STOP'])
            h['EVENTS'].header['TSTART']=a;h['EVENTS'].header['TSTOP']=b
            h.writeto(dest/'ph_0000.fits',checksum=True);h.close()
        with fits.open(self.sc,memmap=False) as src:
            h=fits.HDUList([x.copy() for x in src]);rows=src['SC_DATA'].data
            h['SC_DATA']=select_hdu(src['SC_DATA'],(rows['STOP']>a)&(rows['START']<b))
            if self.modify_met is not None:
                rows=h['SC_DATA'].data;mask=(rows['START']<=self.modify_met)&(rows['STOP']>self.modify_met)
                rows['DATA_QUAL'][mask]=0
            h.writeto(dest/'ft2.fits',checksum=True);h.close()
        ph=[str(dest/'ph_0000.fits')];sc=[str(dest/'ft2.fits')]
        receipt=dict(query=dict(query),submit_met=now,query_url='https://fermi.gsfc.nasa.gov/mock/'+uuid.uuid4().hex,
                     ph_files=ph,sc_files=sc,files=[file_record(p) for p in ph+sc],**horizons(ph,sc))
        self.calls.append(receipt);write_json(dest/'receipt.json',receipt);return receipt
