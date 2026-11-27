# Methodology: how this analysis was done

2026 figures are unofficial. Arkansas has no party registration; D is the Democratic primary share, a stand-in, never registration. This is a hypothesis analysis, run by the analyst.

1. **County-level measurement.** For each of the 75 counties the analyst took, from the Arkansas Secretary of State results files: ballots cast (county turnout), Democratic, Republican and other votes in the race, and the Democratic and Republican U.S. Senate primary votes. **S** = Democratic votes ÷ ballots cast × 100. **D** = Democratic primary votes ÷ (Democratic + Republican primary votes) × 100 — the **stand-in** for party registration, which Arkansas does not have. **Gap** = S − D.
2. **One Arkansas line per race.** Ordinary least squares through all 75 counties, each county counted once: gap = m × (D/100) + b. Only Arkansas data is used. **b is the Arkansas offset (constant).**
3. **Residual plus offset.** For each county, residual = gap − (m × D/100 + b), the county's distance above (+) or below (−) the line. **Removal (points) = residual + b**, the full reversal and not the residual alone. Algebraically that is S − D × (1 + m/100). A county sitting exactly on the line still loses b points. A negative result would be set to zero, and none were in 2026.
4. **Points to votes.** Injected votes = removal points ÷ 100 × ballots cast, rounded half away from zero per county, capped at the county's Democratic votes. The cap never applied.
5. **Summation.** The 75 county figures are added to give the statewide injected total for that race. Each race has its own line, its own offset and its own total, and races are never added together.
6. **Removal.** In each county the injected votes are subtracted from the Democrat and, in the main view, given to the Republican, so the race total does not change (the Kansas and Texas convention). A remove-only view, where the votes are taken away and given to no one, is also shown. The statewide winner and margin are then recomputed.
7. **Double-verification rule.** Two independent programs re-read the raw SOS files for every county and race, using different files and tools where possible. Every figure had to match to six decimal places, and integers exactly, and county sums had to equal the SOS statewide totals. A third check compared every published number with the second pass. If any mismatch had remained, nothing would have been published.
8. **2026 is unofficial**, and every page and graphic says so.

Full analysis: [report/Arkansas-Reverse-Analysis.md](../report/Arkansas-Reverse-Analysis.md)
