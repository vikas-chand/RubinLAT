"""RubinLAT workflow figure (ZTFReST Fig. 1 style). Writes an SVG; facts verified against engine/ on 2026-12-07."""
import sys
W, H = 1120, 800
BG, BOX, BOXS, TXT, SUB, GOLD, TEAL, RED = '#102b38', '#173f50', '#87d3cc', '#f2f6f8', '#b9d3dc', '#e8bd70', '#87d3cc', '#e39a8f'
F = "Lato, 'Helvetica Neue', Arial, sans-serif"
out = []
def text(x, y, lines, size=14, anchor='middle'):
    for i, (s, kind) in enumerate(lines):
        fill = TXT if kind == 'b' else SUB
        weight = 'bold' if kind == 'b' else 'normal'
        sz = size + 1 if kind == 'b' else size - 1
        out.append(f'<text x="{x}" y="{y + i*18}" text-anchor="{anchor}" font-family="{F}" font-size="{sz}" font-weight="{weight}" fill="{fill}">{s}</text>')
def box(x, y, w, h, lines, stroke=BOXS, fill=BOX, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.6"{d}/>')
    text(x + w/2, y + h/2 - 9*(len(lines)-1) + 5, lines)
def diamond(cx, cy, hw, hh, lines):
    out.append(f'<path d="M{cx} {cy-hh} L{cx+hw} {cy} L{cx} {cy+hh} L{cx-hw} {cy} Z" fill="#3a3320" stroke="{GOLD}" stroke-width="1.6"/>')
    text(cx, cy - 9*(len(lines)-1) + 5, [(s, 'b') for s in lines], size=13)
def cyl(x, y, w, h, lines):
    e = 9
    out.append(f'<path d="M{x} {y+e} A{w/2} {e} 0 0 1 {x+w} {y+e} V{y+h-e} A{w/2} {e} 0 0 1 {x} {y+h-e} Z" fill="#1d4a5c" stroke="{BOXS}" stroke-width="1.6"/>')
    out.append(f'<path d="M{x} {y+e} A{w/2} {e} 0 0 0 {x+w} {y+e}" fill="none" stroke="{BOXS}" stroke-width="1.6"/>')
    text(x + w/2, y + h/2 - 9*(len(lines)-1) + 8, lines)
def arrow(pts, label=None, lx=None, ly=None, color=TEAL, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    out.append(f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{color}" stroke-width="1.8" marker-end="url(#ah)"{d}/>')
    if label:
        out.append(f'<text x="{lx}" y="{ly}" text-anchor="middle" font-family="{F}" font-size="12.5" font-style="italic" fill="{GOLD}">{label}</text>')
def lane(y, label):
    out.append(f'<text x="22" y="{y}" font-family="{F}" font-size="12" letter-spacing="1.5" fill="{SUB}" opacity=".8">{label}</text>')

out.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">')
out.append('<title id="t">RubinLAT workflow</title><desc id="d">From alert streams through Orcus, classification, the checkpoint ladder, LAT data, likelihood fits and quality checks to event pages, with the supervisor underneath.</desc>')
out.append(f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="{TEAL}"/></marker></defs>')
out.append(f'<rect width="{W}" height="{H}" rx="18" fill="{BG}"/>')
# lane 1: intake
lane(30, 'INTAKE  ·  EVERY CYCLE')
box(20, 50, 185, 100, [('Alert streams', 'b'), ('Rubin/LSST and ZTF', 's'), ('GCN: GRBs, X-ray transients', 's'), ('CHIME FRBs, AMON neutrinos', 's')], stroke='#5f8f99', fill='#20444f')
box(235, 65, 120, 70, [('Orcus', 'b'), ('alert hub', 's')], stroke='#5f8f99', fill='#20444f')
box(385, 45, 190, 110, [('Poll and register', 'b'), ('600 s by default; Orcus GET', 's'), ('class, T₀, optical bracket', 's'), ('held if T₀ is missing', 's'), ('or in conflict', 's')])
cyl(390, 175, 180, 62, [('Event ledger', 'b'), ('events, inputs, checkpoints', 's')])
diamond(668, 100, 62, 44, ['Event', 'admitted?'])
box(780, 48, 200, 52, [('Class window', 'b'), ('GRB, FXT 10 d … SLSN, IIn 1 yr', 's')])
box(780, 112, 200, 52, [('Held by default', 'b'), ('unmapped or unresolved input', 's')], stroke=RED)
arrow([(205, 100), (233, 100)]); arrow([(355, 100), (383, 100)]); arrow([(575, 100), (604, 100)])
arrow([(480, 155), (480, 173)])
arrow([(730, 100), (752, 100), (752, 74), (778, 74)], 'yes', 765, 66)
arrow([(752, 100), (752, 138), (778, 138)], 'no', 765, 156)
arrow([(980, 74), (1010, 74), (1010, 252)])
# lane 2: schedule and data
lane(268, 'SCHEDULE AND DATA  ·  PER CHECKPOINT')
box(885, 254, 215, 128, [('Checkpoint ladder', 'b'), ('10³-s steps to 10⁴ s,', 's'), ('10⁴-s steps to 10⁵ s,', 's'), ('10⁵-s steps to 10 d, then', 's'), ('10⁶-s and 10⁷-s steps to the stop', 's'), ('each: new bin + cumulative window', 's')])
box(675, 280, 190, 76, [('Fetch LAT data (FSSC)', 'b'), ('eligible ≥12 h after window end', 's'), ('photon and spacecraft files', 's')])
diamond(565, 318, 72, 46, ['Data cover', 'the window?'])
diamond(392, 318, 64, 44, ['In LAT', 'view?'])
box(40, 292, 210, 52, [('Recorded: not in LAT view', 'b'), ('no fit and no limit; stored', 's')], stroke=RED)
arrow([(885, 318), (867, 318)]); arrow([(675, 318), (639, 318)])
arrow([(565, 272), (565, 246), (770, 246), (770, 278)], 'no: wait and retry', 668, 240)
arrow([(493, 318), (458, 318)], 'yes', 476, 310)
arrow([(328, 318), (252, 318)], 'no', 290, 310)
# lane 3: analysis
lane(420, 'ANALYSIS')
box(292, 430, 200, 112, [('Likelihood fit (Fermitools)', 'b'), ('recipe set by window length:', 's'), ('SHORT ≤ 10⁵ s, MEDIUM ≤ 30 d,', 's'), ('LONG beyond', 's'), ('TS at Γ = 2; flux or 95% UL', 's')])
box(522, 444, 170, 84, [('Quality checks', 'b'), ('parameter at a limit', 's'), ('Sun and Moon', 's'), ('neighbouring flares', 's')])
diamond(812, 486, 92, 52, ['Additional', 'product due?'])
box(950, 456, 150, 60, [('Maps and spectra', 'b'), ('separate schedules', 's')])
arrow([(392, 362), (392, 428)], 'yes', 410, 398)
arrow([(492, 486), (520, 486)]); arrow([(692, 486), (718, 486)])
arrow([(904, 486), (948, 486)], 'yes', 926, 478)
text(500, 559, [('Maps: flux-bearing bins and selected cumulative checkpoints.', 's'), ('Spectra: trigger and follow-up schedule.', 's')], size=12)
# lane 4: products
lane(588, 'PRODUCTS')
cyl(735, 600, 160, 70, [('Product records', 'b'), ('versioned, with provenance', 's')])
box(400, 596, 300, 78, [('Event pages', 'b'), ('Summary · Image · Position · Light curve', 's'), ('Spectrum · Flash · Coincidences · Data', 's')])
box(180, 606, 190, 58, [('Orcus annotation', 'b'), ('not implemented', 's')], stroke='#5f8f99', fill='#20444f', dash='5 4')
arrow([(812, 538), (812, 598)], 'no', 828, 587)
arrow([(1025, 516), (1025, 635), (897, 635)])
arrow([(735, 635), (702, 635)]); arrow([(400, 635), (372, 635)], dash='5 4')
text(550, 692, [('FINAL requires the +72 h coverage and full-refetch checks to pass; it does not mean scientifically validated.', 's')], size=13)
# supervisor band
out.append(f'<rect x="20" y="712" width="{W-40}" height="70" rx="8" fill="#2c2a1c" stroke="{GOLD}" stroke-width="1.4"/>')
text(40, 738, [('Supervisor', 'b')], anchor='start')
text(140, 733, [('Infrastructure errors retry with backoff; configuration problems are held. Code errors go to a repair worker.', 's'),
                ('Eligible verified patches merge automatically by default; protected analysis files cannot be patched.', 's'),
                ('Worker count is configurable. Low disk pauses new claims.', 's')], size=13, anchor='start')
out.append('</svg>')
open(sys.argv[1], 'w').write('\n'.join(out))
