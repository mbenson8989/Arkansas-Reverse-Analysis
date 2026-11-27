# Arkansas-Reverse-Analysis

Arkansas 2026\* full reverse-factoring reversal, 75 counties, unofficial data. Hypothesis analysis.

> \*2026 general-election results are **unofficial** (Arkansas Secretary of State feed v239, not certified statewide). **Arkansas has no party registration**: D is the **Democratic primary share, a stand-in**, never official registration. Treating the removed votes as injected is the analyst's hypothesis, not proof.

Full write-up: **[wiki](https://github.com/mbenson8989/Arkansas-Reverse-Analysis/wiki)** · [report/Arkansas-Reverse-Analysis.md](report/Arkansas-Reverse-Analysis.md) · [docs/Methodology.md](docs/Methodology.md)

| Race (2026\*) | m | Offset b | R² | Injected votes removed (75 counties) | Winner as reported → after |
|---|---|---|---|---|---|
| Governor | -49.4015 | 18.5029 | 0.7939 | 191,853 | Republican → Republican |
| U.S. Senate | -52.2762 | 22.3979 | 0.8277 | 234,498 | Republican → Republican |
| Secretary of State | -52.4247 | 19.7829 | 0.8336 | 206,701 | Republican → Republican |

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

14,244 figures compared across two independent passes, 0 mismatches. Output check: 14,139 checks, 0 mismatches.
