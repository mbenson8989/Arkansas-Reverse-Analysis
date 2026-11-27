"""Compare pass 1 and pass 2 figure by figure. Integers/strings/booleans must be equal; decimals must agree to 6 places
(|a-b| < 5e-7 after both are rounded to 6 dp). Writes verification/compare.json."""
import json, sys
A = json.load(open('verification/pass1.json'))['races']; B = json.load(open('verification/pass2.json'))['races']
FIELDS = ['pop_rank','county','population','ballots','dem','rep','other','race_total','prim_dem','prim_rep','D','S','gap','fitted','residual','removal_pts_raw','zeroed',
          'removal_pts','removal_exact','removal_votes_uncapped','capped','removal_votes','offset_part','resid_part','dem_after','rep_after_moved','total_after_removed',
          'winner_before','winner_moved','winner_removed','overvote']
SWF = ['m','b','r2','avg_abs_resid','n','dem','rep','other','race_total','ballots','prim_dem','prim_rep','removal_votes','offset_part','resid_part','zeroed','capped','overvote',
       'dem_after','rep_after_moved','total_after_removed','margin_before_votes','margin_moved_votes','margin_removed_votes','margin_before_pts','margin_moved_pts','margin_removed_pts',
       'dem_pct_before','rep_pct_before','dem_pct_moved','rep_pct_moved','dem_pct_removed','rep_pct_removed','winner_before','winner_moved','winner_removed',
       'counties_D_before','counties_D_moved','counties_D_removed','county_flips_moved']
def eq(a, b):
    if isinstance(a, float) or isinstance(b, float): return abs(round(a, 6) - round(b, 6)) < 5e-7
    return a == b
res = {}; tot_n = tot_bad = 0
for k in A:
    n = 0; bad = []
    ca = {r['fips']: r for r in A[k]['counties']}; cb = {r['fips']: r for r in B[k]['counties']}
    assert set(ca) == set(cb) and len(ca) == 75
    for f in ca:
        for x in FIELDS:
            n += 1
            if not eq(ca[f][x], cb[f][x]): bad.append((ca[f]['county'], x, ca[f][x], cb[f][x]))
    for x in SWF:
        n += 1
        if not eq(A[k]['statewide'][x], B[k]['statewide'][x]): bad.append(('STATEWIDE', x, A[k]['statewide'][x], B[k]['statewide'][x]))
    # pass-1 county sums must equal the SOS statewide rows; pass-2 county sums must equal the bulk file's statewide rows
    s = A[k]['statewide']; s2 = B[k]['statewide']
    for x, y in [('dem','sos_dem'),('rep','sos_rep'),('other','sos_other'),('race_total','sos_total'),('ballots','sos_ballots'),('prim_dem','sos_prim_dem'),('prim_rep','sos_prim_rep')]:
        n += 1
        if s[x] != s[y]: bad.append(('SOS_STATEWIDE_P1', x, s[x], s[y]))
    for x, y in [('ballots','bulk_ballots'),('race_total','bulk_total')]:
        n += 1
        if s2[x] != s2[y]: bad.append(('BULK_STATEWIDE_P2', x, s2[x], s2[y]))
    res[k] = dict(figures=n, mismatches=len(bad), detail=bad); tot_n += n; tot_bad += len(bad)
    print(k, n, 'figures', len(bad), 'mismatches')
res['_total'] = dict(figures=tot_n, mismatches=tot_bad)
json.dump(res, open('verification/compare.json', 'w'), indent=1)
print('TOTAL', tot_n, tot_bad)
