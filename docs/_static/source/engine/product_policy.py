"""Derived product outcome. Protected from automatic plumbing repairs."""
from decimal import Decimal,ROUND_HALF_UP

def best_row(records):
    rows=records.get('SUMMARY',{}).get('numbers',{}).get('rows',[])
    return max(rows,key=lambda r:r.get('TS_g2',-1),default={})


def verdict(records):
    row=best_row(records)
    if not row:return 'LAT result unavailable; inspect product status.'
    ts=row['TS_g2'];finality=records['SUMMARY']['finality'];qc=row.get('fit_qc',{}).get('status','UNKNOWN')
    printed=format(Decimal(str(ts)).quantize(Decimal('.01'),rounding=ROUND_HALF_UP),'f')
    if qc!='PASS':return f'{finality}: fit QC {qc}; TS_g2={printed}; no scientific claim.'
    label='LAT excess; watch' if ts>=9 else 'No significant LAT excess'
    return f'{finality}: {label}; TS_g2={printed} ({row.get("window","window")}); not trial-calibrated.'
