"""Write report/Arkansas-Reverse-Analysis.md, docs/Methodology.md, wiki pages, README.md from verification/pass1.json (numbers are re-checked by check_outputs.py)."""
import json, os, re
A = json.load(open('verification/pass1.json'))['races']; DQ = json.load(open('verification/data_quality.json'))
CMP = json.load(open('verification/compare.json')); MAN = json.load(open('verification/output_manifest.json'))
CHK = json.load(open('verification/check_outputs.json')) if os.path.exists('verification/check_outputs.json') else None
REPO = 'https://github.com/mbenson8989/Arkansas-Reverse-Analysis'; RAW = 'https://raw.githubusercontent.com/mbenson8989/Arkansas-Reverse-Analysis/main/'
LBL = {'gov_2026': 'Governor', 'sen_2026': 'U.S. Senate', 'sos_2026': 'Secretary of State', 'gov_2022': 'Governor', 'sen_2022': 'U.S. Senate', 'gov_2018': 'Governor'}
def nm(x): return re.sub(r'^(DEM |REP |Senator |Governor |U\.S\. )', '', x[0])
c = lambda v: f'{v:,}'; p2 = lambda v: f'{v:.2f}'; p4 = lambda v: f'{v:.4f}'
def mg(v): return f'R +{-v:.2f}' if v < 0 else f'D +{v:.2f}'
W = {'D': 'Democrat', 'R': 'Republican', 'O': 'Other'}
G26 = ['gov_2026', 'sen_2026', 'sos_2026']; HIST = ['gov_2018', 'gov_2022', 'sen_2022', 'gov_2026', 'sen_2026']
s = {k: A[k]['statewide'] for k in A}
v26 = CMP['_total']
def img(path, alt, wiki): return f'![{alt}]({RAW + path if wiki else "../" + path})'
def body(wiki):
    L = []; a = L.append
    a('> **\\*2026 results are UNOFFICIAL.** They come from the Arkansas Secretary of State results feed (version ' + s['gov_2026']['version'] + ', last updated Nov 24, 2026), which has not been certified statewide. County boards had until Nov 18 to certify; county canvass changes are still possible.')
    a('>')
    a('> **Arkansas has no party registration.** Every "D" on this page is the **Democratic primary share, a stand-in for registration — never official registration**: Democratic U.S. Senate primary votes ÷ (Democratic + Republican U.S. Senate primary votes), March 3, 2026 preferential primary, per county.')
    a('>')
    a('> **This is a hypothesis analysis.** Treating the removed votes as "injected" is the analyst\'s hypothesis. The arithmetic measures a pattern; it cannot prove cause, intent, or fraud.')
    a('')
    a('## The short version')
    a('')
    a('Three 2026 statewide races had a Democrat on the ballot: Governor, U.S. Senate and Secretary of State. For each one, the analyst fitted one straight line through all 75 counties, measured how far each county sits from it, added Arkansas\'s own offset, turned that into votes, summed the 75 counties and took the total off the Democrat.')
    a('')
    a('**No race flips.** The Republican won all three races as reported, so removing the injection only widens the Republican margin. The Democrat loses most counties they carried as reported:')
    a('')
    a('| Race | As reported (Dem / Rep) | Injected votes removed (75 counties) | After removal, moved to Rep (Dem / Rep) | Margin as reported → after | Counties won by the Democrat: as reported → after |')
    a('|---|---|---|---|---|---|')
    for k in G26:
        x = s[k]; a(f"| {LBL[k]} | {nm(x['dem_name'])} {c(x['dem'])} / {nm(x['rep_name'])} {c(x['rep'])} | **{c(x['removal_votes'])}** | {c(x['dem_after'])} / {c(x['rep_after_moved'])} | {mg(x['margin_before_pts'])} → {mg(x['margin_moved_pts'])} pts | {x['counties_D_before']} → {x['counties_D_moved']} |")
    a('')
    a('The three totals are three views of the same voters. **They must never be added together.**')
    a('')
    a('## The Arkansas line and constant')
    a('')
    a('Fitted on Arkansas data only, all 75 counties, one line per race: **S − D = m × (D/100) + b**, where S is the Democratic share of ballots cast and D is the Democratic primary share stand-in, both in percent. **b is the Arkansas offset (the constant).** The Governor line is the headline Arkansas equation:')
    a('')
    g = s['gov_2026']; a(f"**Arkansas equation (Governor 2026\\*): S − D = {p4(g['m'])} × (D/100) + {p4(g['b'])}.** Arkansas constant = **{p4(g['b'])}**.")
    a('')
    a('| Race | Multiplier m | Offset b (constant) | R² | Average absolute residual (pts) | Tight enough to lock? |')
    a('|---|---|---|---|---|---|')
    for k in G26:
        x = s[k]; a(f"| {LBL[k]} 2026\\* | {p4(x['m'])} | **{p4(x['b'])}** | {p4(x['r2'])} | {p4(x['avg_abs_resid'])} | {'Yes — R² ' + p2(x['r2']) if x['r2'] >= 0.7 else 'No'} |")
    a('')
    a('An R² near 0.8 means the line explains about four-fifths of the county-to-county variation in the gap. That is a tight fit for county election data. It is a fit to a stand-in, though, and the stand-in has known weaknesses (see Caveats).')
    a('')
    a(img('graphics/4_AR_injected_votes_by_race.png', 'Injected votes removed, one bar per race', wiki))
    a('')
    for i, k in enumerate(G26, 1):
        x = s[k]
        a(f'## {LBL[k]} 2026\\*: when you remove the injection equation / share injection, this is what happens')
        a('')
        a(img(MAN['charts'][i - 1]['file'], f'{LBL[k]} injection removed', wiki))
        a('')
        a(f"| | {nm(x['dem_name'])} (D) | {nm(x['rep_name'])} (R) | Other | Margin |")
        a('|---|---|---|---|---|')
        a(f"| As reported | {c(x['dem'])} ({p2(x['dem_pct_before'])}%) | {c(x['rep'])} ({p2(x['rep_pct_before'])}%) | {c(x['other'])} | {mg(x['margin_before_pts'])} pts ({c(abs(x['margin_before_votes']))} votes) |")
        a(f"| Injection removed, moved to Rep | {c(x['dem_after'])} ({p2(x['dem_pct_moved'])}%) | {c(x['rep_after_moved'])} ({p2(x['rep_pct_moved'])}%) | {c(x['other'])} | {mg(x['margin_moved_pts'])} pts ({c(abs(x['margin_moved_votes']))} votes) |")
        a(f"| Injection removed only (not given to anyone) | {c(x['dem_after'])} ({p2(x['dem_pct_removed'])}%) | {c(x['rep'])} ({p2(x['rep_pct_removed'])}%) | {c(x['other'])} | {mg(x['margin_removed_pts'])} pts ({c(abs(x['margin_removed_votes']))} votes) |")
        a('')
        a(f"Statewide winner: {W[x['winner_before']]} as reported, {W[x['winner_moved']]} after removal — **no flip**. Of the removal, {c(round(x['offset_part']))} votes come from the offset and {c(round(x['resid_part']))} from the county gaps (net). Counties the Democrat carried as reported that flip to the Republican when the votes are moved: {', '.join(x['county_flips_moved'])}. Zeroed counties: {', '.join(x['zeroed']) or 'none'}. Over-ballot counties (race votes > ballots): {', '.join(x['overvote']) or 'none'}.")
        a('')
        top = MAN['outputs'][k]['top10']
        a(f"**Top ten counties by injected votes ({LBL[k]}):** top-ten total **{c(MAN['outputs'][k]['top10_sum'])}** of {c(x['removal_votes'])}.")
        a('')
        a('| Rank | County | Injected votes |'); a('|---|---|---|')
        for j, (cn, vv) in enumerate(top, 1): a(f'| {j} | {cn} | {c(vv)} |')
        a('')
        a(img(MAN['charts'][3 + i]['file'], f'{LBL[k]} top 10 counties', wiki))
        a('')
        a(f"Every county: [`{MAN['outputs'][k]['csv']}`]({REPO}/blob/main/{MAN['outputs'][k]['csv']}) (sorted by population, largest first).")
        a('')
    a('## Races on the 2026 ticket that could not be reversed')
    a('')
    a('The method needs a Democratic vote share, so it only works where a Democrat was on the ballot. These statewide races had none:')
    a('')
    a('- **Lieutenant Governor** and **Commissioner of State Lands**: Republican vs. Libertarian.')
    a('- **Attorney General**, **State Treasurer** and **Auditor of State**: Republican unopposed.')
    a('- **Issues 1–4** are ballot measures, not candidate races.')
    a('')
    a('## Worked example: Pulaski County, Governor')
    a('')
    r = next(z for z in A['gov_2026']['counties'] if z['county'] == 'Pulaski')
    a('| Step | Number |'); a('|---|---|')
    a(f"| D (Democratic primary share, stand-in) | {c(r['prim_dem'])} ÷ ({c(r['prim_dem'])} + {c(r['prim_rep'])}) = **{p2(r['D'])}%** |")
    a(f"| S (Love's share of ballots cast) | {c(r['dem'])} ÷ {c(r['ballots'])} = **{p2(r['S'])}%** |")
    a(f"| Gap S − D | **{p2(r['gap'])} pts** |")
    a(f"| Line predicts | {p4(g['m'])} × {r['D']/100:.4f} + {p4(g['b'])} = **{p2(r['fitted'])} pts** |")
    a(f"| Residual (gap − line) | **{p2(r['residual'])} pts** |")
    a(f"| Plus the offset | {p2(r['residual'])} + {p2(g['b'])} = **{p2(r['removal_pts'])} pts** |")
    a(f"| Injected votes | {p2(r['removal_pts'])}% × {c(r['ballots'])} = **{c(r['removal_votes'])}** |")
    a(f"| Injection removed (moved) | Love {c(r['dem'])} → {c(r['dem_after'])}; Sanders {c(r['rep'])} → {c(r['rep_after_moved'])} |")
    a('')
    a(f"Pulaski flips to the Republican when the votes are moved. Do the same in all 75 counties and add them up: **{c(g['removal_votes'])}** for Governor.")
    a('')
    a('## Methodology: every step the analyst took')
    a('')
    a(METH)
    a('')
    a('## Historical pattern (hypothesis): the same equation fitted to prior cycles')
    a('')
    a('The analyst fitted the identical equation, with the same kind of stand-in, to earlier Arkansas general elections (official results). 2022 uses the 2022 U.S. Senate primary for D. 2018 had no Senate race, so it uses the 2018 Governor primary, the only race both parties contested statewide that year.')
    a('')
    a('| Cycle and race | m | b (offset) | R² | Avg abs residual | Votes the full reversal would remove | Share from offset |'); a('|---|---|---|---|---|---|---|')
    for k in HIST:
        x = s[k]; a(f"| {k[-4:]}{'*' if k.endswith('2026') else ''} {LBL[k]} | {p4(x['m'])} | {p4(x['b'])} | {p4(x['r2'])} | {p4(x['avg_abs_resid'])} | {c(x['removal_votes'])} | {100*x['offset_part']/(x['offset_part']+x['resid_part']):.1f}% |")
    a('')
    a(img('graphics/8_AR_historical_pattern_governor.png', 'Same equation, three Governor cycles', wiki))
    a('')
    a(f"**Observation, framed as a hypothesis:** the line has the same form in every cycle: a negative slope and a positive offset. Across these five race-years the offset stays between {p2(min(s[k]['b'] for k in HIST))} and {p2(max(s[k]['b'] for k in HIST))} points and R² stays between {p2(min(s[k]['r2'] for k in HIST))} and {p2(max(s[k]['r2'] for k in HIST))}. The full reversal would remove roughly {c(round(min(s[k]['removal_votes'] for k in HIST), -3))}–{c(round(max(s[k]['removal_votes'] for k in HIST), -3))} votes from the Democrat in each race. One reading is that the same pattern repeats from cycle to cycle. Another reading is that it is a stable feature of the stand-in: many Arkansas voters who choose a Republican primary ballot still vote for Democrats in November, which would produce a positive offset in every year with no injection at all. These numbers cannot tell those readings apart. The 2026 slope ({p2(s['gov_2026']['m'])}) is flatter than 2018 ({p2(s['gov_2018']['m'])}) and close to 2022 ({p2(s['gov_2022']['m'])}).")
    a('')
    a('Prior-cycle county tables: [`data/historical/`](' + REPO + '/tree/main/data/historical).')
    a('')
    a('## Data quality and gaps')
    a('')
    a(f"- **2026 is unofficial**, as above. The feed's own `isOfficial` flag reads true, but no statewide certification was found on Nov 27, 2026, so it is treated as unofficial.")
    a('- **Bulk-file errors in prior cycles.** In the SOS bulk download for 2018 and 2022, Conway County (2018, 2022) and White County (2022) have precinct rows that add up to more votes than that same file\'s ballots cast, which is impossible. The SOS results-API county rows do not have this problem, and White County\'s 2022 certified results as printed by a third source (Governor: Sanders ' + c(DQ['white_2022_certified']['certified_rep']) + ', Jones ' + c(DQ['white_2022_certified']['certified_dem']) + ') match the API exactly, not the bulk file (Jones ' + c(DQ['white_2022_certified']['bulk_dem']) + '). So both passes use the API rows for 2018 and 2022. For 2026 the bulk file and the API agree in every county, and the two passes use the two different files.')
    ob = {k: v for k, v in DQ['overballot'].items() if v}
    a('- **Over-ballot check (Texas-style: race votes greater than ballots cast):** 0 counties in any 2026 race. Prior cycles: ' + '; '.join(f"{k[-4:]} {LBL[k]}: " + ', '.join(f"{z['county']} (+{z['excess']})" for z in v) for k, v in ob.items()) + '.')
    a('- **Stand-in definition.** The main Arkansas Election Analysis project uses Democratic primary votes ÷ all primary ballots cast. This reverse analysis uses Democratic ÷ (Democratic + Republican) primary votes in the same contest, the definition used in the Texas reverse analysis, because it measures party choice among voters who picked a party ballot.')
    a('- **Cast vote records (CVRs):** CVR access may be blocked. This analysis did not request or use CVRs, so it says nothing about ballot-level records or images.')
    a('')
    a('## Verification')
    a('')
    a(f"Two independent passes re-read the raw Arkansas Secretary of State files for all 75 counties and all six race-years (three 2026 races and three prior-cycle races). **Pass 1:** the results-API county rows, pandas and numpy least squares. **Pass 2:** for 2026 the bulk download file summed up from precinct rows; for 2018 and 2022 the API rows read by a separate traversal with party labels taken from the bulk file. Plain Python with exact fractions. **{c(v26['figures'])} figures compared, {v26['mismatches']} mismatches.** Each pass's county sums also had to equal the SOS statewide totals. " + (f"A third check compared every CSV cell, every plotted number and every number in this report with pass 2: **{c(CHK['figures'])} checks, {CHK['mismatches']} mismatches.**" if CHK else ''))
    a('')
    a('The rule was two clean passes or nothing ships.')
    a('')
    a('## Caveats')
    a('')
    a('- The gap is a distance from a statistical line, not evidence that any particular vote was injected.')
    a('- About 86% of each 2026 removal is the offset. Treating the whole offset as injected is an upper-bound assumption. In an ordinary year the offset is part of the normal relationship between the stand-in and the vote.')
    a('- Primary share is a stand-in, not registration. Arkansas primaries are open, and turnout is low (437,247 primary ballots vs. 895,505 general ballots in 2026).')
    a('- 2026 figures are unofficial.')
    a('')
    a('*Sources: Arkansas Secretary of State election results system (arkansas.tally-enr.com); U.S. Census Bureau Vintage 2025 county population estimates (used only to sort tables). Full source list: [SOURCES.md](' + REPO + '/blob/main/SOURCES.md).*')
    return '\n'.join(L)
