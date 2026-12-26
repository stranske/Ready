# Scorecard — stranske/Trend_Model_Project — 2026-12-26 — tip 9a9e83b7595b7ff982a49dbcd5b7cdf85fcd1400
Scorecard: 4 work / 0 partial / 0 broken / 0 fabricated / 0 not exercised of 4; journey: passes; surfaces unscored 0; closed-still-broken 0.

## 1. Purpose and core functions

| id | core function | entry point | expected outcome | source |
|---|---|---|---|---|
| C1 | Run trend model; ranked holdings and portfolio metrics | `trend run -c config/demo.yml -i demo/demo_returns.csv` | Summary table + structured log | docs/PRODUCT_CONTRACT.md |
| C2 | Export deliverables (HTML/CSV/JSON/XLSX) | `trend report -c config/demo.yml -i demo/demo_returns.csv --out DIR` | HTML with holdings and Performance by Regime | contract |
| C3 | Config/data changes move results consistently | `tests/test_multi_period_regime_wiring.py::test_multi_period_lookback_reaches_labels_selection_and_regime_report`; `tests/test_volatility_settings_wiring.py::test_vol_adjust_enabled_changes_scaling` | Metrics/selection respond to lookback and vol_adjust | contract |
| C4 | Regime-enabled exports include Performance by Regime | `tests/test_multi_period_regime_exports.py` | Regime section in exports | contract |

## 2. Live exercise results

| id | score | how exercised | varying-input check |
|---|---|---|---|
| C1 | WORKS | `uv run trend run -c config/demo.yml -i demo/demo_returns.csv` on tip | Demo run completed; User Weight row and regime All 1.5% CAGR printed |
| C2 | WORKS | `trend report` → scratch HTML + report_out artifacts | `Performance by Regime` present once in HTML |
| C3 | WORKS | pytest wiring tests (4 passed) | lookback test moves labels/selection; vol_adjust test mean scale factor differs enabled vs disabled |
| C4 | WORKS | `test_multi_period_regime_exports.py` (3 tests in module) | regime HTML section asserted in tests |

## 3. Audit rounds on this repo

| date | source | exercised | issues filed |
|---|---|---|---|
| 2026-11-25 | Track D | C1–C4 | 0 |
| 2026-12-26 | Track D (this round) | C1–C4 | 0 (dedup #6363, #6365) |

## 4. Core function × audit matrix

All four WORKS today. No closed-as-fixed still broken (re-probed #6127 store_paths: now explicitly rejected in `monte_carlo/scenario.py:429`).

## 5. Productivity verdict

Tip moved one commit since 2026-11-25 (`9a9e83b` MC risk-free preflight, #6356). Core CLI journey and contract probes remain green. Open agent-ready defects on rank risk-free wiring (#6363) and constraint group schema (#6365) were verified on tip but not re-filed.

## 6. Surface inventory and coverage

Scored 4 / 4; unscored 0. Inventory unchanged vs 2026-11-25 (see `Trend_Model_Project-2026-12-26-surface-inventory.txt`).

## 7. Environment notes

Clone `@ 9a9e83b` on `main`. `pytest --collect-only`: 7433 tests. FastAPI OpenAPI inventory skipped in this pass (`fastapi` optional extra not installed in uv env); routes read from `src/trend_analysis/api_server/__init__.py`. CLI emits benign `run_id` setattr warning on Pydantic config (`src/trend/commands/report_export.py:191`).