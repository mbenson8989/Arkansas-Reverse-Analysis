"""PASS 2 — independent code path. Re-parses the BULK FullDataFile.json of each election (results.tally-enr.com),
summing PRECINCT rows up to counties, with plain Python and exact Fractions (closed-form least squares).
No pandas/numpy, does not import pass1. Party is read from the bulk file itself (2026: 'DEM '/'REP ' name prefix;
2018/2022: PartyName). Contest IDs for the 2026 primary (whose bulk file has no names) are looked up by name in
api_GetContestSearchList.json — metadata only. Writes verification/pass2.json."""
import json, csv, re, sys, gzip, os
from fractions import Fraction as F
sys.path.insert(0, 'scripts'); from config import RACES
R = 'raw/'
NAME, POP = {}, {}
with open(R + 'census/co-est2025-alldata.csv', encoding='latin-1') as fh:
    for r in csv.DictReader(fh):
        if r['SUMLEV'] == '050' and r['STATE'] == '05':
            NAME['05' + r['COUNTY']] = r['CTYNAME'][:-7] if r['CTYNAME'].endswith(' County') else r['CTYNAME']; POP['05' + r['COUNTY']] = int(r['POPESTIMATE2025'])
key = lambda s: re.sub('[^a-z]', '', s.lower().replace('saint', 'st'))
BYNAME = {key(n): f for f, n in NAME.items()}
_cache = {}
def bulk(el):
    if el not in _cache:
        fn = R + el + '/FullDataFile.json'
        _cache[el] = json.load(open(fn)) if os.path.exists(fn) else json.load(gzip.open(fn + '.gz', 'rt'))
    return _cache[el]
def pcls_new(ch):
    n = ch.get('Name', '')
    return 'D' if n.startswith('DEM ') else 'R' if n.startswith('REP ') else 'O'
def votes_new(ch): return ch['TotalVotes'] if 'TotalVotes' in ch else sum(v['Votes'] for v in ch.get('Votes', []))
def cid_by_name(el, name):
    m = json.load(open(R + el + '/api_GetContestSearchList.json'))['response']['contests']
    hits = [k for k, v in m.items() if v['contestName'].strip() == name]; assert len(hits) == 1; return hits[0]
def race_counties(el, name, primary=False):
    D = bulk(el); out = {f: {'D': 0, 'R': 0, 'O': 0, 'T': 0} for f in NAME}
    if 'ContestData' in D and D['ContestData'] and 'Locations' in D['ContestData'][0]:   # 2026 format
        if primary:
            cid = cid_by_name(el, name); cs = [c for c in D['ContestData'] if c['ContestID'] == cid]
        else:
            cs = [c for c in D['ContestData'] if (c.get('ContestName') or '').strip() == name]
        assert len(cs) == 1, (el, name); c = cs[0]
        for f, L in c['Locations'].items():
            for P in L['Locations'].values():
                for ch in P['Choices'] + P.get('WriteinChoices', []):
                    v = votes_new(ch); out[f]['T'] += v
                    if not primary: out[f][pcls_new(ch)] += v
        sw = sum(votes_new(ch) for ch in c['Choices'] + c.get('WriteinChoices', []))
    else:   # 2018/2022 format: one 'Counties' entry per precinct
        cs = [c for c in D['ContestData'] if c['ContestName'].strip() == name]; assert len(cs) == 1, (el, name); c = cs[0]
        for p in c['Counties']:
            f = BYNAME[key(p['CountyName'])]
            for ch in p['Candidates']:
                pn = ch['PartyName'] or ''; cl = 'D' if pn.startswith('Democratic') else 'R' if pn.startswith('Republican') else 'O'
                out[f]['T'] += ch['TotalVotes']
                if not primary: out[f][cl] += ch['TotalVotes']
        sw = sum(ch['TotalVotes'] for ch in c['Candidates'])
    return out, sw