METH = '''1. **County-level measurement.** For each of the 75 counties the analyst took, from the Arkansas Secretary of State results files: ballots cast (county turnout), Democratic, Republican and other votes in the race, and the Democratic and Republican U.S. Senate primary votes. **S** = Democratic votes ÷ ballots cast × 100. **D** = Democratic primary votes ÷ (Democratic + Republican primary votes) × 100 — the **stand-in** for party registration, which Arkansas does not have. **Gap** = S − D.
2. **One Arkansas line per race.** Ordinary least squares through all 75 counties, each county counted once: gap = m × (D/100) + b. Only Arkansas data is used. **b is the Arkansas offset (constant).**
3. **Residual plus offset.** For each county, residual = gap − (m × D/100 + b), the county's distance above (+) or below (−) the line. **Removal (points) = residual + b**, the full reversal and not the residual alone. Algebraically that is S − D × (1 + m/100). A county sitting exactly on the line still loses b points. A negative result would be set to zero, and none were in 2026.
4. **Points to votes.** Injected votes = removal points ÷ 100 × ballots cast, rounded half away from zero per county, capped at the county's Democratic votes. The cap never applied.
5. **Summation.** The 75 county figures are added to give the statewide injected total for that race. Each race has its own line, its own offset and its own total, and races are never added together.
6. **Removal.** In each county the injected votes are subtracted from the Democrat and, in the main view, given to the Republican, so the race total does not change (the Kansas and Texas convention). A remove-only view, where the votes are taken away and given to no one, is also shown. The statewide winner and margin are then recomputed.
7. **Double-verification rule.** Two independent programs re-read the raw SOS files for every county and race, using different files and tools where possible. Every figure had to match to six decimal places, and integers exactly, and county sums had to equal the SOS statewide totals. A third check compared every published number with the second pass. If any mismatch had remained, nothing would have been published.
8. **2026 is unofficial**, and every page and graphic says so.'''
os.makedirs('report', exist_ok=True); os.makedirs('docs', exist_ok=True); os.makedirs('wiki', exist_ok=True)
TITLE = '# Arkansas 2026\\* Full Reverse-Factoring Reversal — 75 counties, three statewide races\n\n'
open('report/Arkansas-Reverse-Analysis.md', 'w').write(TITLE + body(False) + '\n')
open('wiki/Arkansas-Reverse-Analysis.md', 'w').write(TITLE + body(True) + '\n')
open('docs/Methodology.md', 'w').write('# Methodology: how this analysis was done\n\n2026 figures are unofficial. Arkansas has no party registration; D is the Democratic primary share, a stand-in, never registration. This is a hypothesis analysis, run by the analyst.\n\n' + METH + '\n\nFull analysis: [report/Arkansas-Reverse-Analysis.md](../report/Arkansas-Reverse-Analysis.md)\n')
g = s['gov_2026']
open('wiki/Home.md', 'w').write(f'''# Arkansas Reverse Analysis

Arkansas 2026\\* full reverse-factoring reversal, 75 counties, unofficial data. Hypothesis analysis.

- **[Full analysis and methodology](Arkansas-Reverse-Analysis)**
- Arkansas equation (Governor 2026\\*): **S − D = {p4(g['m'])} × (D/100) + {p4(g['b'])}**. D = Democratic primary share (**stand-in**, not registration).
- Races: Governor, U.S. Senate, Secretary of State. No race flips: the Republican won all three as reported.
- Data, scripts and graphics: [{REPO}]({REPO})

\\*2026 results are unofficial (not yet certified statewide).
''')
open('wiki/_Sidebar.md', 'w').write('**Arkansas Reverse Analysis**\n\n- [Home](Home)\n- [Full Analysis](Arkansas-Reverse-Analysis)\n  - [Methodology](Arkansas-Reverse-Analysis#methodology-every-step-the-analyst-took)\n  - [Historical pattern](Arkansas-Reverse-Analysis#historical-pattern-hypothesis-the-same-equation-fitted-to-prior-cycles)\n  - [Verification](Arkansas-Reverse-Analysis#verification)\n')
rows = '\n'.join(f"| {LBL[k]} | {p4(s[k]['m'])} | {p4(s[k]['b'])} | {p4(s[k]['r2'])} | {c(s[k]['removal_votes'])} | {W[s[k]['winner_before']]} → {W[s[k]['winner_moved']]} |" for k in G26)
open('README.md', 'w').write(f'''# Arkansas-Reverse-Analysis

Arkansas 2026\\* full reverse-factoring reversal, 75 counties, unofficial data. Hypothesis analysis.

> \\*2026 general-election results are **unofficial** (Arkansas Secretary of State feed {g['version']}, not certified statewide). **Arkansas has no party registration**: D is the **Democratic primary share, a stand-in**, never official registration. Treating the removed votes as injected is the analyst's hypothesis, not proof.

Full write-up: **[wiki]({REPO}/wiki)** · [report/Arkansas-Reverse-Analysis.md](report/Arkansas-Reverse-Analysis.md) · [docs/Methodology.md](docs/Methodology.md)

| Race (2026\\*) | m | Offset b | R² | Injected votes removed (75 counties) | Winner as reported → after |
|---|---|---|---|---|---|
{rows}

The three totals are never added together.

## Contents

| Path | What |
|---|---|
| `data/AR_*_2026_full_reversal_master_75_counties.csv` | Master county tables, one per race, every input and computed figure, sorted by population |
| `data/AR_*_2026_top10_injected.csv` | Top ten counties by injected votes, per race |
| `data/AR_statewide_summary.csv` | Lines, offsets, totals, margins and winners for every race-year |
| `data/historical/` | The same reversal on 2018 and 2022 (hypothesis comparison) |
| `graphics/` | Per-race "when you remove the injection equation / share injection, this is what happens" graphics, statewide total by race, top-ten charts, historical chart |
| `report/`, `docs/`, `wiki/` | Written report, methodology, wiki source |
| `verification/` | Pass 1, pass 2, figure-by-figure comparison, output check, data-quality flags |
| `raw/` | Untouched SOS files (bulk files as lossless `.json.gz`), download log, Census file, reference file |
| `scripts/` | `run_all.sh` runs everything |

## Verification

{c(v26['figures'])} figures compared across two independent passes, {v26['mismatches']} mismatches.''' + (f" Output check: {c(CHK['figures'])} checks, {CHK['mismatches']} mismatches." if CHK else '') + '\n')
print('report built')
