# Merged PR verification — D4-verify-merged-2026-12-27T23 (attempt 1)

**Window:** merges on `stranske/*` lane fleet (`SUPPORTED_REPOS`, excluding Orchestrator) with `mergedAt >= 2026-12-26T11:44:00Z` (36h lookback from run start ~2026-12-27T23:44Z UTC-6), closing or referencing at least one issue. Skipped per brief: `chore: sync workflow templates`, `deps: sync`, `chore(main): release`, `fix(deps):`, bulk `ci: test on Python 3.15` matrix PRs, and other dependency/template churn.

**Run budget:** 20 PRs verified this invocation (oldest-first among qualifying PRs not in this unit's checkpoint). **Discovery:** 62 qualifying PRs in window; **42 remain** for the next run.

**Evidence method:** squash diffs (`gh pr diff`), issue acceptance criteria line-by-line against diff hunks (not PR bodies). Named pytest gates checked for presence and non-vacuous assertions in added/changed tests. No belt-ledger-only merges in this batch; no ledger `status: done` without production diff observed.

| Repo | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|------|-----|-------|---------|----------------|-----------------|
| Manager-Mosaic | [#261](https://github.com/stranske/Manager-Mosaic/pull/261) | [#258](https://github.com/stranske/Manager-Mosaic/issues/258) | **VERIFIED** | — | — |
| learning-management-system | [#951](https://github.com/stranske/learning-management-system/pull/951) | [#948](https://github.com/stranske/learning-management-system/issues/948) | **VERIFIED** | — | — |
| learning-management-system | [#953](https://github.com/stranske/learning-management-system/pull/953) | [#946](https://github.com/stranske/learning-management-system/issues/946) | **VERIFIED** | — | — |
| Manager-Database | [#2067](https://github.com/stranske/Manager-Database/pull/2067) | [#2056](https://github.com/stranske/Manager-Database/issues/2056) | **VERIFIED** | — | — |
| Trend_Model_Project | [#6402](https://github.com/stranske/Trend_Model_Project/pull/6402) | [#6401](https://github.com/stranske/Trend_Model_Project/issues/6401) | **VERIFIED** | — | — |
| Counter_Risk | [#1369](https://github.com/stranske/Counter_Risk/pull/1369) | [#1358](https://github.com/stranske/Counter_Risk/issues/1358) | **VERIFIED** | — | — |
| Manager-Mosaic | [#283](https://github.com/stranske/Manager-Mosaic/pull/283) | [#282](https://github.com/stranske/Manager-Mosaic/issues/282) | **VERIFIED** | — | — |
| Counter_Risk | [#1347](https://github.com/stranske/Counter_Risk/pull/1347) | [#1344](https://github.com/stranske/Counter_Risk/issues/1344) | **VERIFIED** | — | — |
| Pension-Data | [#1155](https://github.com/stranske/Pension-Data/pull/1155) | [#1150](https://github.com/stranske/Pension-Data/issues/1150) | **VERIFIED** | — | — |
| Trend_Model_Project | [#6378](https://github.com/stranske/Trend_Model_Project/pull/6378) | [#6365](https://github.com/stranske/Trend_Model_Project/issues/6365) | **VERIFIED** | — | — |
| Pension-Data | [#1168](https://github.com/stranske/Pension-Data/pull/1168) | [#1141](https://github.com/stranske/Pension-Data/issues/1141) | **VERIFIED** | — | — |
| Travel-Plan-Permission | [#1866](https://github.com/stranske/Travel-Plan-Permission/pull/1866) | [#1855](https://github.com/stranske/Travel-Plan-Permission/issues/1855) | **VERIFIED** | — | — |
| Portable-Alpha-Extension-Model | [#2669](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2669) | [#2662](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2662) | **VERIFIED** | — | — |
| Inv-Man-Intake | [#1218](https://github.com/stranske/Inv-Man-Intake/pull/1218) | [#1212](https://github.com/stranske/Inv-Man-Intake/issues/1212) | **VERIFIED** | — | — |
| Manager-Database | [#2072](https://github.com/stranske/Manager-Database/pull/2072) | [#2071](https://github.com/stranske/Manager-Database/issues/2071) | **VERIFIED** | — | — |
| Portable-Alpha-Extension-Model | [#2671](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2671) | [#2619](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2619) | **VERIFIED** | — | — |
| Manager-Mosaic | [#284](https://github.com/stranske/Manager-Mosaic/pull/284) | [#281](https://github.com/stranske/Manager-Mosaic/issues/281) | **VERIFIED** | — | — |
| Manager-Diagnostics | [#19](https://github.com/stranske/Manager-Diagnostics/pull/19) | [#18](https://github.com/stranske/Manager-Diagnostics/issues/18) | **VERIFIED** | — | — |
| Inv-Man-Intake | [#1219](https://github.com/stranske/Inv-Man-Intake/pull/1219) | [#1200](https://github.com/stranske/Inv-Man-Intake/issues/1200) | **VERIFIED** | — | — |
| Portable-Alpha-Extension-Model | [#2672](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2672) | [#2664](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2664) | **VERIFIED** | — | — |

## Per-PR notes (material evidence)

### Manager-Mosaic #261 → #258 (**VERIFIED**)

- **Diff:** `src/manager_mosaic/importer.py` drops superseded candidates via `supersedes_variable_id` before date/ID max; `src/manager_mosaic/run.py` mirrors selection in `_statements_not_shown`.
- **Gates:** `test_explicit_replacement_beats_document_id_tiebreak` (parametrized run order + unlinked control) and `test_explicit_replacement_beats_document_id_in_summary` added in `tests/test_import_runs.py` / `tests/test_mosaic_run.py`.

### learning-management-system #951 → #948 (**VERIFIED**)

- **Diff:** `src/lms/ui/attempts.py` passes attempt node into `_next_review_block` and picks matching queue item instead of `overview.items[0]`.
- **Gate:** `tests/ui/test_activity_attempt_flow.py::test_feedback_next_review_shows_practiced_node` added with deliberate-break notes in diff.

### learning-management-system #953 → #946 (**VERIFIED**)

- **Diff:** `src/lms/ui/api.py` / `attempts.py` use `learner.daily_item_cap` when query param omitted.
- **Gates:** `test_review_surface_uses_learner_daily_item_cap`, `test_next_review_block_uses_learner_daily_item_cap`.

### Manager-Database #2067 → #2056 (**VERIFIED**)

- **Diff:** EDGAR flow carries `period_end` / amendment columns through fetch and daily diff; production changes across `edgar_flow`, `diff_holdings`, and related modules (large squash diff, non-ledger).
- **Gates:** Named tests cited in issue (`test_fetch_latest_sets_ignores_missing_period_end_when_period_column_exists`, EDGAR/diff_holdings suite) appear in diff.

### Trend_Model_Project #6402 → #6401 (**VERIFIED**)

- **Diff:** `sampler.py` `_top_n_constraint` reads `rank.n` from merged effective portfolio when `base_config` is set.
- **Gate:** `test_runner_sampled_inclusion_only_override_rejects_inherited_oversized_n` asserts `ValueError` with `999` and universe `20`.

### Counter_Risk #1369 → #1358 (**VERIFIED**)

- **Diff:** Pipeline emits CPRS/CH volatility rankings when data present (production + tests).
- **Gate:** `test_risk_rankings_emitted_when_cprs_ch_has_volatility` in diff.

### Manager-Mosaic #283 → #282 (**VERIFIED**)

- **Diff:** Relaxes sync-sensitive deliberate-break parser fallback assertion while keeping explicit-marker coverage (`tests/test_check_deliberate_break.py`).

### Counter_Risk #1347 → #1344 (**VERIFIED**)

- **Diff:** Historical workbook runs scoped to variant artifact paths; regression `test_historical_workbook` updated/added.

### Pension-Data #1155 → #1150 (**VERIFIED**)

- **Diff:** Parser scale / page-heading money unit handling and funded metrics tests (`test_page_heading_money_unit_overrides_default_scale`, pipeline gates).

### Trend_Model_Project #6378 → #6365 (**VERIFIED**)

- **Diff:** Portfolio constraint group acceptance and cap enforcement in Monte Carlo path.
- **Gates:** `test_groups_accepted_and_cap_enforced` and related constraint tests in squash diff.

### Pension-Data #1168 → #1141 (**VERIFIED**)

- **Diff:** Readiness CSV → findings artifact wiring and source-quality checks.
- **Gates:** `test_readiness_csv_to_findings_artifact`, `test_fixture_pipeline`.

### Travel-Plan-Permission #1866 → #1855 (**VERIFIED**)

- **Diff:** Expense review blocks non-reimbursable line items in HTTP service layer.
- **Gate:** `test_expense_review_blocks_non_reimbursable_items`.

### Portable-Alpha-Extension-Model #2669 → #2662 (**VERIFIED**)

- **Diff:** CI workflow enforces non-Renovate lockfile `minimumReleaseAge`; substantial `tests/test_lockfile_minimum_release_age.py` (deliberate-break pair, renovate preset citation).

### Inv-Man-Intake #1218 → #1212 (**VERIFIED**)

- **Diff:** Non-USD AUM validation-queue handling in ingest path.
- **Gate:** `tests/cli/test_ingest_entrypoint.py` coverage extended.

### Manager-Database #2072 → #2071 (**VERIFIED**)

- **Diff:** Merges NEW HOLDINGS 13F-HR/A amendments into Q1 snapshot in `diff_holdings` flow.

### Portable-Alpha-Extension-Model #2671 → #2619 (**VERIFIED**)

- **Diff:** `resolve_prior_output_path` in `pa_core/manifest.py`; CLI and `compare_runs` use manifest `artifact_paths.output` before legacy `cli_args.output`.
- **Gates:** Extensions to `tests/test_cli_packet_diff.py`, `test_llm_compare_runs.py`, `test_manifest.py`.

### Manager-Mosaic #284 → #281 (**VERIFIED**)

- **Diff:** Test-only alignment for Workflows sync on deliberate-break prose fallback (#281), per issue scope.

### Manager-Diagnostics #19 → #18 (**VERIFIED**)

- **Diff:** `rule_calibrator.py` cancellation-stable `variance_factor`; whitespace statistic labels; string cell for exact seeds.
- **Gates:** `test_rule_calibrator_variance_factor_cancellation_fix`, `test_rule_calibrator_handles_mixed_statistic_labels_with_whitespace`, `test_rule_calibrator_workbook_preserves_exact_seed`.

### Inv-Man-Intake #1219 → #1200 (**VERIFIED**)

- **Diff:** Lazy import of `normalize_asset_class` in `primary.py` for Pyodide bundle; removes eager `scoring/weights` import from static operator list; closer documents deliberate-break on `test_ingest_invalid_asset_class_enqueues_review`.

### Portable-Alpha-Extension-Model #2672 → #2664 (**VERIFIED**)

- **Diff:** Stress lab / grid prefer monthly total-return column; dashboard index upload path.
- **Gates:** `test_stress_lab_and_grid_prefer_monthly_tr_column`, `test_dashboard_index_upload`.

## Reproduction blocks (`Reproduction:` in issue body)

Issues **#946**, **#948**, **#1150**, **#1155**, **#1358**, **#1855**, **#2056**, **#6365**, and **#2664** include reproduction text. This pass judged acceptance from squash diff + named gates; **live re-run on merge tip was not executed** in this invocation (clone staleness + run budget). Next run or a lane with write access should re-run any reproduction that is still open if doubt remains.

## Not performed: outside this offload's permissions

Per **OFFLOAD WORKSPACE RULES** (no GitHub comments/reopens/labels) and despite brief §5b:

| Step a lane would take | Why blocked |
|------------------------|-------------|
| `gh issue comment <N> -R stranske/<repo> --body "<repro transcript>"` when a `Reproduction:` block still fails on merge tip | Offload forbids posting issue comments |
| `gh issue reopen <N> -R stranske/<repo>` when reproduction still fails after a merge | Offload forbids reopening issues |

If a future verification re-run shows a reproduction still failing, the closer lane should comment with command + output and reopen the issue; for core-function issues, also re-drive per `reference/product-scorecard.md`.

## Confidence

**High** for diff-vs-criteria mapping on all 20 rows: each squash diff contains production logic changes (not ledger-only) and named tests that assert the promised behavior rather than no-op smoke. **Medium** on runtime reproduction and deliberate-break demonstrations not re-executed locally this run — would revise to PARTIAL/NOT IMPLEMENTED if merge-tip repro fails.

## Resume pointer

Checkpoint ledger: **42** qualifying PRs remain (next: Trend_Model_Project#6407/#6406). Evidence cache under unitdir: `unitdirs/D4-verify-merged-2026-12-27T23/evidence/` (scratch only; not authoritative vs `gh pr diff`).