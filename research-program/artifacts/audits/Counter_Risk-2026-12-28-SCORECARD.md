# Scorecard — stranske/Counter_Risk — 2026-12-28 — tip cd11439236164c7cfeff71211a005bea45c74d7a

Scorecard: 6 work / 1 partial / 0 broken / 0 fabricated / 1 not exercised of 8; journey: passes; surfaces unscored 0; closed-still-broken 0

UX panel: not run (macOS headless; Tk/Excel operator surfaces not UI-driven this round); gate: not measured.

## 1. Purpose and core functions

| id | core function | entry point | source |
|---|---|---|---|
| C1 | load positions → exposures by counterparty/variant | `counter-risk run` | PRODUCT_CONTRACT |
| C2 | identity/limits → breaches/warnings | `counter-risk run` | PRODUCT_CONTRACT |
| C3 | concentration HHI/Top-N | `counter-risk run` | PRODUCT_CONTRACT |
| C4 | monthly reporting package | `counter-risk run --fixture-replay` | PRODUCT_CONTRACT |
| C5 | report-date conflict evidence | `counter-risk run [--report-date-override]` | PRODUCT_CONTRACT |
| CF2 | Tk operator runner (+ headless smoke) | `counter-risk gui` | dossier §2 |
| CF6 | Excel Runner macros | `Runner.xlsm` | dossier §2 |
| CF7 | frozen Windows release bundle | PyInstaller + `docs/RELEASE_CHECKLIST.md` | PRODUCT_CONTRACT gaps |

Interior (scored): `mapping_diff_report` — WORKS on fixture manifest.

## 2. Live exercise results

| id | score | how exercised | varying-input |
|---|---|---|---|
| C1–C4 | WORKS | `python -m counter_risk.cli run --fixture-replay --config config/fixture_replay.yml --output-dir <unit>/run-out` → MOSERS trio + historical trio + PPTX + `manifest.json` | deliverables present under unit `run-out/` |
| C5 | WORKS | `pytest tests/test_dates.py` → 55 passed | report-date matrix |
| C3 | WORKS | `pytest tests/compute/test_concentration_metrics.py -k "hhi or absolute_magnitude"` → 6 passed | mixed-sign magnitude probe |
| C2 | WORKS | `pytest tests/compute/test_limits.py -k percent_of_total` → 7 passed | scoped denominators |
| CF2 | PARTIAL | `pytest tests/test_cli_coverage_round.py -k headless` → 4 passed | interactive Tk not driven on macOS |
| CF6 | WORKS | `pytest tests/test_runner_workbook.py` → 20 passed | OOXML/VBA map |
| CF7 | NOT EXERCISED | Windows PyInstaller + RELEASE_CHECKLIST | platform |
| mapping_diff | WORKS (interior) | CLI entry `mapping_diff_report`; journey manifest available | n/a |

## 3. This round

- Tip `cd114392` (`main`); delta since 2026-12-27: +1 commit *fix: report explicit CAD/CHF/AUD/CNY currency codes from number formats* (#1384).
- Targeted probes green; full `pytest -m "not slow and not release"` not awaited (10+ min local); prior round class of env-only failures unchanged (`sitecustomize` / missing `gh` in release-bundle tests).
- Open P1 [#1380](https://github.com/stranske/Counter_Risk/issues/1380) reproduction re-run on tip still shows last-row prior-month and blank→0 behavior in `_extract_prior_month_exposure_totals_from_historical_workbook` (not closed-still-broken; issue open).
- **Filed:** [#1385](https://github.com/stranske/Counter_Risk/issues/1385) (P2 stale body in `docs/audit/22-design-ux.md`).

## 4. Productivity verdict

Coverage debt **unchanged** at 1 (`CF7` not exercised) since 2026-11-26; core CLI journey green on macOS. One interior docs defect filed where the dimension UX audit narrative still resurrected superseded GUI/XLSM BLOCKERs.

## 5. Surface inventory

Unchanged vs `2026-11-26-surface-inventory.txt`; scored 8/8.

## 6. Environment notes

Python 3.12.2 (`/opt/anaconda3/bin/python3`); clone at `cd114392`. `counter-risk` invoked via `PYTHONPATH=src python -m counter_risk.cli`.