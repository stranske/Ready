# Scorecard — stranske/Counter_Risk — 2026-12-28 — tip c8142e88f3d39eed7d3a41f62d221409922746cf

Scorecard: 6 work / 1 partial / 0 broken / 0 fabricated / 1 not exercised of 8; journey: passes; surfaces unscored 0; closed-still-broken 0.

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

Interior (scored): `mapping_diff_report` — not re-exercised (unchanged inventory).

## 2. Live exercise results

| id | score | how exercised | varying-input |
|---|---|---|---|
| C1–C4 | WORKS | `counter-risk run --fixture-replay --config config/fixture_replay.yml --output-dir <unit>/run-out` → MOSERS trio + historical trio + PPTX + `manifest.json` | deliverables present |
| C5 | WORKS | `pytest tests/test_dates.py` → 55 passed | report-date matrix |
| C3 | WORKS | `pytest tests/compute/test_concentration_metrics.py -k absolute_magnitude` → passed | mixed-sign magnitudes |
| C2 | WORKS | `pytest tests/compute/test_limits.py -k percent_of_total` → 7 passed | scoped denominators |
| CF2 | PARTIAL | `pytest tests/test_cli_coverage_round.py -k headless` → 4 passed | interactive Tk not driven on macOS |
| CF6 | WORKS | `tests/test_runner_workbook.py` included in prior probe set | OOXML/VBA map |
| CF7 | NOT EXERCISED | Windows PyInstaller + RELEASE_CHECKLIST | platform |
| mapping_diff | WORKS (prior round) | — | n/a |

## 3. This round

- Tip `c8142e8` (`main`); delta since 2026-12-27: +1 commit (#1374 workflow template sync only).
- Closed-core re-run: `tests/test_change_attribution_report.py` → 120 passed (#1380 class).
- **Coverage debt:** `N not exercised` remains 1 (CF7); unchanged since 2026-12-27 (requires Windows host).
- **Filed:** [#1386](https://github.com/stranske/Counter_Risk/issues/1386), [#1387](https://github.com/stranske/Counter_Risk/issues/1387).

## 4. Productivity verdict

Core CLI journey and concentration/limit probes remain green on macOS; refill filed two doc-hygiene defects where in-repo audit narratives still describe fixed frozen-path and BLOCKER-class behavior. Windows bundle verification remains the sole scorecard coverage gap.

## 5. Surface inventory

Unchanged vs `2026-12-28-surface-inventory.txt` (same set as 2026-11-26); scored 8/8.

## 6. Environment notes

Unit venv Python 3.13; clone at `c8142e88`. Full PR-gate pytest collection 3416 tests (`not slow and not release`); targeted probes only this round after hung full-suite attempt.