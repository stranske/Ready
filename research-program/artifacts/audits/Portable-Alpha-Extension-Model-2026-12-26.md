Scorecard: 2 work / 4 partial / 0 broken / 0 fabricated / 0 not exercised of 6; journey: passes via baseline adapter F1/F2 and CLI `pa run` Excel on bundled sample, stops at optional Kaleido/Chromium PNG in local audit env; surfaces unscored 0; closed-still-broken 0
Forward half: separate review, see forward-status
Phase 3 candidates: 5

## Run report — Track D refill (2026-12-26)

**Repo:** [stranske/Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model)  
**Tip:** `81ed385de347eeb77525739782adb9c805bc4002` (one commit since 2026-11-24 scorecard: first-run `--packet` run-diff guard, #2651)  
**Unit:** `D-audit-Portable-Alpha-Extension-Model--2026-12-26T14-00-42Z`  
**Issues filed this round:** 0 (verified open backlog covers live defects)

### Phase 1 — Orient

- Pytest collect: 2505/2509 (4 deselected).
- CI on `main`: recent workflow conclusions success (e.g. Agents PR Health 2026-12-26).
- Surface inventory: unchanged vs `2026-11-24-surface-inventory.txt` (15 surfaces).
- Golden tutorials: 11/11 passed (`tests/golden/`).

### Phase 1.5 — Scorecard

| id | score | how exercised | varying-input |
|---|---|---|---|
| F1 | WORKS | `tests/baseline/adapter.run` with `theta_extpa` 0.2 vs 0.8; CLI `pa run` → Excel | ExternalPA `terminal_AnnReturn` Δ ≈ 0.00585 |
| F2 | WORKS | CLI `pa run --mode alpha_shares` | 187 grid points completed |
| F3 | PARTIAL | Excel OK; PNG not asserted (Plotly `<7` pin; local Kaleido/Chromium) | — |
| F4 | PARTIAL | Wizard journey tests (AppTest); not browser-driven | — |
| F5 | PARTIAL | `tests/test_scenario_grid.py` (11 passed) | grid tests vary capital/theta |
| F6 | PARTIAL | `tests/test_stress_lab.py` including preset sensitivity | preset metric deltas asserted in tests |

**Closed-issue re-runs:** #2280 (InternalPA capital scaling) — **does not reproduce** on tip (returns 0.00266 vs 0.01674 for scaled totals). #2534 regime disclaimer — closed; `pa_core/reporting/disclaimers.py` matches README regime text.

### Dimensions 1–3 (defect scan)

**D1 (code quality):** Targeted pytest batches green (`test_cli_packet_diff`, `test_export_backend`, `test_sweep_config`, baseline directional 13/13). One local-only failure in `test_wizard_run_request_cleared_when_leaving_step_5` from host `pyarrow` requiring NumPy 2.x while anaconda has 1.26.4 — **not attributed to repo** (CI pins env).

**D2 (duplication):** No new consolidation candidates beyond known shared CSV readers on dashboard pages (same defect class as open #2664).

**D3 (wiring / output):**

| candidate | verdict | notes |
|---|---|---|
| C1 Grid/Stress index column | **keep — already filed** | Reproduced on tip: `6_Stress_Lab.py:38-46` reads first numeric column → DivYield not `Monthly_TR`; open [#2664](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2664) |
| C2 CLI prior workbook resolution | **keep — already filed** | `pa_core/cli.py:1052` still prefers `cli_args.output`; open [#2619](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2619) |
| C3 `model_copy` theta in probe | **drop** | Misleading probe; `model_validate` path (baseline adapter) shows F1 WORKS |
| C4 `Scenario.sleeves` unwired | **drop** | Acknowledged limitation (`pa_core/schema.py:156-161`, README); not a new defect |
| C5 README i.i.d. vs regimes | **drop** | Regime text aligned with code/disclaimers post-#2534; i.i.d. caveat is separate documented limitation |

### Issues filed

None — both verified P1 wiring defects already on open issues ([#2664](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2664), [#2619](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2619)). Tracker-only open: #2662, #1958, #1707.

### Artifacts

- Canonical: `Code/Audits/Portable-Alpha-Extension-Model/2026-12-26-{SCORECARD,audit-run}.md`
- Evidence: unit scratch `scratch/evidence/` (probes, CLI run log)
- Prior scorecard: `2026-11-24-SCORECARD.md` (32d stale trigger per `audit-refill.md`)

### Confidence

High on scorecard F1/F2 and on dedup to #2664/#2619. Medium that no additional P1 hides in dashboard pages not covered by page tests — supply refill satisfied by reaffirming open agent-ready backlog, not by duplicating filings.