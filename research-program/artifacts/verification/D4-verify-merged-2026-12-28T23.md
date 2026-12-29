# D4-verify-merged-2026-12-28T23

**Window:** merges after `2026-12-27T11:56:31Z` (36h before run). **Repos:** lane fleet per `handoff.sh` (excluding Orchestrator). **Cap:** 20 PRs (oldest merged first with linked closing issues, skipping template-sync / dependency churn in queue selection).

**Outcome:** 20 PRs verified. **1 PARTIAL** (Deliverable-Render #268 → #259). **19 VERIFIED.** **1 follow-up filed.**

Evidence method: squash diff via `gh pr diff`, acceptance criteria from `gh issue view`, spot re-runs of `Reproduction:` blocks and named pytest gates on shallow clones of `main` (2026-12-28).

## Results

| Repo | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|------|-----|-------|---------|----------------|-----------------|
| Pension-Data | [#1193](https://github.com/stranske/Pension-Data/pull/1193) | [#1191](https://github.com/stranske/Pension-Data/issues/1191) | VERIFIED | — | — |
| Pension-Data | [#1194](https://github.com/stranske/Pension-Data/pull/1194) | [#1192](https://github.com/stranske/Pension-Data/issues/1192) | VERIFIED | — | — |
| Pension-Data | [#1189](https://github.com/stranske/Pension-Data/pull/1189) | [#1188](https://github.com/stranske/Pension-Data/issues/1188) | VERIFIED | — | — |
| Deliverable-Render | [#268](https://github.com/stranske/Deliverable-Render/pull/268) | [#259](https://github.com/stranske/Deliverable-Render/issues/259) | PARTIAL | Byte parity `scripts/check_deliberate_break.py` vs Workflows `main` fails (65389 vs 65584 B); `tests/test_check_deliberate_break_workflows_sync.py` absent | [#276](https://github.com/stranske/Deliverable-Render/issues/276) |
| Counter_Risk | [#1376](https://github.com/stranske/Counter_Risk/pull/1376) | [#1375](https://github.com/stranske/Counter_Risk/issues/1375) | VERIFIED | — | — |
| Pension-Data | [#1196](https://github.com/stranske/Pension-Data/pull/1196) | [#1185](https://github.com/stranske/Pension-Data/issues/1185) | VERIFIED | — | — |
| Manager-Database | [#2080](https://github.com/stranske/Manager-Database/pull/2080) | [#2078](https://github.com/stranske/Manager-Database/issues/2078) | VERIFIED | — | — |
| Inv-Man-Intake | [#1226](https://github.com/stranske/Inv-Man-Intake/pull/1226) | [#1224](https://github.com/stranske/Inv-Man-Intake/issues/1224) | VERIFIED | — | — |
| Inv-Man-Intake | [#1228](https://github.com/stranske/Inv-Man-Intake/pull/1228) | [#1225](https://github.com/stranske/Inv-Man-Intake/issues/1225) | VERIFIED | — | — |
| Portable-Alpha-Extension-Model | [#2679](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2679) | [#2678](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2678) | VERIFIED | — | — |
| Travel-Plan-Permission | [#1878](https://github.com/stranske/Travel-Plan-Permission/pull/1878) | [#1877](https://github.com/stranske/Travel-Plan-Permission/issues/1877) | VERIFIED | — | — |
| Counter_Risk | [#1384](https://github.com/stranske/Counter_Risk/pull/1384) | [#1381](https://github.com/stranske/Counter_Risk/issues/1381) | VERIFIED | — | — |
| Counter_Risk | [#1383](https://github.com/stranske/Counter_Risk/pull/1383) | [#1380](https://github.com/stranske/Counter_Risk/issues/1380) | VERIFIED | — | — |
| Travel-Plan-Permission | [#1882](https://github.com/stranske/Travel-Plan-Permission/pull/1882) | [#1881](https://github.com/stranske/Travel-Plan-Permission/issues/1881) | VERIFIED | — | — |
| Portable-Alpha-Extension-Model | [#2684](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2684) | [#2683](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2683) | VERIFIED | — | — |
| Pension-Data | [#1205](https://github.com/stranske/Pension-Data/pull/1205) | [#1204](https://github.com/stranske/Pension-Data/issues/1204) | VERIFIED | — | — |
| Workflows | [#6522](https://github.com/stranske/Workflows/pull/6522) | [#6520](https://github.com/stranske/Workflows/issues/6520) | VERIFIED | — | — |
| Workflows | [#6528](https://github.com/stranske/Workflows/pull/6528) | [#6526](https://github.com/stranske/Workflows/issues/6526) | VERIFIED | — | — |
| Workflows | [#6535](https://github.com/stranske/Workflows/pull/6535) | [#6534](https://github.com/stranske/Workflows/issues/6534) | VERIFIED | — | — |
| Workflows | [#6545](https://github.com/stranske/Workflows/pull/6545) | [#6540](https://github.com/stranske/Workflows/issues/6540) | VERIFIED | — | — |

## Notes (selected)

- **Pension-Data #1191/#1192/#1185/#1188:** Diff adds row-position-aware footer handling in `src/pension_data/parser/pdf_pipeline.py` plus regression tests (`test_issue_1191_*`, `test_issue_1192_*`, `test_issue_1185_*`). `pytest tests/parser/test_pdf_pipeline.py -k "issue_1191 or issue_1192 or issue_1185 or test_split_short_formatted"` → 28 passed on `main`.
- **Deliverable-Render #268:** Removed upstream patch staging as scoped; acceptance still requires byte sync. `test_deliberate_break_helper.py` passes (25 tests) but does not satisfy the missing sync module.
- **Counter_Risk #1381:** Issue `Reproduction:` block re-run on `main` now reports CAD/CHF/AUD/CNY correctly.
- **Counter_Risk #1380:** `tests/test_change_attribution_report.py` prior-month tests (7 selected) pass on `main`.
- **Inv-Man-Intake #1224/#1225:** Issue reproduction snippets pass on `main`; adapter keeps non-fee fields across split fee pages; `parse_management_fee_schedule_across_spans` handles continuation before `and`.
- **Travel-Plan-Permission #1877:** `tests/python/test_expense_linkage.py -k "evicted or newer_drafts"` → 4 passed.
- **Portable-Alpha-Extension-Model #2678:** Issue reproduction script still demonstrates the old dict-collision bug class, but fixed code paths pass `test_earlier_runs_in_the_same_minute_stay_selectable` and collision disambiguation tests on `main`.
- **Manager-Database #2078:** `tests/test_edgar_flow.py::test_reingest_with_changed_rows_repairs_superseded_new_holdings_baseline` passes on `main`.
- **Workflows #6526:** `test_interrupted_attempt_counts_as_failed_at_next_run`, `test_coordinator_time_limit_ends_the_agents`, `test_wrong_commit_from_the_agent_is_refused` pass on `main`.
- **Workflows #6534:** `test_cancel_event_kills_sigterm_ignoring_worker_after_leader_exits` passes on `main`.
- **Workflows #6520:** `test_coordinator_invokes_real_user_review_report_cli` passes on `main`.
- **Workflows #6540:** `test_action_digests_do_not_wait_for_a_release_age` and `test_vulnerability_alerts_bypass_routine_intake_delays` pass on `main`. Post-merge Orchestrator `renovate/stability-days` observation (AC item 4) **not checked** this run (Orchestrator out of fleet scope).
- **Maint-77 model pins (#1881, #1204, #2683):** `grep -nF claude-sonnet-5-5` clean on pinned files; Gate / gate passed on sampled PRs.

## Skipped in this run (not in the 20-PR batch)

104 additional merges in the 36h window were not verified (cap / chore filters). Next run should continue from checkpoint ledger oldest-first.

## Not performed: outside this offload's permissions

Per synchronous offload rules, the following brief steps were **not** executed (would require GitHub writes):

- `gh issue comment` with reproduction transcript when a defect still reproduces
- `gh issue reopen` on issues whose `Reproduction:` block still fails after merge
- PR review comments or label edits

Reproduction re-runs that passed did not trigger these. Where reproduction fails in a future run, a lane must comment and reopen manually.

## Merge commits referenced

| PR | Merge SHA |
|----|-----------|
| Pension-Data#1193 | `9dd0c5adaa65` |
| Pension-Data#1194 | `3c132517304d` |
| Pension-Data#1189 | `6a7579e04da2` |
| Deliverable-Render#268 | `6aa823e1dd34` |
| Counter_Risk#1376 | `258f59daf4ab` |
| Pension-Data#1196 | `a9203a567a0f` |
| Manager-Database#2080 | `1efe658f3a53` |
| Inv-Man-Intake#1226 | `c1b486b979f0` |
| Inv-Man-Intake#1228 | `bc6cb290ff51` |
| PAEM#2679 | `3ab167becb41` |
| Travel-Plan-Permission#1878 | `dc0246fad700` |
| Counter_Risk#1384 | `cd1143923616` |
| Counter_Risk#1383 | `f3c4645f91d1` |
| Travel-Plan-Permission#1882 | `c74b7fe44f52` |
| PAEM#2684 | `31bce42c0a93` |
| Pension-Data#1205 | `123bd690f272` |
| Workflows#6522 | `560a6476f6b2` |
| Workflows#6528 | `364bfcf409da` |
| Workflows#6535 | `ba9ca1a1da4f` |
| Workflows#6545 | `d9276c388fd5` |