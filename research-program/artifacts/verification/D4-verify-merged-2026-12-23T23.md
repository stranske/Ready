# Merged PR verification — attempt 2

**Result: 20 PRs verified this run (15 VERIFIED, 4 PARTIAL with 2 follow-ups filed, 1 excluded as dependency chore); 0 belt ledger defects (Workflows#3391).**

36-hour window: **2026-12-22T14:04:25Z** through **2026-12-24T02:04:25Z** (run start). Inventory: `gh pr list -R stranske/<repo> --state merged --search 'merged:>=2026-12-22' --limit 100` with ~0.5s pause between repos. Squashes via `gh pr diff`. No secondary rate-limit 403 observed.

Skipped from this unit ledger (verified yesterday under `D4-verify-merged-2026-12-22T23`): Doc-Lineage#274, Workflows#6000.

| Repository | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|---|---|---|---|---|---|
| [Doc-Lineage](https://github.com/stranske/Doc-Lineage) | [#276](https://github.com/stranske/Doc-Lineage/pull/276) | [#275](https://github.com/stranske/Doc-Lineage/issues/275) | VERIFIED | — | No |
| [Trend_Model_Project](https://github.com/stranske/Trend_Model_Project) | [#6341](https://github.com/stranske/Trend_Model_Project/pull/6341) | [#6340](https://github.com/stranske/Trend_Model_Project/issues/6340) | VERIFIED | — | No |
| [Trend_Model_Project](https://github.com/stranske/Trend_Model_Project) | [#6343](https://github.com/stranske/Trend_Model_Project/pull/6343) | [#6342](https://github.com/stranske/Trend_Model_Project/issues/6342) | VERIFIED | — | No |
| [Doc-Lineage](https://github.com/stranske/Doc-Lineage) | [#278](https://github.com/stranske/Doc-Lineage/pull/278) | [#277](https://github.com/stranske/Doc-Lineage/issues/277) | PARTIAL | Squash records verification/hygiene only; Workflows template `gate_summary.py` fix not in #278 diff (landed later in [Workflows#6014](https://github.com/stranske/Workflows/pull/6014)) | No (root fix merged; #277 closed by #278) |
| [Deliverable-Render](https://github.com/stranske/Deliverable-Render) | [#230](https://github.com/stranske/Deliverable-Render/pull/230) | [#228](https://github.com/stranske/Deliverable-Render/issues/228) | VERIFIED | — | No |
| [Doc-Lineage](https://github.com/stranske/Doc-Lineage) | [#284](https://github.com/stranske/Doc-Lineage/pull/284) | [#280](https://github.com/stranske/Doc-Lineage/issues/280) | PARTIAL | `copytree` ignore landed; no in-repo evidence that Workflows#6003/#6014 propagated and sync PR #279 Gate matrix/summary green per #280 task 2 | [Yes #294](https://github.com/stranske/Doc-Lineage/issues/294) |
| [Pension-Data](https://github.com/stranske/Pension-Data) | [#1138](https://github.com/stranske/Pension-Data/pull/1138) | [#1136](https://github.com/stranske/Pension-Data/issues/1136) | VERIFIED | — | No |
| [Doc-Lineage](https://github.com/stranske/Doc-Lineage) | [#283](https://github.com/stranske/Doc-Lineage/pull/283) | [#281](https://github.com/stranske/Doc-Lineage/issues/281) | PARTIAL | Squash is regression/live tests + `pyproject.toml`; no production source fix for `python ci / python 3.14` on sync PR #279 | [Yes #293](https://github.com/stranske/Doc-Lineage/issues/293) |
| [Manager-Database](https://github.com/stranske/Manager-Database) | [#2023](https://github.com/stranske/Manager-Database/pull/2023) | [#2013](https://github.com/stranske/Manager-Database/issues/2013) (ref) | — | Excluded: streamlit dependency promote (`deps:` / Renovate-style); dependency chore per run scope | — |
| [Workflows](https://github.com/stranske/Workflows) | [#6014](https://github.com/stranske/Workflows/pull/6014) | [#6002](https://github.com/stranske/Workflows/issues/6002) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6013](https://github.com/stranske/Workflows/pull/6013) | [#6012](https://github.com/stranske/Workflows/issues/6012) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6015](https://github.com/stranske/Workflows/pull/6015) | [#6007](https://github.com/stranske/Workflows/issues/6007) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6016](https://github.com/stranske/Workflows/pull/6016) | [#6006](https://github.com/stranske/Workflows/issues/6006) | VERIFIED | — | No |
| [Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model) | [#2610](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2610) | [#2608](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2608) | VERIFIED | — | No |
| [Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model) | [#2614](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2614) | [#2612](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2612) (ref) | VERIFIED | — | No |
| [Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model) | [#2613](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2613) | [#2612](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2612) | VERIFIED | — | No |
| [Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model) | [#2616](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2616) | [#2615](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2615) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6063](https://github.com/stranske/Workflows/pull/6063) | [#6021](https://github.com/stranske/Workflows/issues/6021) | VERIFIED | — | No |
| [Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model) | [#2621](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2621) | [#2612](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2612) (ref) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6061](https://github.com/stranske/Workflows/pull/6061) | [#6030](https://github.com/stranske/Workflows/issues/6030) | VERIFIED | — | No |

## Excluded / deferred (in window, not verified this run)

| Category | Examples |
|---|---|
| Template-sync / deps-sync / release / `fix(deps)` | All `chore: sync workflow templates`, `deps: sync dev tool versions`, `chore(main): release *`, Deliverable-Render#224 |
| Prior run | Doc-Lineage#274, Workflows#6000 |
| Dependency promote slot | Manager-Database#2023 (replaced in the 20-PR budget by implementation PRs) |
| Remaining substantive merges | Workflows#6057–#6110, trip-planner#2181, Manager-Mosaic#260, Ready#793, Travel-Plan-Permission#1849, Pension-Data#1146, etc. (~60+); resume next run oldest-first |

No belt-ledger-only squash merges in the verified set. Workflows#3391 belt defect: not observed.

## Evidence notes (selected)

- **#276 / #275:** Squash edits `.github/scripts/gate_summary.py` seal-reason guard and adds workflow-path subprocess tests in `tests/workflows/test_gate_summary_sync_pr_272.py`. On shallow `main`: 19 passed in that module.
- **#6341 / #6340:** Diff adds `facts.json` writer, `max_drawdown_from_start`, and `tests/data/test_fact_set_metrics_facts.py` named cases; metrics regression preserved.
- **#6343 / #6342:** Diff adds `interop/producer.json`, `emit_reference_run.sh`, envelope writer, `tests/interop/test_reference_run.py`. Named AC tests pass on `main` with `PYTHONPATH=src` (reference script needs installable package on `PYTHONPATH`).
- **#230 / #228:** Fixtures `tests/fixtures/upstream/trend-metrics-real-documents/*`, join `M1R`, `tests/store/test_join_trend_metrics_real_documents.py`; 14 tests passed on `main` (coverage threshold warning only).
- **#1138 / #1136:** Diff adds `tests/interop/test_resolve_report_toctou.py` and `extract_manager_rows_from_bytes` path; 2 passed on `main`.
- **#6014 / #6002:** Both `gate_summary.py` copies + `test_failed_seal_job_is_not_explained_by_a_valid_body_record` in squash; named test passed on `main`.
- **#6013 / #6012:** `followup_eligible` guard on `chain-check` + `test_deliberate_break_chain_check_followup_eligible_guard_restored` in squash; spot test passed.
- **#6016 / #6006:** `recipes/returns-path.json` ends at Deliverable-Render; `test_returns_path_recipe_is_valid_and_ordered` passed.
- **#6063 / #6021:** Node test `cooldown ends for an agent whose rounds all fail` in squash; full `agent-delegation-policy.test.js` 58/58 passed.
- **#6061 / #6030:** Template null-return retry; `test_refused_status_write_is_not_silently_ignored` passed.
- **PAEM #2610/#2613/#2616:** Fact-set reader, mypy casts, PR1R join fixtures/tests; 39 named tests passed on `main` (mypy + index + join modules).

**Reproduction blocks:** Workflows#6021 issue body includes a `Reproduction:` block; re-run locally against `main` matched expected cooldown/switch behavior (iteration 0 stays on cursor; iteration 6 switches). No `gh issue reopen` (offload forbids).

**Core functions / scorecard:** Not named on these issues.

## Not performed: outside this offload's permissions

If a `Reproduction:` re-run still failed on merged tip, the unit brief requires:

```bash
gh issue comment <issue> -R <repo> --body-file <transcript.md>
gh issue reopen <issue> -R <repo>
```

This synchronous offload forbids issue comments (except follow-up filing) and forbids reopening issues. Follow-up filing via `gh issue create` **is** authorized; [#293](https://github.com/stranske/Doc-Lineage/issues/293) and [#294](https://github.com/stranske/Doc-Lineage/issues/294) filed for #283/#284 PARTIAL.

## Fleet status

Not refreshed this run (stranske fleet not touched beyond GitHub reads).

## Confidence

**High** for squash-diff + named tests executed on current `main` (Workflows, Trend, Deliverable-Render, Pension-Data, PAEM, Doc-Lineage gate-summary module). **Medium** for Doc-Lineage #284/#283 live sync PR #279 Gate run claims (deferred to #293/#294). **Medium** on Manager-Database#2023 exclusion (Renovate promote; not read for acceptance criteria).