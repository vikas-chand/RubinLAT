"""Append-only, unique (Orcus id, channel, window) results with strict schema."""
import csv
import io
import os
from pathlib import Path
from engine.pipeline_common import file_lock, redact

COLUMNS = ['orcus_id', 'name', 'ra', 'dec', 't0', 'window', 'channel', 'TS', 'ts_dof_note',
           'Γ', 'flux', 'UL95', 'fit_status', 'ul_status', 'best_multiplet', 'n_photons',
           'git_sha', 'run_dir']


def append_result(data, target, plan, result, sha, run_dir):
    path = Path(data) / 'results' / 'results.csv'
    lk, trip = result.get('likelihood') or {}, result.get('triplet') or {}
    row = dict(orcus_id=target.orcus_id, name=target.name, ra=target.ra, dec=target.dec,
               t0=target.t0_mjd, window=plan['window_label'], channel=target.channel,
               TS=lk.get('ts'), ts_dof_note=(
                   'SN: existing 2-dof convention; index refit at TS>=10; no trials correction'
                   if target.channel == 'sn' else
                   'GRB: free index on detection; fixed-index refit for UL; no trials correction'),
               flux=lk.get('flux'), UL95=lk.get('upper_limit'), fit_status=lk.get('fit_status'),
               ul_status=lk.get('ul_status'), best_multiplet=trip.get('best_multiplet'),
               n_photons=trip.get('n_photons', result.get('n_events')), git_sha=sha, run_dir=str(run_dir))
    # Existing engine stores the signed power-law index, convention dN/dE ∝ E^-Γ.
    row['Γ'] = -lk['index'] if lk.get('index') is not None else None
    with file_lock(path.with_suffix('.lock')):
        if path.exists() and path.stat().st_size:
            with path.open(newline='') as stream:
                reader = csv.DictReader(stream)
                if reader.fieldnames != COLUMNS:
                    raise ValueError('Results CSV header mismatch')
                for prior in reader:
                    if None in prior or any(v is None for v in prior.values()):
                        raise ValueError('Results CSV contains an incomplete row')
                    if (prior['orcus_id'], prior['channel'], prior['window']) == (
                            str(target.orcus_id), target.channel, plan['window_label']):
                        return False
        new = not path.exists() or path.stat().st_size == 0
        out = io.StringIO()
        writer = csv.DictWriter(out, fieldnames=COLUMNS)
        if new:
            writer.writeheader()
        writer.writerow(row)
        with path.open('a', newline='') as stream:
            stream.write(redact(out.getvalue()))
            stream.flush()
            os.fsync(stream.fileno())
    return True
