"""Build CSVs and charts from verification/pass1.json. Every number written here is later re-checked against pass 2 (scripts/check_outputs.py)."""
import json, csv, os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
A = json.load(open('verification/pass1.json'))['races']
os.makedirs('data/historical', exist_ok=True); os.makedirs('graphics', exist_ok=True)
SLUG = {'gov_2026': 'governor', 'sen_2026': 'us_senate', 'sos_2026': 'secretary_of_state', 'gov_2022': 'governor_2022', 'sen_2022': 'us_senate_2022', 'gov_2018': 'governor_2018'}
LBL = {'gov_2026': 'Governor', 'sen_2026': 'U.S. Senate', 'sos_2026': 'Secretary of State', 'gov_2022': 'Governor 2022', 'sen_2022': 'U.S. Senate 2022', 'gov_2018': 'Governor 2018'}
COLS = [('pop_rank', 'Pop rank'), ('county', 'County'), ('population', 'Population (Census V2025)'), ('ballots', 'Ballots cast (SOS)'),
        ('prim_dem', 'Dem primary votes (stand-in input)'), ('prim_rep', 'Rep primary votes (stand-in input)'),
        ('D', 'D: Dem primary share % (STAND-IN, not registration)'), ('dem', 'Dem votes'), ('rep', 'Rep votes'), ('other', 'Other votes'), ('race_total', 'All votes in race'),
        ('S', 'S: Dem share of ballots %'), ('gap', 'Gap S - D, pts'), ('fitted', 'Arkansas line expected gap, pts'), ('residual', 'Residual from line, pts'),
        ('b', 'Arkansas offset, pts'), ('removal_pts_raw', 'Residual + offset, pts (before zeroing)'), ('zeroed', 'Zeroed (negative)'), ('removal_pts', 'Removal, pts'),
        ('removal_exact', 'Removal votes (exact)'), ('removal_votes', 'Removal votes (rounded) = injected votes'), ('offset_part', 'Removal from offset, votes'),
        ('resid_part', 'Removal from county gap, votes'), ('dem_after', 'Dem votes, injection removed'), ('rep_after_moved', 'Rep votes, injection moved to Rep'),
        ('total_after_removed', 'All race votes, remove-only'), ('winner_before', 'County winner (actual)'), ('winner_moved', 'County winner, injection moved'),
        ('winner_removed', 'County winner, remove-only'), ('overvote', 'Over-ballot (race votes > ballots)')]
def fmt(v):
    if isinstance(v, bool): return 'Yes' if v else 'No'
    if isinstance(v, float): return f'{v:.6f}'
    return v