def race_counties_api(el, name, primary=False):
    """2018/2022 only. The bulk file for these years is internally impossible in Conway (2018, 2022) and White (2022):
    its precinct rows add up to more votes than the bulk file's own ballots-cast figure. So for those years pass 2 reads the
    SOS results API county rows instead, with its own traversal: contest found by scanning every contest-results file,
    party taken from the BULK file's PartyName for the same candidate name (not from the API party table pass 1 uses)."""
    meta = json.load(open(R + el + '/api_GetContestSearchList.json'))['response']['contests']
    cid = next(k for k, v in meta.items() if v['contestName'].strip() == name)
    names = {k: v['name'] for k, v in meta[cid]['choices'].items()}
    pmap = {}
    for c in bulk(el)['ContestData']:
        if c['ContestName'].strip() == name:
            for ch in c['Candidates']: pn = ch['PartyName'] or ''; pmap[ch['Name']] = 'D' if pn.startswith('Democratic') else 'R' if pn.startswith('Republican') else 'O'
    import glob
    for fn in sorted(glob.glob(R + el + '/api_GetContestResults_*.json')):
        cs = json.load(open(fn))['response']['contests']
        if cid in cs: c = cs[cid]; break
    out = {f: {'D': 0, 'R': 0, 'O': 0, 'T': 0} for f in NAME}
    for f, L in c['locations'].items():
        for x in L['choices']:
            out[f]['T'] += x['totalVotes']
            if not primary: out[f][pmap[names[x['choiceID']]]] += x['totalVotes']
    return out, sum(x['totalVotes'] for x in c['choices'])
def ballots_api(el):
    t = json.load(open(R + el + '/api_GetTurnout.json'))['response']
    return {f: L['totalBallotsCast'] for f, L in t['locations'].items()}, t['totalBallotsCast']
def ballots(el):
    D = bulk(el)
    if 'TurnoutData' in D: return {f: L['TotalBallotsCast'] for f, L in D['TurnoutData']['Locations'].items()}, D['TurnoutData']['TotalBallotsCast']
    return {BYNAME[key(c['CountyName'])]: c['VotesCast'] for c in D['Turnout']['CountyTurnout']}, D['Turnout']['VotesCast']
