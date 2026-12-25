# Merged PR verification — D4-verify-merged-2026-12-25T23 (Attempt 1)

**Attempt 1 result: 20 newly verified PRs (20 VERIFIED, 0 PARTIAL, 0 NOT IMPLEMENTED, 0 follow-ups filed); 0 belt-ledger defects (`Workflows#3391`).**

- **36-hour window:** `2026-12-24T11:40:47Z` through run time `2026-12-25T23:45Z` (140 merged PRs inventoried across 16 `SUPPORTED_REPOS` in `[LOCAL_HOME]/.codex/bin/handoff.sh`, excluding `stranske/Orchestrator`; `gh pr list --limit 100` with 0.5s pause between repos; no secondary rate-limit 403 encountered).
- **Selection:** Oldest merged first among issue-closing PRs, skipping template/deps/release chores (11) and merges with no `closingIssuesReferences` (11). This pass verified the first 20 substantive issue-linked merges.

## Verified PRs (20)

| Repository | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|---|---|---|---|---|---|
| [Workflows](https://github.com/stranske/Workflows) | [#6151](https://github.com/stranske/Workflows/pull/6151) | [#6066](https://github.com/stranske/Workflows/issues/6066) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6150](https://github.com/stranske/Workflows/pull/6150) | [#6076](https://github.com/stranske/Workflows/issues/6076) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6141](https://github.com/stranske/Workflows/pull/6141) | [#6130](https://github.com/stranske/Workflows/issues/6130) | VERIFIED | — | No |
| [Pension-Data](https://github.com/stranske/Pension-Data) | [#1149](https://github.com/stranske/Pension-Data/pull/1149) | [#1147](https://github.com/stranske/Pension-Data/issues/1147) | VERIFIED | — | No |
| [Deliverable-Render](https://github.com/stranske/Deliverable-Render) | [#240](https://github.com/stranske/Deliverable-Render/pull/240) | [#237](https://github.com/stranske/Deliverable-Render/issues/237) | VERIFIED | — | No |
| [Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model) | [#2631](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2631) | [#2628](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2628) | VERIFIED | — | No |
| [Ready](https://github.com/stranske/Ready) | [#795](https://github.com/stranske/Ready/pull/795) | [#794](https://github.com/stranske/Ready/issues/794) | VERIFIED | — | No |
| [Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model) | [#2635](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2635) | [#2628](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2628) (ref) | VERIFIED | — | No |
| [Manager-Database](https://github.com/stranske/Manager-Database) | [#2065](https://github.com/stranske/Manager-Database/pull/2065) | [#2060](https://github.com/stranske/Manager-Database/issues/2060) | VERIFIED | — | No |
| [Manager-Diagnostics](https://github.com/stranske/Manager-Diagnostics) | [#14](https://github.com/stranske/Manager-Diagnostics/pull/14) | [#13](https://github.com/stranske/Manager-Diagnostics/issues/13) | VERIFIED | — | No |
| [Ready](https://github.com/stranske/Ready) | [#796](https://github.com/stranske/Ready/pull/796) | [#794](https://github.com/stranske/Ready/issues/794) (ref) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6152](https://github.com/stranske/Workflows/pull/6152) | [#6103](https://github.com/stranske/Workflows/issues/6103) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6169](https://github.com/stranske/Workflows/pull/6169) | [#6068](https://github.com/stranske/Workflows/issues/6068) | VERIFIED | — | No |
| [Travel-Plan-Permission](https://github.com/stranske/Travel-Plan-Permission) | [#1862](https://github.com/stranske/Travel-Plan-Permission/pull/1862) | [#1851](https://github.com/stranske/Travel-Plan-Permission/issues/1851) | VERIFIED | — | No |
| [Pension-Data](https://github.com/stranske/Pension-Data) | [#1156](https://github.com/stranske/Pension-Data/pull/1156) | [#1151](https://github.com/stranske/Pension-Data/issues/1151) | VERIFIED | — | No |
| [Travel-Plan-Permission](https://github.com/stranske/Travel-Plan-Permission) | [#1863](https://github.com/stranske/Travel-Plan-Permission/pull/1863) | [#1852](https://github.com/stranske/Travel-Plan-Permission/issues/1852) | VERIFIED | — | No |
| [Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model) | [#2646](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2646) | [#2636](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2636) | VERIFIED | — | No |
| [Trend_Model_Project](https://github.com/stranske/Trend_Model_Project) | [#6375](https://github.com/stranske/Trend_Model_Project/pull/6375) | [#6362](https://github.com/stranske/Trend_Model_Project/issues/6362) | VERIFIED | — | No |
| [Pension-Data](https://github.com/stranske/Pension-Data) | [#1157](https://github.com/stranske/Pension-Data/pull/1157) | [#1152](https://github.com/stranske/Pension-Data/issues/1152) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6156](https://github.com/stranske/Workflows/pull/6156) | [#6106](https://github.com/stranske/Workflows/issues/6106) | VERIFIED | — | No |

## Excluded / deferred

| Category | Count / details |
|---|---|
| Template-sync / deps-sync / release chores | 11 PRs (`chore(main): release`, `chore(deps): refresh pip-compile`, etc.) |
| Non-issue-linked merges | 11 PRs (empty `closingIssuesReferences`; includes some closer-repair titles without issue close metadata) |
| Verified this run | 20 PRs (ledger in [D4-verify-merged-2026-12-25T23.CHECKPOINT.md](file://[LOCAL_HOME]/.codex/automations/research-program/artifacts/verification/D4-verify-merged-2026-12-25T23.CHECKPOINT.md)) |
| Remaining substantive merges in window | 98 issue-linked non-chore PRs (resume oldest-first at `Workflows#6166 → #6052`, `Deliverable-Render#246 → #244`, …) |

No belt-ledger-only squash merges appeared in the 20 verified PRs (`Workflows#3391` belt defect: not observed).

## Evidence notes (squash diff + spot execution)

- **Workflows (`$TMPDIR` depth-1 clone on `main`):** `pytest` `test_packet_labels_feedback_from_an_earlier_cycle` + `tests/workflows/test_maint_68_cadence.py` → **4 passed**; `node --test .github/scripts/__tests__/agents-pr-meta-update-body.test.js` → **187 passed** (covers `#6151`, `#6150`, `#6141` gates). `#6152` adds `keepalive-loop.test.js` cases for `gate-cancelled-transient` when all tasks are checked; `#6169` adds `test_runner_records_are_minimized_after_posting` and siblings in squash diff; `#6156` adds `test_bot_comment_dispatch_checkout_ignores_revoked_service_pat_20261224` and workflow checkout token scoping.
- **Pension-Data `#1149`:** Production fix for `None` coercion landed earlier in `#1146` (`mergedAt` 2026-12-24T00:58:29Z). Squash adds recorded fail-before/pass-after regression tests in `tests/ops/test_document_orchestration.py` (`_validate_job_items_pre_1146_str_coercion`, `test_recorded_e2e_none_date_fail_before_fix_pass_after`) — satisfies `#1147` outcome (1).
- **Deliverable-Render `#240`:** Diff adds hard-link diagnostic in `src/deliverable_render/cli/_output.py` and `test_cli_output_link_errors` with exit 2 / no partial publish (AC `-k` scope).
- **PAEM `#2631` / `#2635`:** `#2631` adds `external_return_up` / `activeext_return_up` enforced scenarios and read gates; `#2635` restores formatting on baseline test modules (follow-up to same issue).
- **Ready `#795` / `#796`:** `#795` wires programme consistency checker into `publication-guard.yml` with separate advisory outcome; `#796` adjusts test module formatting only.
- **Manager-Database `#2065`:** Squash adds `test_default_restart_recovers_only_recent_eligible_edgar_alerts` and `test_recovering_observation_suppresses_claimed_delivery` plus EDGAR flow changes.
- **Manager-Diagnostics `#14`:** Full `marking_checks` tool, method doc, fixtures, and all issue-named tests in `tests/test_marking_checks.py` (vectors, worked example, workbook parity, `not computed`, peers absent, unsafe names).
- **Travel-Plan-Permission `#1862` / `#1863`:** Named tests `test_canonical_foreign_destination_with_zip_triggers_adv_001` and `test_approved_advance_booking_exception_unblocks_submit_and_downloads` in squash diff with matching production changes.
- **Trend_Model_Project `#6375`:** `test_per_trade_bps_ignored_with_warning` and single-period cost model changes in squash diff.
- **Reproduction blocks (`5b`):** `Workflows#6130` documents pre-merge reproduction of `stripGeneratedBlocks`; post-merge behavior verified via named tests on current `main` (defect not re-opened). Live re-runs of repo-local pytest suites for all 20 repos were not executed in this offload except Workflows spot checks above; verdicts rely on squash-diff coverage of named gates and merge-commit CI where cited in PR bodies.

## Not performed: outside this offload's permissions

| Step | Command / action a lane would run | Why |
|---|---|---|
| Reopen on failed reproduction | `gh issue comment <N> -R stranske/<Repo> --body "..."` then `gh issue reopen <N> -R stranske/<Repo>` | Offload rules forbid issue comments and issue state changes on GitHub. Findings from any reproduction failure would be recorded in OUT and filed as a **new** follow-up issue instead. |

No reproduction failures were observed for the 20 verified PRs on merged-tip evidence reviewed in this pass.