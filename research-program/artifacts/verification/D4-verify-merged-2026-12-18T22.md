# Merged implementation verification — D4-verify-merged-2026-12-18T22

Checked **2026-12-18 ~22:30–22:45 UTC**. Discovery window: merges on `stranske/*` lane repos at or after **2026-12-17T10:29:54Z** (36 h before run start), excluding `stranske/Orchestrator`. Skipped template-sync (`chore: sync workflow templates`), Renovate bulk (`Update non-major updates`), and dependency-only merges. **Twenty** substantive or repair PRs verified (API budget cap); **0** `PARTIAL` / **0** `NOT IMPLEMENTED`. **Confidence:** high on squash-diff evidence and named regression tests; moderate on deliberate-break reruns (relied on in-diff break tests and PR-recorded evidence, not independently re-run locally).

| Repo | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|------|-----|-------|---------|----------------|-----------------|
| [Manager-Database](https://github.com/stranske/Manager-Database) | [#2044](https://github.com/stranske/Manager-Database/pull/2044) | [#2041](https://github.com/stranske/Manager-Database/issues/2041) | **VERIFIED** | — | — |
| [Inv-Man-Intake](https://github.com/stranske/Inv-Man-Intake) | [#1181](https://github.com/stranske/Inv-Man-Intake/pull/1181) | [#1179](https://github.com/stranske/Inv-Man-Intake/issues/1179) | **VERIFIED** | — | — |
| [Pension-Data](https://github.com/stranske/Pension-Data) | [#1126](https://github.com/stranske/Pension-Data/pull/1126) | [#1125](https://github.com/stranske/Pension-Data/issues/1125) | **VERIFIED** | — | — |
| [Counter_Risk](https://github.com/stranske/Counter_Risk) | [#1330](https://github.com/stranske/Counter_Risk/pull/1330) | [#1328](https://github.com/stranske/Counter_Risk/issues/1328) | **VERIFIED** | — | — |
| [Trend_Model_Project](https://github.com/stranske/Trend_Model_Project) | [#6328](https://github.com/stranske/Trend_Model_Project/pull/6328) | [#6322](https://github.com/stranske/Trend_Model_Project/issues/6322) | **VERIFIED** | — | — |
| [Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model) | [#2598](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2598) | [#2597](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2597) | **VERIFIED** | — | — |
| [Manager-Database](https://github.com/stranske/Manager-Database) | [#2046](https://github.com/stranske/Manager-Database/pull/2046) | [#2040](https://github.com/stranske/Manager-Database/issues/2040) | **VERIFIED** | — | — |
| [Counter_Risk](https://github.com/stranske/Counter_Risk) | [#1332](https://github.com/stranske/Counter_Risk/pull/1332) | [#1327](https://github.com/stranske/Counter_Risk/issues/1327) | **VERIFIED** | — | — |
| [Manager-Mosaic](https://github.com/stranske/Manager-Mosaic) | [#247](https://github.com/stranske/Manager-Mosaic/pull/247) | [#245](https://github.com/stranske/Manager-Mosaic/issues/245) | **VERIFIED** | — | — |
| [Manager-Mosaic](https://github.com/stranske/Manager-Mosaic) | [#246](https://github.com/stranske/Manager-Mosaic/pull/246) | [#244](https://github.com/stranske/Manager-Mosaic/issues/244) | **VERIFIED** | — | — |
| [Manager-Database](https://github.com/stranske/Manager-Database) | [#2045](https://github.com/stranske/Manager-Database/pull/2045) | [#2039](https://github.com/stranske/Manager-Database/issues/2039) | **VERIFIED** | — | — |
| [Counter_Risk](https://github.com/stranske/Counter_Risk) | [#1333](https://github.com/stranske/Counter_Risk/pull/1333) | [#1328](https://github.com/stranske/Counter_Risk/issues/1328) | **VERIFIED** | — | — |
| [Trend_Model_Project](https://github.com/stranske/Trend_Model_Project) | [#6329](https://github.com/stranske/Trend_Model_Project/pull/6329) | [#6325](https://github.com/stranske/Trend_Model_Project/issues/6325) | **VERIFIED** | — | — |
| [Counter_Risk](https://github.com/stranske/Counter_Risk) | [#1331](https://github.com/stranske/Counter_Risk/pull/1331) | [#1329](https://github.com/stranske/Counter_Risk/issues/1329) | **VERIFIED** | — | — |
| [Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model) | [#2599](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2599) | [#2597](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2597) | **VERIFIED** | — | — |
| [Trend_Model_Project](https://github.com/stranske/Trend_Model_Project) | [#6327](https://github.com/stranske/Trend_Model_Project/pull/6327) | [#6323](https://github.com/stranske/Trend_Model_Project/issues/6323) | **VERIFIED** | — | — |
| [Pension-Data](https://github.com/stranske/Pension-Data) | [#1128](https://github.com/stranske/Pension-Data/pull/1128) | [#1125](https://github.com/stranske/Pension-Data/issues/1125) | **VERIFIED** | — | — |
| [Manager-Database](https://github.com/stranske/Manager-Database) | [#2043](https://github.com/stranske/Manager-Database/pull/2043) | [#2042](https://github.com/stranske/Manager-Database/issues/2042) | **VERIFIED** | — | — |
| [Ready](https://github.com/stranske/Ready) | [#776](https://github.com/stranske/Ready/pull/776) | [#775](https://github.com/stranske/Ready/issues/775) | **VERIFIED** | — | — |
| [Manager-Database](https://github.com/stranske/Manager-Database) | [#2047](https://github.com/stranske/Manager-Database/pull/2047) | [#2039](https://github.com/stranske/Manager-Database/issues/2039) | **VERIFIED** | — | — |

## Per-PR evidence (abbreviated)

### Manager-Database #2044 / #2041 — merge `233388eb0e7e`

Multi-manager RAG filter: `chains/rag_search.py` passes `manager_ids` into `search_documents`; `embeddings.py` filters and dedupes; `api/chat.py` normalizes ID sets. Tests in `tests/test_rag_search_chain.py` and `tests/test_embeddings.py` cover two-manager, shared-document, single-manager, and unfiltered paths. Not belt-only.

### Inv-Man-Intake #1181 / #1179 — merge `6ed1677ecf0c`

`pptx_primary.py` resolves presentation order; headless ingest uses ordered slides. Regression tests: `test_pptx_extract_follows_presentation_order_and_excludes_unreferenced_slides`, `test_ingest_pptx_reordered_presentation_aligns_field_image_and_return_citations`, image extractor order tests. Substantive production + gate tests (not filename-sort stub).

### Pension-Data #1126 / #1125 — merge `36b8ec30b450`

`authority_resolution_consistency_errors` applied in `ops/foundation.py` before ingestion and in `coverage/readiness.py` for blocker reasons. E2E `test_fixture_pipeline_contradictory_third_party_available_official_is_not_extraction_ready` and readiness tests. Bootstrap marker present but diff is substantive (not ledger-only).

### Counter_Risk #1330 / #1328 — merge `b4afc0c4d068`

Per-row `source_evidence` via `parse_fcm_totals_with_row_evidence`; pipeline uses row locators in `manifest_top_exposure` instead of label-only map. `test_repeated_labels_keep_their_workbook_rows_after_overlay_and_ranking` is substantive.

### Trend_Model_Project #6328 / #6322 — merge `22522926ab41`

`turnover_cap_down` enforced with `evaluation: single_period`, prior holdings in `tests/baseline/harness.py`, strict `direction: decrease`, coverage manifest dispositions. Single-period cap exercised through harness → pipeline (no `api.py` edit; existing cap path). `test_scenario_dispositions` and directional harness wiring in diff.

### Portable-Alpha-Extension-Model #2598 / #2597 — merge `c2573f7cd690`

Baseline adapter records derived `ActiveExt.extra.active_share`; scenario `active_share_up_raise_te` enforced with funded TE comparison tests (`test_active_share_derived_read`, directional strict-increase assertion). Coverage manifest updated from report-only to enforced.

### Manager-Database #2046 / #2040 — merge `5adbe473e06a`

CLI `python -m etl.attribution_flow` persists fixture attribution; `test_cli_attribution_persists_fixture_summary` + `test_cli_attribution_readback_requires_persistence` (deliberate suppress persistence). Design doc documents readback API path.

### Counter_Risk #1332 / #1327 — merge `2f01aba256d2`

`run.py` sets orphan override severity `fail` under strict policy and blocks overlay before merge. Named tests `test_orphan_repo_cash_override_strict_fails_before_updating_totals`, warn path, and existing-counterparty strict control.

### Manager-Mosaic #247 / #245 — merge `4cf8378f8a84`

`model.py` / `thesis.py` reject blank periods; monitoring identifies blank periods with evidence. Tests across `test_model_validation.py`, `test_discrepancy_detection.py`, `test_thesis_monitoring.py` in diff.

### Manager-Mosaic #246 / #244 — merge `131b03f18757`

Mention period range validation in model + payload validators with parity tests (`test_mention_period_range_parity`, inclusive endpoint parametrization).

### Manager-Database #2045 / #2039 — merge `3c5410e5eaee`

Audit inventory + `tests/test_design_doc_claims_audit.py` extensions record F22-R2 conviction replay identity, snapshot workflow disposition, and live verification gaps per acceptance (documentation + structured tests, not empty checklist).

### Counter_Risk #1333 / #1328 — merge `15caaffac4e5`

Closer repair on #1328: `manifest_top_exposure` handles NaN/None evidence; test stub DataFrame supports per-row `source_evidence`; `test_manifest_top_exposure_nan_source_evidence_yields_null_coordinates`. Closes gap after #1330; no closingIssuesReference on PR.

### Trend_Model_Project #6329 / #6325 — merge `ea10dbdb72d1`

Monte Carlo scenario YAMLs wire demo risk-free inputs; registry/docs/cli tests in diff for `risk_free` / demo scenario presets.

### Counter_Risk #1331 / #1329 — merge `e5505494d132`

`historical_update.py` date-aware WAL trim; `tests/writers/test_historical_update_boundaries.py` and `-k wal` regression cases.

### Portable-Alpha-Extension-Model #2599 / #2597 — merge `957fb3d49d68`

Closer repair: formatting/assertion hygiene in baseline tests only; substantive behavior landed in #2598.

### Trend_Model_Project #6327 / #6323 — merge `8837263c094e`

`monte_carlo/runner.py` annualizes at evaluated return frequency; `tests/monte_carlo/test_runner.py` monthly vs daily controls.

### Pension-Data #1128 / #1125 — merge `cd61384e61b7`

Readiness `_select_resolution_record` prefers consistency-clean records over contradictory `available_official`; tests for plan-year tie-break scenarios. Repair atop #1126.

### Manager-Database #2043 / #2042 — merge `4b416d88c02d`

`diff_holdings.py` drops `julianday` for instant compare; adjacent-microsecond filing authority tests + deliberate-break plugin `tests/_issue_2042_julianday_pytest_plugin.py`.

### Ready #776 / #775 — merge `bee4141ad218`

New `scripts/check_programme_status.py` + `tests/test_programme_status_consistency.py` including `test_paired_status_swap_fails_despite_unchanged_totals`; subprocess smoke on script.

### Manager-Database #2047 / #2039 — merge `e86b63740bc4`

Closer repair: extends design-doc / alert-dispatch audit assertions (`tests/test_design_doc_claims_audit.py`, behavioral claims audit doc). Complements #2045.

## Belt ledger / Workflows#3391

No merge in the verified set was ledger-only (`.agents/issue-*-ledger.yml` only). No false `status: done` on ledger-only commits observed.

## Reproduction / core functions

None of the twenty linked issues contained a `Reproduction:` block or a named core-function scorecard target in the issue body. No reopen or scorecard re-drive required.

## Deferred (same window, budget cap)

Not verified this run (resume oldest-first after ledger): [Workflows#5958](https://github.com/stranske/Workflows/pull/5958) (#5957), [Travel-Plan-Permission#1836](https://github.com/stranske/Travel-Plan-Permission/pull/1836) (#1831), [#1834](https://github.com/stranske/Travel-Plan-Permission/pull/1834) (#1833), [#1838](https://github.com/stranske/Travel-Plan-Permission/pull/1838) (#1832), [Inv-Man-Intake#1182](https://github.com/stranske/Inv-Man-Intake/pull/1182) (#1180), [Pension-Data#1127](https://github.com/stranske/Pension-Data/pull/1127) (#1124), [Trend_Model_Project#6326](https://github.com/stranske/Trend_Model_Project/pull/6326) (#6324).

## Not performed: outside this offload's permissions

Per **OFFLOAD WORKSPACE RULES**, this synchronous offload must not post GitHub comments, reopen issues, edit labels, or merge/close PRs. If a future issue carries `Reproduction:` and the defect still reproduces on merged tip, a lane would run:

- `gh issue comment <N> -R stranske/<Repo> --body "<transcript>"`
- `gh issue reopen <N> -R stranske/<Repo>`

…and optionally re-drive a named core function via `reference/product-scorecard.md`. **Not applicable this run** (no `Reproduction:` blocks). The unit brief authorizes `gh issue create` for PARTIAL/NOT IMPLEMENTED; none filed (all VERIFIED).

## Calibration

**Would change a verdict:** mandatory `Reproduction:` still failing on current `main`; a squash diff that only satisfies acceptance via vacuous tests; belt ledger marking tasks `done` with ledger-only commits (report to Workflows#3391).

**Unverified locally:** full Gate/`Python CI` check-rollups on merge commits (API returned null names for several PRs); deliberate-break steps were inferred from in-diff break tests and documented PR evidence, not re-run in this unit.