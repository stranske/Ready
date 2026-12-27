# Scorecard — stranske/Counter_Risk — 2026-12-27 — tip 90eb13bd9aa466684fa2194131498b9b5fbf58f7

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

Interior (scored): `mapping_diff_report` — WORKS on fixture manifest.

## 2. Live exercise results

| id | score | how exercised | varying-input |
|---|---|---|---|
| C1–C4 | WORKS | `counter-risk run --fixture-replay --config config/fixture_replay.yml` → MOSERS trio + historical trio + PPTX + `manifest.json` | deliverables present under unit `run-out/` |
| C5 | WORKS | `pytest tests/test_dates.py` → 55 passed | report-date matrix |
| C3 | WORKS | `compute_concentration_metrics` probe: HHI 1.0 vs 0.25 concentrated/even | determinants move |
| C2 | WORKS | `pytest tests/compute/test_limits.py -k percent_of_total` → 7 passed | scoped denominators |
| CF2 | PARTIAL | `pytest tests/test_cli_coverage_round.py -k headless` → 4 passed | interactive Tk not driven on macOS |
| CF6 | WORKS | `pytest tests/test_runner_workbook.py` → 20 passed | OOXML/VBA map |
| CF7 | NOT EXERCISED | Windows PyInstaller + RELEASE_CHECKLIST | platform |
| mapping_diff | WORKS (interior) | CLI available; fixture manifest from journey run | n/a |

## 3. This round

- Tip `90eb13bd` (`main`); delta since 2026-11-26: +1 commit (#1347 historical workbook basename collision guard at `src/counter_risk/outputs/historical_workbook.py:46-80`).
- PR-gate analogue: `pytest -m "not slow and not release"` → **3388 passed**, 7 failed (local `sitecustomize` / missing-`gh` release-bundle tests; same class as prior rounds).
- `tests/test_change_attribution_report.py` → 116 passed; closed #1370 reproduction class not closed-still-broken.
- **Filed:** [#1375](https://github.com/stranske/Counter_Risk/issues/1375) (P2 stale body in `docs/audit/20-functionality-wiring.md`).

## 4. Productivity verdict

December defect wave left core CLI journey green on macOS; coverage debt remains CF7 Windows verification only. One interior docs defect filed where historical banner did not prevent false BLOCKER wiring claims.

## 5. Surface inventory

Unchanged vs `2026-11-26-surface-inventory.txt`; scored 8/8.

## 6. Environment notes

Unit venv Python 3.13.13; clone at `90eb13bd`. Independent re-run of scorecard probes (attempt 3 unit `D-audit-Counter_Risk--2026-12-27T14-14-24Z`).