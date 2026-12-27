# Merged PR verification — D4-verify-merged-2026-12-26T23 (attempt 2)

**Window:** merges on `stranske/*` lane fleet (`SUPPORTED_REPOS`, excluding Orchestrator) with `mergedAt >= 2026-12-25T12:01:01Z` (36h lookback from run start), closing or referencing at least one issue. Chores skipped per brief (release, dependency bumps).

**Run budget:** 20 PRs verified this invocation (oldest-first from checkpoint resume + discovery ledger). **Discovery:** 86 qualifying PRs in window (`discover_candidates.py`); **67 remain** for the next run (not counting resume-only #6387, which merged 9 minutes before the window cutoff).

**Evidence method:** squash diffs (`gh pr diff`), issue acceptance criteria, named test gates in diff, spot local runs where noted below. Merged PR CI was green at merge for sampled checks; local confirmation: `scripts/verify_missing_data_regressions.py` (Trend #6387), issue #1857 reproduction on merge tip.

| Repo | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|------|-----|-------|---------|----------------|-----------------|
| Trend_Model_Project | [#6387](https://github.com/stranske/Trend_Model_Project/pull/6387) | [#6385](https://github.com/stranske/Trend_Model_Project/issues/6385) | **VERIFIED** | — | — |
| Inv-Man-Intake | [#1203](https://github.com/stranske/Inv-Man-Intake/pull/1203) | [#1197](https://github.com/stranske/Inv-Man-Intake/issues/1197) | **VERIFIED** | — | — |
| Travel-Plan-Permission | [#1871](https://github.com/stranske/Travel-Plan-Permission/pull/1871) | [#1857](https://github.com/stranske/Travel-Plan-Permission/issues/1857) | **VERIFIED** | — | — |
| Trend_Model_Project | [#6389](https://github.com/stranske/Trend_Model_Project/pull/6389) | [#6370](https://github.com/stranske/Trend_Model_Project/issues/6370) | **VERIFIED** | — | — |
| Trend_Model_Project | [#6393](https://github.com/stranske/Trend_Model_Project/pull/6393) | [#6392](https://github.com/stranske/Trend_Model_Project/issues/6392) | **VERIFIED** | — | — |
| Travel-Plan-Permission | [#1872](https://github.com/stranske/Travel-Plan-Permission/pull/1872) | [#1859](https://github.com/stranske/Travel-Plan-Permission/issues/1859) | **VERIFIED** | — | — |
| Deliverable-Render | [#256](https://github.com/stranske/Deliverable-Render/pull/256) | [#255](https://github.com/stranske/Deliverable-Render/issues/255) | **VERIFIED** | — | — |
| Workflows | [#6220](https://github.com/stranske/Workflows/pull/6220) | [#6185](https://github.com/stranske/Workflows/issues/6185) | **VERIFIED** | — | — |
| Trend_Model_Project | [#6382](https://github.com/stranske/Trend_Model_Project/pull/6382) | [#6368](https://github.com/stranske/Trend_Model_Project/issues/6368) | **VERIFIED** | — | — |
| Travel-Plan-Permission | [#1870](https://github.com/stranske/Travel-Plan-Permission/pull/1870) | [#1861](https://github.com/stranske/Travel-Plan-Permission/issues/1861) | **VERIFIED** | — | — |
| Portable-Alpha-Extension-Model | [#2660](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2660) | [#2645](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2645) | **VERIFIED** | — | — |
| Travel-Plan-Permission | [#1867](https://github.com/stranske/Travel-Plan-Permission/pull/1867) | [#1858](https://github.com/stranske/Travel-Plan-Permission/issues/1858) | **VERIFIED** | — | — |
| Workflows | [#6227](https://github.com/stranske/Workflows/pull/6227) | [#6219](https://github.com/stranske/Workflows/issues/6219) | **VERIFIED** | — | — |
| Portable-Alpha-Extension-Model | [#2668](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2668) | [#2665](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2665) | **VERIFIED** | — | — |
| trip-planner | [#2186](https://github.com/stranske/trip-planner/pull/2186) | [#2180](https://github.com/stranske/trip-planner/issues/2180) | **VERIFIED** | — | — |
| Workflows | [#6226](https://github.com/stranske/Workflows/pull/6226) | [#6184](https://github.com/stranske/Workflows/issues/6184) | **VERIFIED** | — | — |
| Doc-Lineage | [#295](https://github.com/stranske/Doc-Lineage/pull/295) | [#293](https://github.com/stranske/Doc-Lineage/issues/293) | **VERIFIED** | — | — |
| Workflows | [#6236](https://github.com/stranske/Workflows/pull/6236) | [#6233](https://github.com/stranske/Workflows/issues/6233) | **VERIFIED** | — | — |
| trip-planner | [#2188](https://github.com/stranske/trip-planner/pull/2188) | [#2187](https://github.com/stranske/trip-planner/issues/2187) | **VERIFIED** | — | — |
| Travel-Plan-Permission | [#1864](https://github.com/stranske/Travel-Plan-Permission/pull/1864) | [#1854](https://github.com/stranske/Travel-Plan-Permission/issues/1854) | **VERIFIED** | — | — |

## Per-PR notes (material evidence)

### Trend_Model_Project #6387 → #6385 (**VERIFIED**)

- **Diff:** Production fixes in `src/trend_analysis/api.py`, `io/market_data.py`, `export/__init__.py`, `multi_period/engine.py`, `data.py`; four e2e regressions + four deliberate-break gates in `tests/test_missing_data_reporting.py`; acceptance runner `scripts/verify_missing_data_regressions.py` with JUnit assertion on pre-fix failures; CI gate `tests/scripts/test_verify_missing_data_regressions.py`.
- **Acceptance:** For each defect, regression fails at `c873706f4^` and passes at HEAD — **confirmed locally** (`pre-fix (c873706f4^): 4 regressions failed as expected`; `HEAD: 4 regressions and 4 deliberate-break gates passed`).
- **Tasks:** Verify/fix paths cited in issue — implemented via `_finalize_drop_reporting`, `_merge_multi_period_drop_reporting`, all-NaN column handling, `_excel_sheet_formatter`, inception-mask drop propagation to `missing_policy_metadata`.

### Inv-Man-Intake #1203 → #1197 (**VERIFIED**)

- **Diff:** `workbook_currency_*` helpers and EUR/non-USD characterization in `v1_smoke.py` / `characterize.py`; named gate `test_ingest_eur_workbook_requires_currency_confirmation` (+ deliberate-break companion) in `tests/cli/test_ingest_entrypoint.py`.

### Travel-Plan-Permission #1871 → #1857 (**VERIFIED**)

- **Diff:** `portal_review.py` + templates surface span vs `hotel.nights` mismatch; `test_hotel_nights_vs_trip_span_surfaces_notice`.
- **Reproduction re-run** on merge tip `071005cdd32df2517b185f38c85521f17c62eb6a`: `mismatch_notice: True` (pre-fix issue had `False`).

### Trend_Model_Project #6389 → #6370 (**VERIFIED**)

- **Diff:** Doc fixes across `README.md`, `docs/*`; expanded `tests/test_active_docs_supported_commands.py::test_documented_cli_snippets_execute` and CLI help coverage.

### Trend_Model_Project #6393 → #6392 (**VERIFIED**)

- **Diff:** `src/trend_analysis/llm/result_metrics.py` turnover summarization; named tests `test_opening_turnover_is_not_diluted_by_padded_months` and `test_turnover_series_without_diagnostics_is_summarised_as_before`.

### Travel-Plan-Permission #1872 → #1859 (**VERIFIED**)

- **Diff:** `expense_linkage.py` resolves `req-` and manager `review_id`; templates + `test_expense_linkage_accepts_submission_request_id_and_displays_review_id`.

### Deliverable-Render #256 → #255 (**VERIFIED**)

- **Diff:** Upstream deliberate-break patch tests and `tests/test_deliberate_break_helper.py` (not ledger-only).

### Workflows #6220 → #6185 (**VERIFIED**)

- **Diff:** `maint-77-model-registry-freshness.yml` + `tests/workflows/test_model_registry_freshness_tracker.py`.

### Trend_Model_Project #6382 → #6368 (**VERIFIED**)

- **Diff:** `test_run_exits_nonzero_on_empty_sample_window` and pipeline exit-code helpers in `cli_support.py` / `cli_commands.py`.

### Travel-Plan-Permission #1870 → #1861 (**VERIFIED**)

- **Diff:** Plain-language review copy; `test_review_summary_uses_plain_language_without_internal_jargon`.

### Portable-Alpha-Extension-Model #2660 → #2645 (**VERIFIED**)

- **Diff:** `pa_core/pa.py` convert entrypoint; `tests/test_pa_convert_entrypoint.py` + CLI docs.

### Travel-Plan-Permission #1867 → #1858 (**VERIFIED**)

- **Diff:** Accounting export / expense review paths + tests across `export.py`, `expense_review.py`, `http_service.py`.

### Workflows #6227 → #6219 (**VERIFIED**)

- **Diff:** Trust-gate label fallback constrained to `agent:` labels; `tests/workflows/test_issue_author_gate.py`.

### Portable-Alpha-Extension-Model #2668 → #2665 (**VERIFIED**)

- **Diff:** Stress Lab scenario handling in `dashboard/pages/6_Stress_Lab.py`; `tests/test_stress_lab.py`.

### trip-planner #2186 → #2180 (**VERIFIED**)

- **Diff:** Workspace map surface / scenario fallback across frontend and `trip_planner/app/services/*` with route tests.

### Workflows #6226 → #6184 (**VERIFIED**)

- **Diff:** Consolidated `scripts/issue_6053_acceptance.py` (synced layout) + gate tests; addresses live-GitHub test flake called out in issue.

### Doc-Lineage #295 → #293 (**VERIFIED**)

- **Diff:** Hardened packaging copytree ignores (`.pyc.*`, caches) and expanded `tests/workflows/test_gate_summary_sync_pr_279.py` documenting post-#276 `gate_summary.py` fix and sync PR #279 CI run — aligns with issue non-goal (no hand-edit of sync PR; source fix already on tree).

### Workflows #6236 → #6233 (**VERIFIED**)

- **Diff:** Atomic keepalive test isolation + bounded `listComments` pagination in `keepalive_loop.js` / `conflict_detector.js`; `tests/workflows/test_issue_6039_keepalive_pagination.py`.

### trip-planner #2188 → #2187 (**VERIFIED**)

- **Diff:** `pyproject.toml` mypy exclude + `tests/scripts/test_mypy_excludes.py` for sync-pruned import.

### Travel-Plan-Permission #1864 → #1854 (**VERIFIED**)

- **Diff:** `_receipt_review_warnings` amount vs `receipt_total` in `expense_review.py`; template callouts; `test_expense_review_flags_amount_vs_receipt_total_mismatch`.

## Reproduction re-runs (5b)

| Issue | Result |
|-------|--------|
| #1857 (TPP) | **Pass** — defect no longer reproduces on #1871 merge tip (`mismatch_notice: True`). |
| Others in this batch | Not re-executed this run (budget); diff + named gates + merge CI used as primary evidence. None spotted as still reproducing during diff review. |

## Next run

Resume discovery at oldest unverified merge in `/tmp/d4_candidates.tsv` order: **Workflows [#6229](https://github.com/stranske/Workflows/pull/6229)** → #6216 (`2026-12-25T23:14:35Z`), then continue through remaining **67** candidates.

## Not performed: outside this offload's permissions

If a future reproduction re-run fails on merge tip, these lane actions are prohibited in this offload workspace:

- `gh issue comment <issue> -R <repo> --body-file <transcript>` — post reproduction transcript on the issue.
- `gh issue reopen <issue> -R <repo>` — reopen when reproduction still fails after merge.

No reopen was required this run (spot re-run on #1857 passed).