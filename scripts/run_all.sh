#!/bin/bash
# Re-run everything from the raw files. fetch_sources.py (optional) re-downloads; the 2026 feed is still updating, so a re-download may differ.
set -e
cd "$(dirname "$0")/.."
python3 scripts/pass1.py
python3 scripts/pass2.py
python3 scripts/compare.py
python3 scripts/data_quality.py
python3 scripts/build_outputs.py
python3 scripts/build_report.py
python3 scripts/check_outputs.py
python3 scripts/build_report.py   # second time so the report quotes the output-check totals
python3 scripts/check_outputs.py
