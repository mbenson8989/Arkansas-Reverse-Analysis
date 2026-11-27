"""Data-quality flags: (1) bulk FullDataFile vs results-API county rows for every race input, every year;
(2) White County 2022 against its certified results as printed in a third source (raw/reference); (3) Texas-style over-ballot check."""
import json, re, sys
sys.path.insert(0, 'scripts'); import pass2 as P2  # reuse parsers only for the bulk side (runs pass2 once; harmless)
A = json.load(open('verification/pass1.json'))['races']
out = {'bulk_vs_api': [], 'overballot': {}, 'white_2022_certified': {}}
for rc in P2.RACES:
    g, _ = P2.race_counties(rc['gen'], rc['contest']); pdm, _ = P2.race_counties(rc['prim'], rc['pdem'], True); prp, _ = P2.race_counties(rc['prim'], rc['prep'], True)
    bal, _ = P2.ballots(rc['gen'])
    for r in A[rc['key']]['counties']:
        f = r['fips']
        for k, bv in [('dem', g[f]['D']), ('rep', g[f]['R']), ('other', g[f]['O']), ('race_total', g[f]['T']), ('prim_dem', pdm[f]['T']), ('prim_rep', prp[f]['T']), ('ballots', bal[f])]:
            if r[k] != bv: out['bulk_vs_api'].append(dict(race=rc['key'], county=r['county'], field=k, api=r[k], bulk=bv, bulk_votes_exceed_bulk_ballots=g[f]['T'] > bal[f]))
    out['overballot'][rc['key']] = [dict(county=r['county'], race_total=r['race_total'], ballots=r['ballots'], excess=r['race_total'] - r['ballots']) for r in A[rc['key']]['counties'] if r['race_total'] > r['ballots']]
txt = open('raw/reference/whitecountycitizen_2022_official_general_results.txt').read()
def grab(cand): m = re.search(re.escape(cand) + r'[^\n0-9]*([\d,]+)', txt); return int(m.group(1).replace(',', '')) if m else None
w = next(r for r in A['gov_2022']['counties'] if r['county'] == 'White')
out['white_2022_certified'] = dict(certified_dem=grab('Chris Jones'), certified_rep=grab('Sarah Huckabee Sanders'), api_dem=w['dem'], api_rep=w['rep'],
                                   bulk_dem=next(x['bulk'] for x in out['bulk_vs_api'] if x['race'] == 'gov_2022' and x['county'] == 'White' and x['field'] == 'dem'))
json.dump(out, open('verification/data_quality.json', 'w'), indent=1)
print(len(out['bulk_vs_api']), 'bulk/API differences; counties:', sorted({(x['race'], x['county']) for x in out['bulk_vs_api']}))
print('overballot', {k: [(x['county'], x['excess']) for x in v] for k, v in out['overballot'].items()}); print(out['white_2022_certified'])
