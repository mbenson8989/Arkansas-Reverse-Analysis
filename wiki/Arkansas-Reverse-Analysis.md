# Arkansas 2026\* Full Reverse-Factoring Reversal — 75 counties, three statewide races

> **\*2026 results are UNOFFICIAL.** They come from the Arkansas Secretary of State results feed (version v239, last updated Nov 24, 2026), which has not been certified statewide. County boards had until Nov 18 to certify; county canvass changes are still possible.
>
> **Arkansas has no party registration.** Every "D" on this page is the **Democratic primary share, a stand-in for registration — never official registration**: Democratic U.S. Senate primary votes ÷ (Democratic + Republican U.S. Senate primary votes), March 3, 2026 preferential primary, per county.
>
> **This is a hypothesis analysis.** Treating the removed votes as "injected" is the analyst's hypothesis. The arithmetic measures a pattern; it cannot prove cause, intent, or fraud.

## The short version

Three 2026 statewide races had a Democrat on the ballot: Governor, U.S. Senate and Secretary of State. For each one, the analyst fitted one straight line through all 75 counties, measured how far each county sits from it, added Arkansas's own offset, turned that into votes, summed the 75 counties and took the total off the Democrat.

**No race flips.** The Republican won all three races as reported, so removing the injection only widens the Republican margin. The Democrat loses most counties they carried as reported:

| Race | As reported (Dem / Rep) | Injected votes removed (75 counties) | After removal, moved to Rep (Dem / Rep) | Margin as reported → after | Counties won by the Democrat: as reported → after |
|---|---|---|---|---|---|
| Governor | Fred Love 343,057 / Sarah Huckabee Sanders 477,996 | **191,853** | 151,204 / 669,849 | R +15.19 → R +58.40 pts | 9 → 1 |
| U.S. Senate | Hallie Shoffner 377,108 / Tom Cotton 481,495 | **234,498** | 142,610 / 715,993 | R +11.75 → R +64.56 pts | 9 → 0 |
| Secretary of State | Kelly Grappe 348,873 / Kim Hammer 491,308 | **206,701** | 142,172 / 698,009 | R +16.18 → R +63.13 pts | 9 → 0 |

The three totals are three views of the same voters. **They must never be added together.**

## The Arkansas line and constant

Fitted on Arkansas data only, all 75 counties, one line per race: **S − D = m × (D/100) + b**, where S is the Democratic share of ballots cast and D is the Democratic primary share stand-in, both in percent. **b is the Arkansas offset (the constant).** The Governor line is the headline Arkansas equation:

**Arkansas equation (Governor 2026\*): S − D = -49.4015 × (D/100) + 18.5029.** Arkansas constant = **18.5029**.

| Race | Multiplier m | Offset b (constant) | R² | Average absolute residual (pts) | Tight enough to lock? |
|---|---|---|---|---|---|
| Governor 2026\* | -49.4015 | **18.5029** | 0.7939 | 4.3564 | Yes — R² 0.79 |
| U.S. Senate 2026\* | -52.2762 | **22.3979** | 0.8277 | 4.3312 | Yes — R² 0.83 |
| Secretary of State 2026\* | -52.4247 | **19.7829** | 0.8336 | 4.1725 | Yes — R² 0.83 |

An R² near 0.8 means the line explains about four-fifths of the county-to-county variation in the gap. That is a tight fit for county election data. It is a fit to a stand-in, though, and the stand-in has known weaknesses (see Caveats).

