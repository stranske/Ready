Scorecard: 4 work / 0 partial / 0 broken / 0 fabricated / 0 not exercised of 4; journey: passes; surfaces unscored 0; closed-still-broken 0.
Forward half: separate review, see forward-status
Phase 3 candidates: 5
Issues filed this round: 0 (verified findings dedup to open #6363, #6365)

## Run report (Track D — 2026-12-26)

**Repo:** stranske/Trend_Model_Project  
**Tip audited:** `9a9e83b7595b7ff982a49dbcd5b7cdf85fcd1400` (single commit since 2026-11-25 scorecard: #6356 MC risk-free preflight)  
**Auditor:** Cursor composer (unit D-audit-Trend_Model_Project--2026-12-26T01-53-34Z)

### Phase 0–1
- Scope from dossier + `docs/PRODUCT_CONTRACT.md` (4 core functions). Excluded `.github` vendored Workflows sync and archive notebooks from defect filing.
- Orientation: ~7433 tests collected; `trend --help` subcommands unchanged vs 2026-11-25; default branch `main` at tip.

### Phase 1.5 — Scorecard
- Full scorecard: `artifacts/audits/Trend_Model_Project-2026-12-26-SCORECARD.md` (mirror under `Code/Audits/Trend_Model_Project/2026-12-26-SCORECARD.md`).
- Primary journey: `config/demo.yml` + `demo/demo_returns.csv` → `trend run` → `trend report` HTML with regime section — passes.
- Surface inventory diff: unchanged (`Trend_Model_Project-2026-12-26-surface-inventory.txt`).

### Dimensions 1–3 (summary)
| Dimension | Highlights |
|---|---|
| D1 Code quality | No new BLOCKER beyond issues already open. CLI logs warning when `setattr(cfg, "run_id", …)` fails on Pydantic config (`src/trend/commands/report_export.py:189-193`) — noise only; `working_run_id` still derives id from inputs (`src/trend_analysis/util/hash.py:113-131`). |
| D2 Duplication | No new consolidation targets filed; engine monolith and dual harness remain known debt in dossier. |
| D3 Wiring / output | Re-verified #6363 on tip: `rank_select_funds` with `risk_free` series differs from `_path_metric_series` scores (max Δ≈10.9 in probe) but selection unchanged — root cause `WindowMetricBundle.ensure_metric` compute lambda at `src/trend_analysis/core/rank_selection.py:203` omits `risk_free_override`. Re-verified #6365: JSON schema `portfolio.constraints.groups` rejects real asset keys (`additionalProperties: false`, only FundA–D placeholders in `config.schema.json:1057-1096`). |

### Phase 3 — Adversarial verification (5 candidates)

| key | claim | disposition |
|---|---|---|
| C1 | Rank Sharpe ignores series risk-free when metric bundle is built | **KEEP — already open [#6363](https://github.com/stranske/Trend_Model_Project/issues/6363)** |
| C2 | Documented `portfolio.constraints.groups` cannot validate for real fund names; optimizer fallback drops caps | **KEEP — already open [#6365](https://github.com/stranske/Trend_Model_Project/issues/6365)** |
| C3 | `run_id` cannot attach to Pydantic `Config` (warning each `trend run`) | DROP — no downstream breakage; only `hash.working_run_id` reads `cfg.run_id` |
| C4 | CLI table title always "Vol-Adj Trend Analysis" with `vol_adjust.enabled: false` | DROP — legacy product branding in `src/trend_analysis/export/__init__.py:930`; not a functional regression |
| C5 | MC `outputs.store_paths` inert | DROP — closed #6127; now rejected at `src/trend_analysis/monte_carlo/scenario.py:429` |

### Phase 4 — Filing
- **0 new issues filed.** Open agent-ready backlog already includes the two verified P1 wiring defects above; filing duplicates would violate dedup.
- After filing round: N/A (no creates). Format guard: N/A.

### Phase 5 — Continuity
- Scorecard headline recorded in `Code/Audits/Trend_Model_Project/2026-12-26-SCORECARD.md` and unit OUT.
- Prior scorecard 2026-11-25 (`9b7a7d4…`) superseded for Track D refill trigger.

### Closed-issue re-probes
- #6127 `store_paths`: not still broken (explicit rejection + tests in `tests/monte_carlo/test_output_store_paths.py`).

## Issues filed
None (this round).

## Open agent-ready defects confirmed on tip (not re-filed)
- https://github.com/stranske/Trend_Model_Project/issues/6363 — rank selection / risk-free series
- https://github.com/stranske/Trend_Model_Project/issues/6365 — constraint groups schema vs runtime