manifest = {}
for k, R in A.items():
    s = R['statewide']; rows = R['counties']
    path = (f'data/AR_{SLUG[k]}_2026_full_reversal_master_75_counties.csv' if k.endswith('2026') else f'data/historical/AR_{SLUG[k]}_full_reversal_75_counties.csv')
    with open(path, 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow([h for _, h in COLS])
        for r in rows: w.writerow([fmt(s['b'] if c == 'b' else r[c]) for c, _ in COLS])
    manifest[k] = dict(csv=path)
    if k.endswith('2026'):
        top = sorted(rows, key=lambda r: (-r['removal_votes'], r['county']))[:10]
        tp = f'data/AR_{SLUG[k]}_2026_top10_injected.csv'
        with open(tp, 'w', newline='') as fh:
            w = csv.writer(fh); w.writerow(['Rank', 'County', 'Population (Census V2025)', 'Ballots cast', f"{s['dem_name'][0]} (D) votes", f"{s['rep_name'][0]} (R) votes", 'Removal, pts', 'Injected votes (removal)', 'Dem votes, injection removed', 'Rep votes, injection moved', 'County winner actual', 'County winner, injection moved'])
            for i, r in enumerate(top): w.writerow([i + 1, r['county'], r['population'], r['ballots'], r['dem'], r['rep'], f"{r['removal_pts']:.6f}", r['removal_votes'], r['dem_after'], r['rep_after_moved'], r['winner_before'], r['winner_moved']])
        manifest[k]['top10_csv'] = tp; manifest[k]['top10'] = [(r['county'], r['removal_votes']) for r in top]; manifest[k]['top10_sum'] = sum(r['removal_votes'] for r in top)
# statewide summary
SW = [('race', 'Race'), ('year', 'Year'), ('dem_name', 'Democrat'), ('rep_name', 'Republican'), ('m', 'Multiplier m'), ('b', 'Offset b (Arkansas constant for the race)'), ('r2', 'R-squared'), ('avg_abs_resid', 'Avg abs residual, pts'),
      ('dem', 'Dem votes'), ('rep', 'Rep votes'), ('other', 'Other votes'), ('race_total', 'All votes in race'), ('ballots', 'Ballots cast'), ('removal_votes', 'Injected votes removed (sum of 75 counties)'),
      ('offset_part', 'From offset, votes'), ('resid_part', 'From county gaps, votes'), ('dem_after', 'Dem votes, injection removed'), ('rep_after_moved', 'Rep votes, injection moved'),
      ('dem_pct_before', 'Dem % of race actual'), ('rep_pct_before', 'Rep % of race actual'), ('dem_pct_moved', 'Dem % injection moved'), ('rep_pct_moved', 'Rep % injection moved'),
      ('dem_pct_removed', 'Dem % remove-only'), ('rep_pct_removed', 'Rep % remove-only'), ('margin_before_pts', 'Margin D-R pts actual'), ('margin_moved_pts', 'Margin D-R pts moved'), ('margin_removed_pts', 'Margin D-R pts remove-only'),
      ('margin_before_votes', 'Margin D-R votes actual'), ('margin_moved_votes', 'Margin D-R votes moved'), ('margin_removed_votes', 'Margin D-R votes remove-only'),
      ('winner_before', 'Statewide winner actual'), ('winner_moved', 'Winner moved'), ('winner_removed', 'Winner remove-only'), ('counties_D_before', 'Counties won by D actual'), ('counties_D_moved', 'Counties won by D moved'), ('counties_D_removed', 'Counties won by D remove-only'),
      ('zeroed', 'Zeroed counties'), ('overvote', 'Over-ballot counties')]
with open('data/AR_statewide_summary.csv', 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow([h for _, h in SW])
    for k, R in A.items():
        s = dict(R['statewide'], race=LBL[k].replace(' 2022', '').replace(' 2018', ''), year=int(k[-4:]))
        w.writerow([('; '.join(s[c]) if isinstance(s[c], list) else fmt(s[c])) for c, _ in SW])
# ---------- charts ----------
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 15})
LABEL = 'when you remove the injection equation / share injection, this is what happens'
BLUE, RED, GREY, INK = '#1f4e9c', '#c0272d', '#8a8a8a', '#111111'
th = FuncFormatter(lambda x, p: f'{int(x):,}')
charts = []
for i, k in enumerate(['gov_2026', 'sen_2026', 'sos_2026'], 1):
    s = A[k]['statewide']
    fig, ax = plt.subplots(figsize=(9, 11), dpi=150)
    fig.patch.set_facecolor('white')
    fig.text(0.5, 0.965, f'Arkansas {LBL[k]} 2026*', ha='center', fontsize=30, weight='bold', color=INK)
    fig.text(0.5, 0.925, LABEL, ha='center', fontsize=15.5, style='italic', color=INK, wrap=True)
    x = [0, 1, 3, 4]; vals = [s['dem'], s['rep'], s['dem_after'], s['rep_after_moved']]; cols = [BLUE, RED, BLUE, RED]
    bars = ax.bar(x, vals, color=cols, width=0.85)
    for xx, v in zip(x, vals): ax.text(xx, v + max(vals) * 0.015, f'{v:,}', ha='center', fontsize=19, weight='bold')
    ax.set_xticks(x); ln = lambda n: n.replace('DEM ', '').replace('REP ', '').split()[-1]
    ax.set_xticklabels([f"{ln(s['dem_name'][0])}\n(D)", f"{ln(s['rep_name'][0])}\n(R)"] * 2, fontsize=17)
    ax.text(0.5, -0.17, 'AS REPORTED', transform=ax.get_xaxis_transform(), ha='center', fontsize=17, weight='bold')
    ax.text(3.5, -0.17, 'INJECTION REMOVED', transform=ax.get_xaxis_transform(), ha='center', fontsize=17, weight='bold')
    ax.yaxis.set_major_formatter(th); ax.set_ylim(0, max(vals) * 1.12); [ax.spines[sp].set_visible(False) for sp in ('top', 'right')]
    ax.set_title(f"{s['removal_votes']:,} votes removed from the Democrat (75 counties summed)\n"
                 f"Margin: R +{-s['margin_before_pts']:.2f} pts  →  R +{-s['margin_moved_pts']:.2f} pts\n"
                 f"Winner: {'Republican both ways (no flip)' if s['winner_before']==s['winner_moved'] else 'FLIPS'}", fontsize=15, pad=14)
    fig.text(0.5, 0.025, f"*2026 UNOFFICIAL (not yet certified statewide). Source: Arkansas Secretary of State results feed {s['version']}.\n"
             f"Line: S − D = {s['m']:.4f}·(D/100) + {s['b']:.4f}; D = Democratic primary share (stand-in, NOT registration).\n"
             "Removed votes are moved to the Republican. Hypothesis analysis, not proof.", ha='center', fontsize=10.5, color='#333')
    plt.subplots_adjust(top=0.78, bottom=0.21, left=0.14, right=0.97)
    fn = f'graphics/{i}_AR_{SLUG[k]}_injection_removed.png'; fig.savefig(fn); plt.close(fig)
    charts.append(dict(file=fn, race=k, values={'dem': s['dem'], 'rep': s['rep'], 'dem_after': s['dem_after'], 'rep_after_moved': s['rep_after_moved'], 'removal_votes': s['removal_votes'],
                                                 'margin_before_pts': round(s['margin_before_pts'], 2), 'margin_moved_pts': round(s['margin_moved_pts'], 2), 'm': round(s['m'], 4), 'b': round(s['b'], 4)}))
