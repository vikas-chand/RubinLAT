"""Independent analytic checks for displayed product measurements; no Fermitools."""
import math
import re
import xml.etree.ElementTree as ET
from decimal import Decimal,ROUND_HALF_UP


def analytic_powerlaw(xml,source,emin,emax):
    root=ET.parse(xml).getroot()
    node=next(s for s in root if s.get('name')==source).find('spectrum')
    if node.get('type')!='PowerLaw':raise ValueError('Analytic checker supports PowerLaw targets only')
    p={n.get('name'):n for n in node.findall('parameter')}
    value=lambda n:float(p[n].get('value'))*float(p[n].get('scale','1'))
    norm,index,pivot=value('Prefactor'),value('Index'),value('Scale')
    def integral(power):
        return math.log(emax/emin) if abs(power)<1e-12 else (emax**power-emin**power)/power
    unit=norm*pivot**(-index)
    photon=unit*integral(index+1);energy=unit*integral(index+2)*1.602176634e-6
    relative=(float(p['Prefactor'].get('error'))*float(p['Prefactor'].get('scale','1'))/norm
              if norm and p['Prefactor'].get('error') is not None else None)
    return dict(gamma=-index,photon_flux=photon,energy_flux=energy,
                photon_flux_err=None if relative is None else photon*relative,
                energy_flux_err=None if relative is None else energy*relative,
                gamma_fixed=p['Index'].get('free')=='0')


def check_fit(row,xml,source):
    expected=analytic_powerlaw(xml,source,row['emin_mev'],row['emax_mev']);errors=[]
    if not expected['gamma_fixed'] or expected['gamma']!=2.:errors.append('XML is not fixed Gamma=2')
    # Source.flux uses 100 logarithmic trapezoid samples (installed pyLikelihood.py
    # Source.flux signature); AnalysisBase.fluxError uses 1000. For exp(k*log E),
    # the trapezoid/exact ratio is (k*h/2)/tanh(k*h/2). Gamma=2 energy flux has k=0.
    def quadrature_factor(points):
        x=math.log(row['emax_mev']/row['emin_mev'])/(points-1)/2
        return x/math.tanh(x)
    expected['photon_flux']*=quadrature_factor(100)
    if expected['photon_flux_err'] is not None:expected['photon_flux_err']*=quadrature_factor(1000)
    for key in ('photon_flux','energy_flux','photon_flux_err','energy_flux_err'):
        a,b=row.get(key),expected[key]
        if b is not None and (a is None or not math.isclose(a,b,rel_tol=2e-6,abs_tol=1e-30)):
            errors.append(key+' disagrees with analytic XML integration')
    if row['TS_g2']!=max(0.,row['TS_raw']):errors.append('TS_g2 is not clipped TS_raw')
    if row.get('TS_free') is not None and row['TS_free']!=max(0.,row['TS_free_raw']):
        errors.append('TS_free is not clipped TS_free_raw')
    return errors


def check_summary(record):
    window=record['parameters']['window']
    rows=[r for r in record['numbers']['rows'] if r['window']==window]
    models=[f['path'] for f in record['files'] if f['role']=='model_g2.xml']
    if len(rows)!=1 or len(models)!=1:return ['Current window/model identity is ambiguous']
    return check_fit(rows[0],models[0],record['event']['source_name'])


def check_printed_summary(text,row):
    errors=[]
    keys=('TS_g2','TS_free','gamma','gamma_err','photon_flux','photon_flux_err',
          'energy_flux','energy_flux_err','ul95_profile','ul95_bayesian','npred')
    for key in keys:
        if key not in row:continue
        match=re.search(r'\b'+key+r':\s*([^\s]+)',text)
        if not match:errors.append('Printed field missing: '+key);continue
        value=row[key]
        if value is None:
            if match[1]!='unavailable':errors.append('Printed missing-value mismatch: '+key)
            continue
        expected=Decimal(str(value))
        if expected:
            expected=expected.quantize(Decimal(10)**(expected.adjusted()-2),rounding=ROUND_HALF_UP)
        try:observed=Decimal(match[1])
        except Exception:errors.append('Printed numeric parse failed: '+key);continue
        if observed!=expected:errors.append('Printed numeric mismatch: '+key)
    return errors
