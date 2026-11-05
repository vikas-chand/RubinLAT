"""Copy selected frozen figures and evidence; no measurements or network."""
from pathlib import Path
import hashlib
import json
import shutil

W = Path(__file__).resolve().parents[2]
DOCS = W / 'docs'
SITE = W / 'RubinLAT_data/test_tmp_phase3/p4b/site'
SELECTION = {
    'summary': 'data/live/products/AT2026nlu/SUMMARY/revisions/r5/summary.png',
    'image': 'data/live/products/AT2026nlu/IMAGE/revisions/r4/image.png',
    'position': 'data/live/products/SN2017egm/POSITION/revisions/r3/position.png',
    'lightcurve': 'data/grb_replay/r5_products/73405e619ed2692feb0b2d11/lightcurve.png',
    'spectrum': 'data/live/products/SN2017egm/SPECTRUM/revisions/r5/spectrum.png',
    'flash': 'data/live/products/AT2026nlu/FLASH/revisions/r3/flash.png',
    'coincidences': 'data/live/products/AT2026nlu/COINCIDENCES/revisions/r4/coincidences.png',
    'data': 'data/live/products/AT2026nlu/DATA/revisions/r4/data.png',
    'p3_bin_tsmap': 'data/real_p3/r5_products/bc5b6d27cce71644cae163de/1000_bin/POSITION/r1/position.png',
    'p3_decade_tsmap': 'data/real_p3/r5_products/bc5b6d27cce71644cae163de/10000_cum/POSITION/r1/position.png',
    'sn2017egm_lightcurve': 'SN2017egm/lightcurve.png',
    'at2026nlu_lightcurve': 'AT2026nlu/lightcurve.png',
}

def copy_file(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    return hashlib.sha256(dst.read_bytes()).hexdigest()

def prepare():
    entries = []
    for name, rel in SELECTION.items():
        src = SITE / rel
        dst = DOCS / '_static/examples' / (name + '.png')
        entries.append(dict(path=str(dst.relative_to(DOCS)), source=str(src.relative_to(W)),
                            sha256=copy_file(src, dst), kind='stored figure, byte-identical'))
    (DOCS / 'figures_manifest.json').write_text(json.dumps(entries, indent=2) + '\n')
    copy_file(W / 'assets/logo.svg', DOCS / '_static/logo.svg')
    evidence = ['audits/orcus_pipeline_2026-10-23/REPORT_phase1.md',
                'audits/orcus_pipeline_2026-10-23/REPORT_phase2.md',
                'audits/orcus_pipeline_2026-10-23/REPORT_phase3.md',
                'audits/M0_design/run8/codex_findings.md',
                'audits/M1a_contracts/run3/SPEC.md', 'audits/M1b_engine/run4/KNOWN_LIMITS.md',
                'notes/HANDOFF_2026-10-03.md', 'notes/sn2017egm_regression_target.md',
                'env/threeML.conda-explicit.lock', 'env/pip-requirements.txt',
                'engine/demo_090902B/report.json',
                'RubinLAT_data/test_tmp_phase3/p4b/suite_summary.json',
                'RubinLAT_data/test_tmp_phase3/p4b_verify/VERIFY_P4b.md']
    for path in evidence: copy_file(W / path, DOCS / '_static/source' / path)
    parent = Path('/Users/salim/Desktop/Projects/RubinLAT')
    copy_file(parent / 'audits/orcus_pipeline_2026-10-23/REPORT_phase0.md', DOCS / '_static/evidence/REPORT_phase0.md')
    for name in ['GRB090902B_r6_isoedisp', 'SN2017egm_W2_r6_isoedisp', 'EMPTYFIELD2_r6_isoedisp']:
        root = parent / 'RubinLAT_data/runs' / name
        for rel in ['gate.json', 'rubinlat_report/report.json']:
            src = root / rel
            if src.exists(): copy_file(src, DOCS / '_static/evidence' / name / rel)
    print(f'Copied {len(entries)} example figures and frozen evidence')

if __name__ == '__main__': prepare()
