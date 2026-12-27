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

Interior (scored this round): `mapping_diff_report` — WORKS on fixture manifest (empty diff sections).

## 2. Live exercise results

| id | score | how exercised | varying-input |
|---|---|---|---|
| C1–C4 | WORKS | `counter-risk run --fixture-replay --config config/fixture_replay.yml --output-dir /tmp/cr-audit-20261227` → MOSERS trio + historical trio + PPTX + `manifest.json` (`mode: fixture_replay`, `as_of_date: 2025-12-31`) | fixture-replay deliverables |
| C5 | WORKS | `pytest tests/test_dates.py` → 55 passed | report-date matrix in suite |
| C3 varying | WORKS | inline probe: concentrated HHI 0.20625 vs even 0.20 on synthetic notionals | determinants move output |
| C2 | WORKS | `pytest tests/compute/test_limits.py -k percent_of_total` → 7 passed | denominator scoping |
| CF2 | PARTIAL | `pytest tests/test_cli_coverage_round.py -k headless` → 4 passed; interactive Tk not driven on macOS | headless surfaces `error_message` / `format_gui_run_failure` |
| CF6 | WORKS | `pytest tests/test_runner_workbook.py` → 20 passed | OOXML/VBA map |
| CF7 | NOT EXERCISED | Windows PyInstaller + RELEASE_CHECKLIST click-test | platform |
| mapping_diff | WORKS (interior) | `mapping_diff_report --registry config/name_registry.yml --manifest-json /tmp/cr-audit-20261227/manifest.json` | n/a |

## 3. This round

- Tip `90eb13bd` (`main`); delta since 2026-11-26 scorecard: +1 commit — PR #1347 historical workbook basename collision guard (`src/counter_risk/outputs/historical_workbook.py:46-80`).
- Fifteen P1/P2 issues filed and closed 2026-12-20–26 (change_attribution, limits, euro-format warnings, limit_utilization, etc.); open agent-ready backlog at round start was 0 (trackers #724, #499 only).
- Closed-issue re-runs: #1370 change_attribution reproduction → fixed on tip; #1353 euro-format probe + `test_fcm_totals_warn_on_euro_number_format` → fixed; #1274 doc bullets updated in `docs/audit/REMAINING_WORK.md`.
- PR-gate analogue: `pytest -m "not slow and not release"` → **3388 passed**, 7 failed (local `sitecustomize`/missing-`gh` release-bundle tests; same class as 2026-11-26; CI on recent `main` pushes green).

## 4. Productivity verdict

The December wave closed the highest-risk wiring defects (change_attribution basis, limit scope, euro-format data-quality, historical variant collisions). Maintainer CLI journey still passes; the remaining coverage debt is Windows frozen-bundle verification (CF7), unchanged since prior scorecards.

## 5. Surface inventory

`2026-11-26-surface-inventory.txt` unchanged; scored 8/8 core rows + interior `mapping_diff_report` exercised.

## 6. Environment notes

Python 3.13 venv at `/tmp/cr-audit-venv`; macOS; no Windows/COM. Shallow checkout at `90eb13bd` only.