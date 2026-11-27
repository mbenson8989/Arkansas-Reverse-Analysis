# Sources

All election figures come from the **Arkansas Secretary of State** official election results system, linked from https://www.sos.arkansas.gov/elections/research/election-results (viewer: https://arkansas.tally-enr.com). Every file was downloaded on Nov 27, 2026 (America/Chicago). URLs, HTTP status, byte counts and retrieval times are in `raw/download_log.json` and `raw/<election>/SOURCE.txt`.

| Folder | Election | Status | Used for |
|---|---|---|---|
| `raw/2026/` | 2026 General Election & Judicial Runoff (Nov 3, 2026), feed v239, last updated Nov 24, 2026 | **UNOFFICIAL** (not certified statewide; county certification deadline was Nov 18) | S, ballots cast, race votes |
| `raw/2026_primary/` | 2026 Preferential Primary (Mar 3, 2026) | Official | D stand-in: DEM and REP U.S. Senate primary votes |
| `raw/2022/` | 2022 General (Nov 8, 2022) | Official | Historical fit (Governor, U.S. Senate) |
| `raw/2022_primary/` | 2022 Primary (May 24, 2022) | Official | Historical D stand-in: DEM and REP U.S. Senate primary votes |
| `raw/2018/` | 2018 General (Nov 6, 2018) | Official | Historical fit (Governor) |
| `raw/2018_primary/` | 2018 Preferential Primary (May 22, 2018) | Official | Historical D stand-in: DEM and REP Governor primary votes |

Each folder has the SOS results API responses (`api_GetElectionInfo`, `api_GetContestSearchList`, `api_GetTurnout`, `api_GetContestResults_*`) from `enr-results-api.totalresults.com`, and the bulk download `FullDataFile.json` from `results.tally-enr.com`. The bulk file is stored as lossless gzip (`FullDataFile.json.gz`). SHA-256 hashes of the uncompressed originals are in `raw/FullDataFile_sha256.txt`.

Other files:
- `raw/census/co-est2025-alldata.csv` — U.S. Census Bureau Vintage 2025 county population estimates (https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/). Used only to sort tables by population.
- `raw/reference/whitecountycitizen_2022_official_general_results.txt` — White County 2022 certified general results as printed by a local newspaper. Used only to settle which SOS file is right for White County 2022.
- `raw/sos_election-results_page.html`, `raw/tally_*.json` — the SOS results page and the results site configuration/election list at download time.

**Cast vote records (CVRs):** CVR access may be blocked. CVRs were not requested and are not used.