# statewide total, one bar per race
ks = ['gov_2026', 'sen_2026', 'sos_2026']; vals = [A[k]['statewide']['removal_votes'] for k in ks]
fig, ax = plt.subplots(figsize=(9, 10), dpi=150)
fig.text(0.5, 0.95, 'Arkansas 2026*: injected votes\nremoved, by race', ha='center', va='top', fontsize=24, weight='bold')
fig.text(0.5, 0.855, 'One bar per race. Same voters — never add these together.', ha='center', fontsize=15, style='italic')
ax.bar(range(3), vals, color=['#1f4e9c', '#2f6fd1', '#5a8de0'], width=0.7)
for j, v in enumerate(vals): ax.text(j, v + max(vals) * 0.015, f'{v:,}', ha='center', fontsize=21, weight='bold')
ax.set_xticks(range(3)); ax.set_xticklabels([LBL[k] for k in ks], fontsize=16); ax.yaxis.set_major_formatter(th); ax.set_ylim(0, max(vals) * 1.15)
[ax.spines[sp].set_visible(False) for sp in ('top', 'right')]
fig.text(0.5, 0.03, '*2026 UNOFFICIAL. Removal = residual + Arkansas offset, per county, summed over 75 counties.\nD = Democratic primary share (stand-in, NOT registration). Hypothesis analysis, not proof.', ha='center', fontsize=11, color='#333')
plt.subplots_adjust(top=0.82, bottom=0.14, left=0.15, right=0.97)
fn = 'graphics/4_AR_injected_votes_by_race.png'; fig.savefig(fn); plt.close(fig)
charts.append(dict(file=fn, race='all', values={k: A[k]['statewide']['removal_votes'] for k in ks}))
# top-10 per race
for i, k in enumerate(ks, 5):
    top = manifest[k]['top10']
    fig, ax = plt.subplots(figsize=(9, 11), dpi=150)
    fig.text(0.5, 0.955, f'{LBL[k]} 2026*: top 10 counties', ha='center', fontsize=26, weight='bold')
    fig.text(0.5, 0.918, f"Injected votes removed — top 10 total {manifest[k]['top10_sum']:,}", ha='center', fontsize=16, style='italic')
    names = [c for c, _ in top][::-1]; v = [n for _, n in top][::-1]
    ax.barh(names, v, color=BLUE)
    for y, n in enumerate(v): ax.text(n + max(v) * 0.01, y, f'{n:,}', va='center', fontsize=16, weight='bold')
    ax.tick_params(axis='y', labelsize=17); ax.xaxis.set_major_formatter(th); ax.locator_params(axis='x', nbins=4); ax.set_xlim(0, max(v) * 1.2); [ax.spines[sp].set_visible(False) for sp in ('top', 'right')]
    fig.text(0.5, 0.025, '*2026 UNOFFICIAL. Arkansas Secretary of State. D = Democratic primary share (stand-in, NOT registration).\nHypothesis analysis, not proof.', ha='center', fontsize=10.5, color='#333')
    plt.subplots_adjust(top=0.88, bottom=0.1, left=0.25, right=0.96)
    fn = f'graphics/{i}_AR_{SLUG[k]}_top10_counties.png'; fig.savefig(fn); plt.close(fig)
    charts.append(dict(file=fn, race=k, values=dict(top)))