def rhaz(x):  # exact round half away from zero for a Fraction
    s = -1 if x < 0 else 1; a = abs(x); n = a.numerator * 2 + a.denominator; return s * (n // (2 * a.denominator))
OUT = {'races': {}}
for rc in RACES:
    if rc['year'] == 2026:
        bal, swb = ballots(rc['gen']); g, swg = race_counties(rc['gen'], rc['contest'])
        pd_, _ = race_counties(rc['prim'], rc['pdem'], True); pr_, _ = race_counties(rc['prim'], rc['prep'], True)
    else:
        bal, swb = ballots_api(rc['gen']); g, swg = race_counties_api(rc['gen'], rc['contest'])
        pd_, _ = race_counties_api(rc['prim'], rc['pdem'], True); pr_, _ = race_counties_api(rc['prim'], rc['prep'], True)
    rows = []
    for f in NAME:
        x = dict(fips=f, county=NAME[f], population=POP[f], ballots=bal[f], dem=g[f]['D'], rep=g[f]['R'], other=g[f]['O'], race_total=g[f]['T'], prim_dem=pd_[f]['T'], prim_rep=pr_[f]['T'])
        x['_D'] = F(100 * x['prim_dem'], x['prim_dem'] + x['prim_rep']); x['_S'] = F(100 * x['dem'], x['ballots']); x['_gap'] = x['_S'] - x['_D']; rows.append(x)
    n = len(rows); assert n == 75
    xs = [r['_D'] / 100 for r in rows]; ys = [r['_gap'] for r in rows]; mx = sum(xs) / n; my = sum(ys) / n
    m = sum((a - mx) * (c - my) for a, c in zip(xs, ys)) / sum((a - mx) ** 2 for a in xs); b = my - m * mx
    ssr = 0; sst = sum((c - my) ** 2 for c in ys); sabs = 0
    tot = dict(dem=0, rep=0, other=0, race_total=0, ballots=0, prim_dem=0, prim_rep=0, removal_votes=0, removal_votes_uncapped=0); offp = F(0); resp = F(0)
    zer, cap, ovr = [], [], []
    def win(d, r, o):
        assert len({d, r, o}) == 3 or (d != r and max(d, r) > o), (d, r, o)
        return 'D' if d > r and d > o else 'R' if r > d and r > o else 'O'
    cD = dict(before=0, moved=0, removed=0); flips = []
    for r in rows:
        fit = m * r['_D'] / 100 + b; res = r['_gap'] - fit; ssr += res * res; sabs += abs(res)
        raw = res + b; z = raw < 0; pts = F(0) if z else raw; ex = pts * r['ballots'] / 100; vu = rhaz(ex); v = min(vu, r['dem'])
        r.update(D=r['_D'], S=r['_S'], gap=r['_gap'], fitted=fit, residual=res, removal_pts_raw=raw, zeroed=z, removal_pts=pts, removal_exact=ex,
                 removal_votes_uncapped=vu, capped=vu > r['dem'], removal_votes=v, offset_part=F(0) if z else b * r['ballots'] / 100, resid_part=F(0) if z else res * r['ballots'] / 100,
                 dem_after=r['dem'] - v, rep_after_moved=r['rep'] + v, total_after_removed=r['race_total'] - v, overvote=r['race_total'] > r['ballots'])
        r['winner_before'] = win(r['dem'], r['rep'], r['other']); r['winner_moved'] = win(r['dem_after'], r['rep_after_moved'], r['other']); r['winner_removed'] = win(r['dem_after'], r['rep'], r['other'])
        for k in tot: tot[k] += r[k]
        offp += r['offset_part']; resp += r['resid_part']
        if z: zer.append(r['county'])
        if r['capped']: cap.append(r['county'])
        if r['overvote']: ovr.append(r['county'])
        for k, w in (('before', 'winner_before'), ('moved', 'winner_moved'), ('removed', 'winner_removed')): cD[k] += r[w] == 'D'
        if r['winner_before'] == 'D' and r['winner_moved'] != 'D': flips.append(r['county'])
    d0, r0, o0, t0, v = tot['dem'], tot['rep'], tot['other'], tot['race_total'], tot['removal_votes']
    sw = dict(m=m, b=b, r2=1 - ssr / sst, avg_abs_resid=sabs / n, n=n, **tot, offset_part=offp, resid_part=resp, bulk_ballots=swb, bulk_total=swg,
              zeroed=sorted(zer), capped=sorted(cap), overvote=sorted(ovr),
              dem_after=d0 - v, rep_after_moved=r0 + v, total_after_removed=t0 - v, margin_before_votes=d0 - r0, margin_moved_votes=d0 - r0 - 2 * v, margin_removed_votes=d0 - v - r0,
              margin_before_pts=F(100 * (d0 - r0), t0), margin_moved_pts=F(100 * (d0 - r0 - 2 * v), t0), margin_removed_pts=F(100 * (d0 - v - r0), t0 - v),
              dem_pct_before=F(100 * d0, t0), rep_pct_before=F(100 * r0, t0), dem_pct_moved=F(100 * (d0 - v), t0), rep_pct_moved=F(100 * (r0 + v), t0),
              dem_pct_removed=F(100 * (d0 - v), t0 - v), rep_pct_removed=F(100 * r0, t0 - v),
              winner_before=win(d0, r0, o0), winner_moved=win(d0 - v, r0 + v, o0), winner_removed=win(d0 - v, r0, o0),
              counties_D_before=cD['before'], counties_D_moved=cD['moved'], counties_D_removed=cD['removed'], county_flips_moved=sorted(flips))
    rows.sort(key=lambda r: (-r['population'], r['county']))
    for i, r in enumerate(rows): r['pop_rank'] = i + 1
    ser = lambda v: float(v) if isinstance(v, F) else v
    OUT['races'][rc['key']] = dict(statewide={k: ser(v) for k, v in sw.items()}, counties=[{k: ser(v) for k, v in r.items() if not k.startswith('_')} for r in rows],
                                   exact={'m': str(m), 'b': str(b)})
    print(rc['key'], f"m={float(m):.4f} b={float(b):.4f} R2={float(sw['r2']):.4f} removed={v:,}")
json.dump(OUT, open('verification/pass2.json', 'w'), indent=1)
