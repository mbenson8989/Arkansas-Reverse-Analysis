"""Third check: every CSV cell, every plotted number and every number in the report/wiki/README is compared with PASS 2."""
import csv, json, re, sys, glob
sys.path.insert(0, 'scripts')
B = json.load(open('verification/pass2.json'))['races']; MAN = json.load(open('verification/output_manifest.json'))
from build_outputs import COLS, SW, SLUG  # column definitions only (re-running build_outputs is deterministic)
n = 0; bad = []
def cmp(where, exp, got):
    global n; n += 1
    if isinstance(exp, bool): ok = got == ('Yes' if exp else 'No')
    elif isinstance(exp, float): ok = abs(float(got) - exp) < 5e-7
    elif isinstance(exp, int): ok = int(got) == exp
    elif isinstance(exp, list): ok = got == '; '.join(exp)
    else: ok = str(got) == str(exp)
    if not ok: bad.append((where, exp, got))
LBLS = {'gov': 'Governor', 'sen': 'U.S. Senate', 'sos': 'Secretary of State'}
for k, R in B.items():
    rows = list(csv.reader(open(MAN['outputs'][k]['csv']))); hdr = rows[0]; assert hdr == [h for _, h in COLS]
    assert len(rows) == 76
    for r, ex in zip(rows[1:], R['counties']):
        for (key, _), cell in zip(COLS, r): cmp(f"{k}:{ex['county']}:{key}", R['statewide']['b'] if key == 'b' else ex[key], cell)
    if 'top10_csv' in MAN['outputs'][k]:
        top = sorted(R['counties'], key=lambda z: (-z['removal_votes'], z['county']))[:10]
        t = list(csv.reader(open(MAN['outputs'][k]['top10_csv'])))[1:]
        for i, (r, ex) in enumerate(zip(t, top)):
            for j, key in enumerate(['county', 'population', 'ballots', 'dem', 'rep', 'removal_pts', 'removal_votes', 'dem_after', 'rep_after_moved', 'winner_before', 'winner_moved'], 1):
                cmp(f'{k}:top10:{i}:{key}', ex[key], r[j])
            cmp(f'{k}:top10:{i}:rank', i + 1, r[0])
        cmp(f'{k}:top10_sum', sum(z['removal_votes'] for z in top), MAN['outputs'][k]['top10_sum'])
sw = list(csv.reader(open('data/AR_statewide_summary.csv')))
for r, k in zip(sw[1:], B):
    for (key, _), cell in zip(SW, r):
        if key in ('race', 'year', 'dem_name', 'rep_name'): continue  # labels, not figures
        cmp(f'summary:{k}:{key}', B[k]['statewide'][key], cell)
# charts
for ch in MAN['charts']:
    v = ch['values']
    if ch['race'] in B and 'dem' in v:
        s = B[ch['race']]['statewide']
        for key in ('dem', 'rep', 'dem_after', 'rep_after_moved', 'removal_votes'): cmp(f"chart:{ch['file']}:{key}", s[key], v[key])
        for key, d in (('margin_before_pts', 2), ('margin_moved_pts', 2), ('m', 4), ('b', 4)): cmp(f"chart:{ch['file']}:{key}", round(s[key], d), v[key])
    elif ch['race'] == 'all':
        for key, val in v.items(): cmp(f"chart:{ch['file']}:{key}", B[key]['statewide']['removal_votes'], val)
    elif ch['race'] == 'hist':
        for key, d in v.items():
            for q in ('m', 'b', 'r2'): cmp(f"chart:{ch['file']}:{key}:{q}", round(B[key]['statewide'][q], 2), d[q])
    else:
        top = sorted(B[ch['race']]['counties'], key=lambda z: (-z['removal_votes'], z['county']))[:10]
        for z in top: cmp(f"chart:{ch['file']}:{z['county']}", z['removal_votes'], v[z['county']])
        cmp(f"chart:{ch['file']}:count", 10, len(v))
# numbers in prose: every numeric token must be derivable from pass 2 (or be a structural constant listed below)
allowed = set()
def add(x):
    if isinstance(x, bool) or x is None: return
    if isinstance(x, int): allowed.update({f'{x:,}', str(x), f'{abs(x):,}', str(abs(x)), f'{round(x, -3):,}', f'{round(abs(x), -3):,}'})
    elif isinstance(x, float):
        for d in (0, 1, 2, 4, 6):
            allowed.update({f'{x:.{d}f}', f'{abs(x):.{d}f}', f'{round(x):,}', f'{abs(round(x)):,}'})
        allowed.update({f'{x/100:.4f}'})
for k, R in B.items():
    for v in R['statewide'].values(): add(v)
    for z in R['counties']:
        for v in z.values(): add(v)
    s = R['statewide']; add(100 * s['offset_part'] / (s['offset_part'] + s['resid_part'])); add(sum(sorted([z['removal_votes'] for z in R['counties']], reverse=True)[:10]))
t26 = json.load(open('raw/2026/api_GetTurnout.json')); p26 = json.load(open('raw/2026_primary/api_GetTurnout.json'))
add(t26['response']['totalBallotsCast']); add(p26['response']['totalBallotsCast'])
DQ = json.load(open('verification/data_quality.json')); [add(v) for v in DQ['white_2022_certified'].values()]
for v in DQ['overballot'].values():
    for z in v: add(z['excess'])
C = json.load(open('verification/compare.json'))['_total']; add(C['figures']); add(C['mismatches'])
STRUCT = {'2026', '2022', '2018', '75', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '0', '100', '50', '03', '18', '24', '27', '0.7', '0.8', '86', '85', '1–4', '2025'}
add(n); add(len(bad))  # this check's own totals, quoted in the report
prose_bad = []
for fn in ['report/Arkansas-Reverse-Analysis.md', 'wiki/Arkansas-Reverse-Analysis.md', 'wiki/Home.md', 'README.md', 'docs/Methodology.md']:
    txt = open(fn).read()
    txt = re.sub(r'\]\([^)]*\)', ']', txt); txt = re.sub(r'`[^`]*`', '', txt)  # drop link targets and code paths
    for tok in re.findall(r'(?<![\w.])\d[\d,]*(?:\.\d+)?', txt):
        tok = tok.rstrip(',.')
        n_ = tok
        if n_ in STRUCT or n_ in allowed: continue
        prose_bad.append((fn, tok))
out = dict(figures=n, mismatches=len(bad), detail=bad[:50], prose_tokens_unverified=sorted(set(prose_bad)))
json.dump(out, open('verification/check_outputs.json', 'w'), indent=1)
print(n, 'checks', len(bad), 'mismatches;', 'unverified prose tokens:', sorted(set(t for _, t in prose_bad)))
