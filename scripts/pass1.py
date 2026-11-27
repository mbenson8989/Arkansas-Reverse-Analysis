"""PASS 1 — Arkansas SOS results API county rows (api_GetContestResults_*.json, api_GetTurnout.json), pandas + numpy least squares.
Writes verification/pass1.json with every county and statewide figure for every race."""
import json, numpy as np, pandas as pd, sys
sys.path.insert(0, 'scripts'); from config import RACES, CTYPES
R = 'raw/'
cen = pd.read_csv(R + 'census/co-est2025-alldata.csv', encoding='latin-1', dtype=str)
cen = cen[(cen.SUMLEV == '050') & (cen.STATE == '05')]
NAME = {'05' + r.COUNTY: r.CTYNAME.replace(' County', '') for r in cen.itertuples()}
POP = {'05' + r.COUNTY: int(r.POPESTIMATE2025) for r in cen.itertuples()}
assert len(NAME) == 75
def party_of(el, pid, cname):
    P = json.load(open(R + el + '/api_GetElectionInfo.json'))['response']['parties']
    n = (P.get(str(pid), {}) or {}).get('partyName', '') if pid is not None else ''
    if n.startswith('Democratic'): return 'D'
    if n.startswith('Republican'): return 'R'
    return 'O'
def contest(el, name):
    meta = json.load(open(R + el + '/api_GetContestSearchList.json'))['response']['contests']
    ids = [k for k, v in meta.items() if v['contestName'].strip() == name]; assert len(ids) == 1, (el, name, ids)
    cid = ids[0]
    for ct in CTYPES[el]:
        r = json.load(open(R + el + f'/api_GetContestResults_{ct}.json'))
        if cid in r['response']['contests']:
            c = r['response']['contests'][cid]; ch = meta[cid]['choices']
            return c, {k: (v['name'], party_of(el, v['partyID'], v['name'])) for k, v in ch.items()}, r
    raise KeyError(name)
def county_party(el, name):
    c, ch, _ = contest(el, name); out = {}
    for f, L in c['locations'].items():
        d = {'D': 0, 'R': 0, 'O': 0, 'T': L['totalVotes']}
        for x in L['choices'] + L.get('writeinChoices', []):
            d[ch.get(x['choiceID'], ('', 'O'))[1]] += x['totalVotes']
        out[f] = d
    sw = {'D': 0, 'R': 0, 'O': 0, 'T': c['totalVotes']}
    for x in c['choices'] + c.get('writeInChoices', []): sw[ch.get(x['choiceID'], ('', 'O'))[1]] += x['totalVotes']
    names = {p: [n for n, q in ch.values() if q == p] for p in 'DR'}
    return out, sw, names