![Injected votes removed, one bar per race](https://raw.githubusercontent.com/mbenson8989/Arkansas-Reverse-Analysis/main/graphics/4_AR_injected_votes_by_race.png)

## Governor 2026\*: when you remove the injection equation / share injection, this is what happens

![Governor injection removed](https://raw.githubusercontent.com/mbenson8989/Arkansas-Reverse-Analysis/main/graphics/1_AR_governor_injection_removed.png)

| | Fred Love (D) | Sarah Huckabee Sanders (R) | Other | Margin |
|---|---|---|---|---|
| As reported | 343,057 (38.63%) | 477,996 (53.82%) | 67,025 | R +15.19 pts (134,939 votes) |
| Injection removed, moved to Rep | 151,204 (17.03%) | 669,849 (75.43%) | 67,025 | R +58.40 pts (518,645 votes) |
| Injection removed only (not given to anyone) | 151,204 (21.72%) | 477,996 (68.66%) | 67,025 | R +46.94 pts (326,792 votes) |

Statewide winner: Republican as reported, Republican after removal — **no flip**. Of the removal, 165,694 votes come from the offset and 26,159 from the county gaps (net). Counties the Democrat carried as reported that flip to the Republican when the votes are moved: Chicot, Crittenden, Desha, Jefferson, Lee, Pulaski, St. Francis, Washington. Zeroed counties: none. Over-ballot counties (race votes > ballots): none.

**Top ten counties by injected votes (Governor):** top-ten total **125,293** of 191,853.

| Rank | County | Injected votes |
|---|---|---|
| 1 | Pulaski | 34,976 |
| 2 | Benton | 24,644 |
| 3 | Washington | 21,663 |
| 4 | Saline | 8,583 |
| 5 | Faulkner | 8,390 |
| 6 | Sebastian | 7,087 |
| 7 | Garland | 6,275 |
| 8 | Craighead | 6,010 |
| 9 | Lonoke | 4,131 |
| 10 | Jefferson | 3,534 |

![Governor top 10 counties](https://raw.githubusercontent.com/mbenson8989/Arkansas-Reverse-Analysis/main/graphics/5_AR_governor_top10_counties.png)

Every county: [`data/AR_governor_2026_full_reversal_master_75_counties.csv`](https://github.com/mbenson8989/Arkansas-Reverse-Analysis/blob/main/data/AR_governor_2026_full_reversal_master_75_counties.csv) (sorted by population, largest first).

## U.S. Senate 2026\*: when you remove the injection equation / share injection, this is what happens

![U.S. Senate injection removed](https://raw.githubusercontent.com/mbenson8989/Arkansas-Reverse-Analysis/main/graphics/2_AR_us_senate_injection_removed.png)

| | Hallie Shoffner (D) | Tom Cotton (R) | Other | Margin |
|---|---|---|---|---|
| As reported | 377,108 (42.46%) | 481,495 (54.21%) | 29,539 | R +11.75 pts (104,387 votes) |
| Injection removed, moved to Rep | 142,610 (16.06%) | 715,993 (80.62%) | 29,539 | R +64.56 pts (573,383 votes) |
| Injection removed only (not given to anyone) | 142,610 (21.82%) | 481,495 (73.66%) | 29,539 | R +51.85 pts (338,885 votes) |

Statewide winner: Republican as reported, Republican after removal — **no flip**. Of the removal, 200,574 votes come from the offset and 33,921 from the county gaps (net). Counties the Democrat carried as reported that flip to the Republican when the votes are moved: Chicot, Crittenden, Desha, Jefferson, Lee, Phillips, Pulaski, St. Francis, Washington. Zeroed counties: none. Over-ballot counties (race votes > ballots): none.

**Top ten counties by injected votes (U.S. Senate):** top-ten total **153,928** of 234,498.

| Rank | County | Injected votes |
|---|---|---|
| 1 | Pulaski | 44,179 |
| 2 | Benton | 29,189 |
| 3 | Washington | 26,136 |
| 4 | Saline | 10,672 |
| 5 | Faulkner | 10,541 |
| 6 | Sebastian | 8,835 |
| 7 | Garland | 7,764 |
| 8 | Craighead | 7,225 |
| 9 | Lonoke | 5,205 |
| 10 | White | 4,182 |

![U.S. Senate top 10 counties](https://raw.githubusercontent.com/mbenson8989/Arkansas-Reverse-Analysis/main/graphics/6_AR_us_senate_top10_counties.png)

Every county: [`data/AR_us_senate_2026_full_reversal_master_75_counties.csv`](https://github.com/mbenson8989/Arkansas-Reverse-Analysis/blob/main/data/AR_us_senate_2026_full_reversal_master_75_counties.csv) (sorted by population, largest first).

## Secretary of State 2026\*: when you remove the injection equation / share injection, this is what happens

![Secretary of State injection removed](https://raw.githubusercontent.com/mbenson8989/Arkansas-Reverse-Analysis/main/graphics/3_AR_secretary_of_state_injection_removed.png)

| | Kelly Grappe (D) | Kim Hammer (R) | Other | Margin |
|---|---|---|---|---|
| As reported | 348,873 (39.63%) | 491,308 (55.80%) | 40,236 | R +16.18 pts (142,435 votes) |
| Injection removed, moved to Rep | 142,172 (16.15%) | 698,009 (79.28%) | 40,236 | R +63.13 pts (555,837 votes) |
| Injection removed only (not given to anyone) | 142,172 (21.10%) | 491,308 (72.93%) | 40,236 | R +51.82 pts (349,136 votes) |

Statewide winner: Republican as reported, Republican after removal — **no flip**. Of the removal, 177,157 votes come from the offset and 29,546 from the county gaps (net). Counties the Democrat carried as reported that flip to the Republican when the votes are moved: Chicot, Crittenden, Desha, Jefferson, Lee, Phillips, Pulaski, St. Francis, Washington. Zeroed counties: none. Over-ballot counties (race votes > ballots): none.

**Top ten counties by injected votes (Secretary of State):** top-ten total **135,541** of 206,701.

| Rank | County | Injected votes |
|---|---|---|
| 1 | Pulaski | 39,292 |
| 2 | Benton | 26,026 |
| 3 | Washington | 23,225 |
| 4 | Faulkner | 9,212 |
| 5 | Saline | 8,977 |
| 6 | Sebastian | 7,872 |
| 7 | Garland | 6,683 |
| 8 | Craighead | 6,154 |
| 9 | Lonoke | 4,377 |
| 10 | Jefferson | 3,723 |

![Secretary of State top 10 counties](https://raw.githubusercontent.com/mbenson8989/Arkansas-Reverse-Analysis/main/graphics/7_AR_secretary_of_state_top10_counties.png)

Every county: [`data/AR_secretary_of_state_2026_full_reversal_master_75_counties.csv`](https://github.com/mbenson8989/Arkansas-Reverse-Analysis/blob/main/data/AR_secretary_of_state_2026_full_reversal_master_75_counties.csv) (sorted by population, largest first).

## Races on the 2026 ticket that could not be reversed

The method needs a Democratic vote share, so it only works where a Democrat was on the ballot. These statewide races had none:

- **Lieutenant Governor** and **Commissioner of State Lands**: Republican vs. Libertarian.
- **Attorney General**, **State Treasurer** and **Auditor of State**: Republican unopposed.
- **Issues 1–4** are ballot measures, not candidate races.

## Worked example: Pulaski County, Governor

| Step | Number |
|---|---|
| D (Democratic primary share, stand-in) | 40,674 ÷ (40,674 + 19,080) = **68.07%** |
| S (Love's share of ballots cast) | 80,314 ÷ 131,636 = **61.01%** |
| Gap S − D | **-7.06 pts** |
| Line predicts | -49.4015 × 0.6807 + 18.5029 = **-15.12 pts** |
| Residual (gap − line) | **8.07 pts** |
| Plus the offset | 8.07 + 18.50 = **26.57 pts** |
| Injected votes | 26.57% × 131,636 = **34,976** |
| Injection removed (moved) | Love 80,314 → 45,338; Sanders 42,688 → 77,664 |

Pulaski flips to the Republican when the votes are moved. Do the same in all 75 counties and add them up: **191,853** for Governor.

## Methodology: every step the analyst took

1. **County-level measurement.** For each of the 75 counties the analyst took, from the Arkansas Secretary of State results files: ballots cast (county turnout), Democratic, Republican and other votes in the race, and the Democratic and Republican U.S. Senate primary votes. **S** = Democratic votes ÷ ballots cast × 100. **D** = Democratic primary votes ÷ (Democratic + Republican primary votes) × 100 — the **stand-in** for party registration, which Arkansas does not have. **Gap** = S − D.
2. **One Arkansas line per race.** Ordinary least squares through all 75 counties, each county counted once: gap = m × (D/100) + b. Only Arkansas data is used. **b is the Arkansas offset (constant).**
3. **Residual plus offset.** For each county, residual = gap − (m × D/100 + b), the county's distance above (+) or below (−) the line. **Removal (points) = residual + b**, the full reversal and not the residual alone. Algebraically that is S − D × (1 + m/100). A county sitting exactly on the line still loses b points. A negative result would be set to zero, and none were in 2026.
4. **Points to votes.** Injected votes = removal points ÷ 100 × ballots cast, rounded half away from zero per county, capped at the county's Democratic votes. The cap never applied.
5. **Summation.** The 75 county figures are added to give the statewide injected total for that race. Each race has its own line, its own offset and its own total, and races are never added together.
6. **Removal.** In each county the injected votes are subtracted from the Democrat and, in the main view, given to the Republican, so the race total does not change (the Kansas and Texas convention). A remove-only view, where the votes are taken away and given to no one, is also shown. The statewide winner and margin are then recomputed.
7. **Double-verification rule.** Two independent programs re-read the raw SOS files for every county and race, using different files and tools where possible. Every figure had to match to six decimal places, and integers exactly, and county sums had to equal the SOS statewide totals. A third check compared every published number with the second pass. If any mismatch had remained, nothing would have been published.
8. **2026 is unofficial**, and every page and graphic says so.

## Historical pattern (hypothesis): the same equation fitted to prior cycles

The analyst fitted the identical equation, with the same kind of stand-in, to earlier Arkansas general elections (official results). 2022 uses the 2022 U.S. Senate primary for D. 2018 had no Senate race, so it uses the 2018 Governor primary, the only race both parties contested statewide that year.

| Cycle and race | m | b (offset) | R² | Avg abs residual | Votes the full reversal would remove | Share from offset |
|---|---|---|---|---|---|---|
| 2018 Governor | -71.3385 | 16.8392 | 0.8812 | 5.4846 | 195,036 | 77.1% |
| 2022 Governor | -52.7328 | 18.6990 | 0.7775 | 4.3891 | 224,536 | 76.1% |
| 2022 U.S. Senate | -54.2435 | 15.6747 | 0.8162 | 4.0237 | 188,505 | 76.0% |
| 2026* Governor | -49.4015 | 18.5029 | 0.7939 | 4.3564 | 191,853 | 86.4% |
| 2026* U.S. Senate | -52.2762 | 22.3979 | 0.8277 | 4.3312 | 234,498 | 85.5% |

![Same equation, three Governor cycles](https://raw.githubusercontent.com/mbenson8989/Arkansas-Reverse-Analysis/main/graphics/8_AR_historical_pattern_governor.png)

**Observation, framed as a hypothesis:** the line has the same form in every cycle: a negative slope and a positive offset. Across these five race-years the offset stays between 15.67 and 22.40 points and R² stays between 0.78 and 0.88. The full reversal would remove roughly 189,000–234,000 votes from the Democrat in each race. One reading is that the same pattern repeats from cycle to cycle. Another reading is that it is a stable feature of the stand-in: many Arkansas voters who choose a Republican primary ballot still vote for Democrats in November, which would produce a positive offset in every year with no injection at all. These numbers cannot tell those readings apart. The 2026 slope (-49.40) is flatter than 2018 (-71.34) and close to 2022 (-52.73).

Prior-cycle county tables: [`data/historical/`](https://github.com/mbenson8989/Arkansas-Reverse-Analysis/tree/main/data/historical).

## Data quality and gaps

- **2026 is unofficial**, as above. The feed's own `isOfficial` flag reads true, but no statewide certification was found on Nov 27, 2026, so it is treated as unofficial.
- **Bulk-file errors in prior cycles.** In the SOS bulk download for 2018 and 2022, Conway County (2018, 2022) and White County (2022) have precinct rows that add up to more votes than that same file's ballots cast, which is impossible. The SOS results-API county rows do not have this problem, and White County's 2022 certified results as printed by a third source (Governor: Sanders 18,010, Jones 4,613) match the API exactly, not the bulk file (Jones 4,895). So both passes use the API rows for 2018 and 2022. For 2026 the bulk file and the API agree in every county, and the two passes use the two different files.
- **Over-ballot check (Texas-style: race votes greater than ballots cast):** 0 counties in any 2026 race. Prior cycles: 2022 Governor: Yell (+256); 2022 U.S. Senate: Yell (+229); 2018 Governor: Johnson (+18), Fulton (+25), Scott (+1).
- **Stand-in definition.** The main Arkansas Election Analysis project uses Democratic primary votes ÷ all primary ballots cast. This reverse analysis uses Democratic ÷ (Democratic + Republican) primary votes in the same contest, the definition used in the Texas reverse analysis, because it measures party choice among voters who picked a party ballot.
- **Cast vote records (CVRs):** CVR access may be blocked. This analysis did not request or use CVRs, so it says nothing about ballot-level records or images.

## Verification

Two independent passes re-read the raw Arkansas Secretary of State files for all 75 counties and all six race-years (three 2026 races and three prior-cycle races). **Pass 1:** the results-API county rows, pandas and numpy least squares. **Pass 2:** for 2026 the bulk download file summed up from precinct rows; for 2018 and 2022 the API rows read by a separate traversal with party labels taken from the bulk file. Plain Python with exact fractions. **14,244 figures compared, 0 mismatches.** Each pass's county sums also had to equal the SOS statewide totals. A third check compared every CSV cell, every plotted number and every number in this report with pass 2: **14,139 checks, 0 mismatches.**

The rule was two clean passes or nothing ships.

## Caveats

- The gap is a distance from a statistical line, not evidence that any particular vote was injected.
- About 86% of each 2026 removal is the offset. Treating the whole offset as injected is an upper-bound assumption. In an ordinary year the offset is part of the normal relationship between the stand-in and the vote.
- Primary share is a stand-in, not registration. Arkansas primaries are open, and turnout is low (437,247 primary ballots vs. 895,505 general ballots in 2026).
- 2026 figures are unofficial.

*Sources: Arkansas Secretary of State election results system (arkansas.tally-enr.com); U.S. Census Bureau Vintage 2025 county population estimates (used only to sort tables). Full source list: [SOURCES.md](https://github.com/mbenson8989/Arkansas-Reverse-Analysis/blob/main/SOURCES.md).*