# historical pattern: Governor lines 2018, 2022, 2026 and Senate 2022, 2026
fig, ax = plt.subplots(figsize=(10, 9), dpi=150)
st = {'gov_2018': ('#999999', 'o'), 'gov_2022': ('#e08a1e', 's'), 'gov_2026': ('#1f4e9c', 'D')}
for k, (c, mk) in st.items():
    rows = A[k]['counties']; s = A[k]['statewide']
    ax.scatter([r['D'] for r in rows], [r['gap'] for r in rows], s=22, color=c, marker=mk, alpha=0.6)
    xs = [0, 100]; ax.plot(xs, [s['m'] * x / 100 + s['b'] for x in xs], color=c, lw=3, label=f"{LBL[k] if k!='gov_2026' else 'Governor 2026*'}: S−D = {s['m']:.2f}·(D/100) + {s['b']:.2f}  (R² {s['r2']:.2f})")
ax.axhline(0, color='k', lw=0.8); ax.set_xlim(0, 100); ax.set_xlabel('D = Democratic primary share, % (stand-in, NOT registration)', fontsize=14); ax.set_ylabel('Gap S − D, points', fontsize=14)
ax.legend(fontsize=11.5, loc='upper right'); [ax.spines[sp].set_visible(False) for sp in ('top', 'right')]
ax.set_title('Same equation, three Governor cycles (hypothesis)', fontsize=20, weight='bold', pad=12)
fig.text(0.5, 0.015, '*2026 UNOFFICIAL. 2018 and 2022 official. Arkansas Secretary of State. 75 counties each.', ha='center', fontsize=10.5, color='#333')
plt.subplots_adjust(top=0.92, bottom=0.11, left=0.1, right=0.97)
fn = 'graphics/8_AR_historical_pattern_governor.png'; fig.savefig(fn); plt.close(fig)
charts.append(dict(file=fn, race='hist', values={k: {'m': round(A[k]['statewide']['m'], 2), 'b': round(A[k]['statewide']['b'], 2), 'r2': round(A[k]['statewide']['r2'], 2)} for k in st}))
json.dump(dict(outputs=manifest, charts=charts), open('verification/output_manifest.json', 'w'), indent=1)
print('built', len(charts), 'charts')