def rhaz(x): return int(np.sign(x) * np.floor(abs(x) + 0.5))
OUT = {'races': {}}
for rc in RACES:
    t = json.load(open(R + rc['gen'] + '/api_GetTurnout.json'))
    bal = {f: L['totalBallotsCast'] for f, L in t['response']['locations'].items()}
    g, gsw, names = county_party(rc['gen'], rc['contest'])
    pdm, pdsw, _ = county_party(rc['prim'], rc['pdem']); prp, prsw, _ = county_party(rc['prim'], rc['prep'])
    df = pd.DataFrame({'fips': sorted(NAME)}); df['county'] = df.fips.map(NAME); df['population'] = df.fips.map(POP)
    df['ballots'] = df.fips.map(bal); df['dem'] = df.fips.map(lambda f: g[f]['D']); df['rep'] = df.fips.map(lambda f: g[f]['R'])
    df['other'] = df.fips.map(lambda f: g[f]['O']); df['race_total'] = df.fips.map(lambda f: g[f]['T'])
    df['prim_dem'] = df.fips.map(lambda f: pdm[f]['T']); df['prim_rep'] = df.fips.map(lambda f: prp[f]['T'])
    assert df.notna().all().all() and len(df) == 75
    df['D'] = 100 * df.prim_dem / (df.prim_dem + df.prim_rep)
    df['S'] = 100 * df.dem / df.ballots
    df['gap'] = df.S - df.D
    X = np.column_stack([df.D / 100, np.ones(75)]); (m, b), *_ = np.linalg.lstsq(X, df.gap.values, rcond=None)
    df['fitted'] = m * df.D / 100 + b; df['residual'] = df.gap - df.fitted
    r2 = 1 - (df.residual ** 2).sum() / ((df.gap - df.gap.mean()) ** 2).sum()
    df['removal_pts_raw'] = df.residual + b
    df['zeroed'] = df.removal_pts_raw < 0
    df['removal_pts'] = df.removal_pts_raw.clip(lower=0)
    df['removal_exact'] = df.removal_pts / 100 * df.ballots
    df['removal_votes_uncapped'] = df.removal_exact.map(rhaz)
    df['capped'] = df.removal_votes_uncapped > df.dem
    df['removal_votes'] = np.minimum(df.removal_votes_uncapped, df.dem)
    df['offset_part'] = np.where(df.zeroed, 0, b * df.ballots / 100); df['resid_part'] = np.where(df.zeroed, 0, df.residual * df.ballots / 100)
    df['dem_after'] = df.dem - df.removal_votes; df['rep_after_moved'] = df.rep + df.removal_votes; df['total_after_removed'] = df.race_total - df.removal_votes
    def win(d, r, o): return 'D' if d > max(r, o) else ('R' if r > max(d, o) else 'O')  # 'O' if other leads; ties not present (checked)
    df['winner_before'] = [win(a, c, e) for a, c, e in zip(df.dem, df.rep, df.other)]
    df['winner_moved'] = [win(a, c, e) for a, c, e in zip(df.dem_after, df.rep_after_moved, df.other)]
    df['winner_removed'] = [win(a, c, e) for a, c, e in zip(df.dem_after, df.rep, df.other)]
    df['overvote'] = df.race_total > df.ballots
    T = lambda k: int(df[k].sum())
    sw = dict(m=float(m), b=float(b), r2=float(r2), avg_abs_resid=float(df.residual.abs().mean()), n=75,
              dem=T('dem'), rep=T('rep'), other=T('other'), race_total=T('race_total'), ballots=T('ballots'), prim_dem=T('prim_dem'), prim_rep=T('prim_rep'),
              sos_dem=gsw['D'], sos_rep=gsw['R'], sos_other=gsw['O'], sos_total=gsw['T'], sos_prim_dem=pdsw['T'], sos_prim_rep=prsw['T'],
              sos_ballots=t['response']['totalBallotsCast'], removal_votes=T('removal_votes'), removal_uncapped=T('removal_votes_uncapped'),
              offset_part=float(df.offset_part.sum()), resid_part=float(df.resid_part.sum()),
              zeroed=sorted(df.county[df.zeroed]), capped=sorted(df.county[df.capped]), overvote=sorted(df.county[df.overvote]),
              dem_name=names['D'], rep_name=names['R'], version=t['versionID'], last_updated=t['lastUpdated'], is_official_flag=t['isOfficial'])
    d0, r0, o0, t0 = sw['dem'], sw['rep'], sw['other'], sw['race_total']; v = sw['removal_votes']
    sw.update(dem_after=d0 - v, rep_after_moved=r0 + v, total_after_removed=t0 - v,
              margin_before_votes=d0 - r0, margin_moved_votes=d0 - v - r0 - v, margin_removed_votes=d0 - v - r0,
              margin_before_pts=100 * (d0 - r0) / t0, margin_moved_pts=100 * (d0 - r0 - 2 * v) / t0, margin_removed_pts=100 * (d0 - v - r0) / (t0 - v),
              dem_pct_before=100 * d0 / t0, rep_pct_before=100 * r0 / t0, dem_pct_moved=100 * (d0 - v) / t0, rep_pct_moved=100 * (r0 + v) / t0,
              dem_pct_removed=100 * (d0 - v) / (t0 - v), rep_pct_removed=100 * r0 / (t0 - v),
              winner_before=win(d0, r0, o0), winner_moved=win(d0 - v, r0 + v, o0), winner_removed=win(d0 - v, r0, o0),
              counties_D_before=int((df.winner_before == 'D').sum()), counties_D_moved=int((df.winner_moved == 'D').sum()), counties_D_removed=int((df.winner_removed == 'D').sum()),
              county_flips_moved=sorted(df.county[(df.winner_before == 'D') & (df.winner_moved != 'D')]))
    df = df.sort_values(['population', 'county'], ascending=[False, True]).reset_index(drop=True); df.insert(0, 'pop_rank', range(1, 76))
    OUT['races'][rc['key']] = dict(statewide=sw, counties=json.loads(df.to_json(orient='records')))
    print(rc['key'], f"m={m:.4f} b={b:.4f} R2={r2:.4f} removed={v:,} winner {sw['winner_before']}->{sw['winner_moved']} (removed-only {sw['winner_removed']})")
json.dump(OUT, open('verification/pass1.json', 'w'), indent=1)
