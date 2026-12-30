# Scorecard — stranske/Counter_Risk — 2026-12-30 — tip 82ea63439b31c7125ba151ef1a3482267629c587

Scorecard: 6 work / 2 partial / 0 broken / 0 fabricated / 0 not exercised of 8; journey: passes; surfaces unscored 0; closed-still-broken 0.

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
| C1–C4 | WORKS | `counter-risk run --fixture-replay --config config/fixture_replay.yml --output-dir <unit>/run-out` → MOSERS trio + historical trio + PPTX + `manifest.json` | deliverables present |
| C5 | WORKS | `pytest tests/test_dates.py` → 55 passed | report-date matrix |
| C3 | WORKS | `pytest tests/compute/test_concentration_metrics.py -k absolute_magnitude` → 1 passed | mixed-sign magnitudes |
| C2 | WORKS | `pytest tests/compute/test_limits.py -k percent_of_total` → 7 passed | scoped denominators |
| CF2 | PARTIAL | `pytest tests/test_cli_coverage_round.py -k headless` → 4 passed | interactive Tk not driven on macOS |
| CF6 | WORKS | `pytest tests/test_runner_workbook.py` → 20 passed | OOXML/VBA map |
| CF7 | PARTIAL | `pytest tests/test_release_bundle.py` + frozen-path probes (`test_frozen_registry_resolution…`, `test_cli_dry_run_discovery_resolves_relative_config_under_frozen_bundle_root`) → 26 passed | full `RELEASE_CHECKLIST` on Windows not run |
| mapping_diff | WORKS (prior round) | — | n/a |

## 3. This round

- Tip `82ea634` (`#1401` Cash repo offsetting fix); delta since 2026-12-28: one application commit plus doc/test hardening already on main.
- Closed-core re-run: `tests/pipeline/test_run_pipeline.py::test_offsetting_cibc_repo_cash_is_not_dropped` → passed.
- **Coverage debt:** `N not exercised` reduced from 1 to 0 by scoring CF7 PARTIAL (frozen-path simulation on macOS); Windows manual checklist remains the CF7 gap.
- **Filed:** [#1404](https://github.com/stranske/Counter_Risk/issues/1404) (langsmith_fleet doc omits `concentration-metrics` operation).

## 4. Productivity verdict

Maintainer CLI journey stays green on macOS; #1401 closes a real repo-cash reconciliation edge case with a named regression test. Doc guard tests (`tests/docs/test_audit_log_historical.py`) stay green after the December doc refresh. Refill filed one verified documentation defect for fleet operators. Windows bundle end-to-end verification remains operator-handoff work outside this platform.

## 5. Surface inventory

Unchanged vs `2026-12-28-surface-inventory.txt`; scored 8/8.

## 6. Environment notes

Unit venv under `unitdirs/D-audit-Counter_Risk--2026-12-30T02-53-13Z/.venv`; clone at `82ea634`. PR-gate collection 3423 tests (`not slow and not release`).