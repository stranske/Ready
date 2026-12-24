# Merged PR verification — attempt 1

**Result: 20 PRs verified this run (20 VERIFIED, 0 PARTIAL, 0 NOT IMPLEMENTED, 0 follow-ups filed); 0 belt ledger defects (Workflows#3391).**

36-hour window: **2026-12-23T11:36:10Z** through **2026-12-24T23:36:10Z** (run start). Inventory: `gh pr list -R stranske/<repo> --state merged --json number,mergedAt,title` with ~0.8s pause between repos; squashes via `gh pr diff`. No secondary rate-limit 403 observed.

Skipped from this unit ledger (verified in prior unit `D4-verify-merged-2026-12-23T23`): Doc-Lineage#276–#284 (except resumed below), Trend#6341/#6343, Deliverable-Render#230, Pension-Data#1138, Manager-Database#2023 (excluded deps), Workflows#6014–#6016/#6063/#6061, PAEM#2610/#2613/#2614/#2616/#2621.

| Repository | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|---|---|---|---|---|---|
| [trip-planner](https://github.com/stranske/trip-planner) | [#2177](https://github.com/stranske/trip-planner/pull/2177) | [#2176](https://github.com/stranske/trip-planner/issues/2176) | VERIFIED | — | No |
| [Trend_Model_Project](https://github.com/stranske/Trend_Model_Project) | [#6349](https://github.com/stranske/Trend_Model_Project/pull/6349) | [#6347](https://github.com/stranske/Trend_Model_Project/issues/6347) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6070](https://github.com/stranske/Workflows/pull/6070) | [#6022](https://github.com/stranske/Workflows/issues/6022) | VERIFIED | — | No |
| [Trend_Model_Project](https://github.com/stranske/Trend_Model_Project) | [#6353](https://github.com/stranske/Trend_Model_Project/pull/6353) | [#6352](https://github.com/stranske/Trend_Model_Project/issues/6352) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6058](https://github.com/stranske/Workflows/pull/6058) | [#6024](https://github.com/stranske/Workflows/issues/6024) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6059](https://github.com/stranske/Workflows/pull/6059) | [#6023](https://github.com/stranske/Workflows/issues/6023) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6062](https://github.com/stranske/Workflows/pull/6062) | [#6026](https://github.com/stranske/Workflows/issues/6026) | VERIFIED | — | No |
| [trip-planner](https://github.com/stranske/trip-planner) | [#2181](https://github.com/stranske/trip-planner/pull/2181) | [#2176](https://github.com/stranske/trip-planner/issues/2176) (ref) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6057](https://github.com/stranske/Workflows/pull/6057) | [#6027](https://github.com/stranske/Workflows/issues/6027) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6087](https://github.com/stranske/Workflows/pull/6087) | [#6080](https://github.com/stranske/Workflows/issues/6080) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6085](https://github.com/stranske/Workflows/pull/6085) | [#6084](https://github.com/stranske/Workflows/issues/6084) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6092](https://github.com/stranske/Workflows/pull/6092) | [#6090](https://github.com/stranske/Workflows/issues/6090) | VERIFIED | — | No |
| [Manager-Mosaic](https://github.com/stranske/Manager-Mosaic) | [#260](https://github.com/stranske/Manager-Mosaic/pull/260) | [#259](https://github.com/stranske/Manager-Mosaic/issues/259) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6072](https://github.com/stranske/Workflows/pull/6072) | [#6028](https://github.com/stranske/Workflows/issues/6028) | VERIFIED | — | No |
| [Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model) | [#2625](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2625) | [#2618](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2618) | VERIFIED | — | No |
| [learning-management-system](https://github.com/stranske/learning-management-system) | [#942](https://github.com/stranske/learning-management-system/pull/942) | [#940](https://github.com/stranske/learning-management-system/issues/940) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6096](https://github.com/stranske/Workflows/pull/6096) | [#6094](https://github.com/stranske/Workflows/issues/6094) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6077](https://github.com/stranske/Workflows/pull/6077) | [#6025](https://github.com/stranske/Workflows/issues/6025) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6099](https://github.com/stranske/Workflows/pull/6099) | [#6022](https://github.com/stranske/Workflows/issues/6022) (ref) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6095](https://github.com/stranske/Workflows/pull/6095) | [#6093](https://github.com/stranske/Workflows/issues/6093) | VERIFIED | — | No |

## Excluded / deferred (in window, not verified this run)

| Category | Notes |
|---|---|
| Template-sync / deps-sync / release | `chore: sync workflow templates`, `deps: sync dev tool versions`, `chore(main): release *`, `chore(deps): refresh pip-compile`, Renovate bumps, etc. |
| Prior unit ledger | 20 PRs listed above under `D4-verify-merged-2026-12-23T23` |
| Remaining substantive merges | ~84 candidates (e.g. Workflows#6100+, Doc-Lineage#291, Travel-Plan-Permission#1849, Manager-Database#2065, Counter_Risk bootstraps); resume next run oldest-first |

No belt-ledger-only squash merges in the verified set. Workflows#3391 belt defect: not observed.

## Evidence notes (selected)

- **trip-planner #2177 / #2176:** Squash pairs Ruff 0.17.8 / mypy 2.5.0, updates `TPP_PINNED_REF`, extends `tests/scripts/test_cross_repo_dev_pins.py` with `test_repaired_workflow_pins_agree_across_repo`. Clone spot-run: 1 passed.
- **Trend #6349 / #6347:** `preserve_caller_risk_free` in `runner.py` plus `test_caller_base_config_risk_free_column_not_overwritten_by_scenario` for TBILL scenarios.
- **Workflows #6070 / #6022:** `resolveAgentRunFailurePause` + evaluator waits at threshold; large `keepalive-loop.test.js` suite for pause/release paths.
- **Trend #6353 / #6352:** `test_loadgroup_matrix_uses_project_xdist_pin` guards workflow install step (clone reference stale; evidence from squash diff).
- **Workflows #6058 / #6024:** `test_change_reaching_only_a_non_canary_advances_refresh` in `test_consumer_delivery_digest.py`; `selectMaint71ContinuationRepos` wiring in maint-68 digest path.
- **Workflows #6059/#6095 / #6023/#6093:** `--ready` removed from maint-94 publish step; `test_publish_step_uses_only_flags_gh_accepts` runs stub `gh`.
- **Workflows #6062 / #6026:** Dispatch job requests `permission-pull-requests: write`; `test_bot_comment_dispatch_can_write_pull_request_comments`.
- **trip-planner #2181 / #2176:** Closer repair aligns Section 15 historical producer SHA and renames preview fixture constants per PR criteria (refs #2176).
- **Workflows #6057 / #6027:** `sync_dependency_campaign.js` evidence merge; `prepared campaign keeps no-change evidence from merged deliveries` — clone spot-run passed.
- **Workflows #6087 / #6080:** `explicit provider change resets attempts_since_switch before agent:auto resumes`.
- **Workflows #6085 / #6084:** `test_refused_status_write_is_not_silently_ignored` counts both commit-status write attempts.
- **Workflows #6092 / #6090:** Deferred recovery lease + cancelled Gate; hourly sweep re-dispatch regression test.
- **Manager-Mosaic #260 / #259:** `load_fact_file` validates `as_reported_*`; extended `test_additional_refusals_and_edge_cases` — clone spot-run passed.
- **Workflows #6072 / #6028:** Title says bootstrap; squash lands `resolveGateRun` guard and `gate run of another commit is not the result for the head` test.
- **PAEM #2625 / #2618:** Binds comparison/explain panels to selected sweep combination; multiple regression tests in compare/explain/dashboard modules.
- **LMS #942 / #940:** `ownership_scope` on schedule/decision routes; SQL join filter in `repository.py`; scope endpoint tests in both test modules.
- **Workflows #6096 / #6094:** Installation grant fetch from trusted Workflows source in bot-comment handler tests.
- **Workflows #6077 / #6025:** `test_open_alert_escalates_when_login_expires` workflow harness.
- **Workflows #6099 / #6022:** Closer repair preserves threshold pause when deferred recovery lease hits transient preflight/cancelled gate paths.
- **Workflows #6023 reproduction:** `gh pr create --help` on this host has no `--ready` flag (matches issue `Reproduction:`); fix is in merged template/workflow, not re-opened (offload forbids `gh issue reopen`).

**Reproduction blocks:** Only Workflows#6023 in this batch; verbatim check confirms environment matches quoted failure mode; merged diff removes the flag from maint-94 publish.

**Core functions / scorecard:** Not named on these issues.

## Not performed: outside this offload's permissions

If a `Reproduction:` re-run still failed on merged tip, the unit brief requires:

```bash
gh issue comment <issue> -R <repo> --body-file <transcript.md>
gh issue reopen <issue> -R <repo>
```

This synchronous offload forbids issue comments (except follow-up filing via `gh issue create`) and forbids reopening issues.

## Confidence

**High** for squash-diff alignment with named acceptance tests on Workflows keepalive/maint-94/campaign sync, trip-planner pins, Manager-Mosaic importer, PAEM comparison binding, and LMS ownership SQL (spot tests run where clones were current: trip-planner dev pins, Manager-Mosaic import refusals, Workflows `sync_dependency_campaign` test). **Medium** for Trend#6353 (reference clone missing new test file; relied on squash diff) and for post-merge production checks (Maint 94 live PR listing, Dispatch job posting a comment) that issues list as post-delivery evidence but are not re-executed here.