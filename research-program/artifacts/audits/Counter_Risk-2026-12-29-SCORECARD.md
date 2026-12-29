# Scorecard — stranske/Counter_Risk — 2026-12-29 — tip 981cc0ff192b75a9d504cdfea331aae5c2917fc6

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

## 2. Live exercise results

| id | score | how exercised | varying-input |
|---|---|---|---|
| C1–C4 | WORKS | `counter-risk run --fixture-replay --config config/fixture_replay.yml --output-dir <unit>/run-out` → MOSERS trio + historical trio + PPTX + `manifest.json` | deliverables present; report-date overrides produced distinct run folders |
| C5 | WORKS | `pytest tests/test_dates.py` → 55 passed | report-date matrix |
| C3 | WORKS | `pytest tests/compute/test_concentration_metrics.py -k absolute_magnitude` → passed | mixed-sign magnitudes |
| C2 | WORKS | `pytest tests/compute/test_limits.py -k percent_of_total` → 7 passed; `tests/compute/test_limit_utilization.py` → 15 passed | scoped denominators; 90% band rounding fix on tip |
| CF2 | PARTIAL | `pytest tests/test_cli_coverage_round.py -k headless` → 4 passed | interactive Tk not driven on macOS |
| CF6 | WORKS | `pytest tests/test_runner_workbook.py` → 20 passed | OOXML/VBA map |
| CF7 | NOT EXERCISED | Windows PyInstaller + RELEASE_CHECKLIST | platform (macOS auditor) |

## 3. This round

- Tip `981cc0f` (`main`); delta since 2026-12-28: +1 commit (#1393 workflow template sync only).
- Closed-core re-run: `tests/test_change_attribution_report.py` → 120 passed.
- **Coverage debt:** `N not exercised` remains 1 (CF7); unchanged since 2026-12-27 (requires Windows host).
- **Filed:** [#1396](https://github.com/stranske/Counter_Risk/issues/1396) (`10-pipeline.md` stale BLOCKER body).

## 4. Productivity verdict

Core CLI journey remains green on macOS; concentration/limit/utilization probes pass on the tip including the utilization-band rounding change in `limits.py`. Coverage debt on the Windows frozen bundle is unchanged and cannot drain off-platform. One additional dimension-audit doc hygiene issue filed where `10-pipeline.md` still narrates fixed fail-breach and dead-module defects.

## 5. Surface inventory

Unchanged vs prior round; scored 8/8 core rows; `surfaces unscored 0`.

## 6. Environment notes

Unit venv Python 3.13 at `D-audit-Counter_Risk--2026-12-29T02-35-34Z/.venv`; clone at `981cc0f`. Pytest collection 3517 tests; targeted probes only (full PR gate not re-run).