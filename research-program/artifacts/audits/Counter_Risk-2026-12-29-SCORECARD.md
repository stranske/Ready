# Scorecard — stranske/Counter_Risk — 2026-12-29 — tip ae7a356e3a0a09d8306fdc3c0e97504419409339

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
| C1–C4 | WORKS | `counter-risk run --fixture-replay --config config/fixture_replay.yml --output-dir <unit>/run-out` → MOSERS trio + historical trio + PPTX + `manifest.json` | deliverables present; distinct `--report-date-override` values produce distinct run dirs (fixture-replay keeps config `as_of_date` authoritative on manifest) |
| C5 | WORKS | `pytest tests/test_dates.py` → 55 passed | report-date matrix |
| C3 | WORKS | `pytest tests/compute/test_concentration_metrics.py -k absolute_magnitude` → passed | mixed-sign magnitudes |
| C2 | WORKS | `pytest tests/compute/test_limits.py -k percent_of_total` → 7 passed; `tests/compute/test_limit_utilization.py` → 15 passed | scoped denominators; utilization bands |
| CF2 | PARTIAL | `pytest tests/test_cli_coverage_round.py -k headless` → 4 passed | interactive Tk not driven on macOS |
| CF6 | WORKS | `pytest tests/test_runner_workbook.py` → 20 passed | OOXML/VBA map |
| CF7 | NOT EXERCISED | Windows PyInstaller + RELEASE_CHECKLIST | platform (macOS auditor) |

## 3. This round

- Tip `ae7a356` (`main`); delta since 2026-12-29 morning audit (`981cc0f`): +1 commit (#1399 dev-tool version sync from Workflows only).
- Frozen-path regression: `pytest tests/pipeline/test_frozen_runtime_config.py` → 5 passed.
- Closed-core re-run: `pytest tests/test_change_attribution_report.py` → 120 passed; `tests/docs/` → 11 passed (includes `test_pipeline_audit_doc_does_not_claim_superseded_blockers` after #1396).
- **Coverage debt:** `N not exercised` remains 1 (CF7); unchanged since 2026-12-27 (requires Windows host).
- **Issues filed this unit:** 0 (open [#1387](https://github.com/stranske/Counter_Risk/issues/1387) still tracks stale `23-windows-readiness.md` body; no new dimension-1–3 defect verified on tip).

## 4. Productivity verdict

Core CLI journey remains green on macOS at the post-#1399 tip. The refill trigger’s coverage debt (CF7) cannot drain in this environment; dimensions 1–3 did not surface a new filable runtime or wiring defect beyond work already on the board. Next measurable drain: Windows release verification per `docs/RELEASE_CHECKLIST.md` or an owner-accepted cross-platform proxy that scores CF7 without claiming full operator release.

## 5. Surface inventory

Unchanged vs `Counter_Risk-2026-12-29-surface-inventory.txt`; scored 8/8 core rows; `surfaces unscored 0`.

## 6. Environment notes

Unit venv Python 3.13.13 at `D-audit-Counter_Risk--2026-12-29T14-44-22Z/.venv`; clone at `ae7a356`. Pytest collection 3518 tests (+1 since `981cc0f`). Targeted probes and `test_run_pipeline` subset (238 passed, `not slow`) — full PR gate not re-run locally.