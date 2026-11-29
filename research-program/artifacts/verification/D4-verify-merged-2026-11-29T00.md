# Verification Report — D4-verify-merged-2026-11-29T00

- **Window:** Last 36 hours (`mergedAt >= 2026-11-27T12:59:40Z`, anchored to `2026-11-29T00:59:17Z`) across the 15 `SUPPORTED_REPOS` in `[LOCAL_HOME]/.codex/bin/handoff.sh` (excluding `stranske/Orchestrator`).
- **Inventory & pacing:** 274 merged PRs in the window; excluded 166 chores (template sync, dependency/Renovate, `chore(main): release *`, etc.) and 55 PRs without issue references. Among 53 eligible PRs with issue references, verified the **20** oldest. **33** eligible PRs deferred, starting with `Workflows#5479` (`2026-11-28T09:31:35Z`). Zero secondary rate-limit events.
- **Rolling window note:** The 20 PRs verified in `D4-verify-merged-2026-11-28T00` are outside this window (their merges were before `2026-11-27T12:59:40Z`); none were re-verified.
- **Reproduction:** No linked issue carried a `Reproduction:` block.
- **Offload constraint:** D4 brief authorizes follow-up issues for `PARTIAL` / `NOT IMPLEMENTED`; offload rules prohibit GitHub writes. **0 follow-ups filed**; gaps are recorded below.

## Summary Table

| Repo | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|---|---|---|---|---|---|
| `stranske/Doc-Lineage` | [#206](https://github.com/stranske/Doc-Lineage/pull/206) | [#203](https://github.com/stranske/Doc-Lineage/issues/203) | **VERIFIED** | None | — |
| `stranske/Ready` | [#708](https://github.com/stranske/Ready/pull/708) | [#703](https://github.com/stranske/Ready/issues/703) | **PARTIAL** | **AC:** Health 85 trailing-seven-day Gate p50 at or below 10 min for seven consecutive daily measurements (issue body still lists this criterion unchecked). | No (offload) |
| `stranske/Trend_Model_Project` | [#6258](https://github.com/stranske/Trend_Model_Project/pull/6258) | [#6256](https://github.com/stranske/Trend_Model_Project/issues/6256) | **VERIFIED** | None | — |
| `stranske/trip-planner` | [#2081](https://github.com/stranske/trip-planner/pull/2081) | [#5379](https://github.com/stranske/Workflows/issues/5379) | **VERIFIED** | None | — |
| `stranske/Trend_Model_Project` | [#6262](https://github.com/stranske/Trend_Model_Project/pull/6262) | [#6261](https://github.com/stranske/Trend_Model_Project/issues/6261) (sync marker); scope is shared-lane doc alignment | **VERIFIED** | None | — |
| `stranske/Doc-Lineage` | [#211](https://github.com/stranske/Doc-Lineage/pull/211) | [Workflows#5386](https://github.com/stranske/Workflows/issues/5386) | **VERIFIED** | None | — |
| `stranske/Deliverable-Render` | [#170](https://github.com/stranske/Deliverable-Render/pull/170) | [Workflows#5386](https://github.com/stranske/Workflows/issues/5386) | **VERIFIED** | None | — |
| `stranske/Manager-Mosaic` | [#180](https://github.com/stranske/Manager-Mosaic/pull/180) | [Workflows#5386](https://github.com/stranske/Workflows/issues/5386) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5471](https://github.com/stranske/Workflows/pull/5471) | [#5444](https://github.com/stranske/Workflows/issues/5444), [#5445](https://github.com/stranske/Workflows/issues/5445) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5459](https://github.com/stranske/Workflows/pull/5459) | [#3218](https://github.com/stranske/Workflows/issues/3218) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5478](https://github.com/stranske/Workflows/pull/5478) | [#5450](https://github.com/stranske/Workflows/issues/5450) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5464](https://github.com/stranske/Workflows/pull/5464) | [#5452](https://github.com/stranske/Workflows/issues/5452) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5472](https://github.com/stranske/Workflows/pull/5472) | [#5379](https://github.com/stranske/Workflows/issues/5379) (E6) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5473](https://github.com/stranske/Workflows/pull/5473) | cohesion E4 (round-2 orphan CLIs) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5469](https://github.com/stranske/Workflows/pull/5469) | [#5443](https://github.com/stranske/Workflows/issues/5443) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5486](https://github.com/stranske/Workflows/pull/5486) | [#5456](https://github.com/stranske/Workflows/issues/5456), [#5470](https://github.com/stranske/Workflows/issues/5470) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5467](https://github.com/stranske/Workflows/pull/5467) | [#633](https://github.com/stranske/Workflows/issues/633) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5474](https://github.com/stranske/Workflows/pull/5474) | [#4562](https://github.com/stranske/Workflows/issues/4562), [#4564](https://github.com/stranske/Workflows/issues/4564) | **PARTIAL** | **#4564 production AC:** post-deployment observation that no new orphan `cursor/issue-*` PRs appear within 14 days — PR body states this observation is still unresolved. | No (offload) |
| `stranske/Workflows` | [#5484](https://github.com/stranske/Workflows/pull/5484) | [#5468](https://github.com/stranske/Workflows/issues/5468) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5476](https://github.com/stranske/Workflows/pull/5476) | [#4426](https://github.com/stranske/Workflows/issues/4426) | **VERIFIED** | None | — |

**Run outcome:** 18 VERIFIED, 2 PARTIAL, 0 NOT IMPLEMENTED.

## Skipped (Not Verified This Run)

- **Chores (166):** template-sync, Renovate/dependency bumps, `chore(main): release *`, and related maintenance merges.
- **No issue reference (55):** cohesion and local_request PRs whose bodies cite work without a durable `Closes #` / checklist issue (inventory in unit `inventory.json`).
- **Deferred past 20-PR cap (33):** eligible PRs from `Workflows#5479` (`2026-11-28T09:31:35Z`) through the newest in-window eligible merge.

## Per-PR Verification Notes

1. **`Doc-Lineage#206` (`0bccfa445c`) → `#203` — VERIFIED**  
   Squash diff edits `README.md`, `docs/section-pairing.md`, and adds `test_docx_by_id_not_described_as_pending` plus `test_deliberate_break_docx_by_id_pending_fails` in `tests/test_repo_hygiene.py`, matching every acceptance criterion in the issue (docs-only plus hygiene gate; no `src/` changes).

2. **`Ready#708` (`7c2a2577b1`) → `#703` — PARTIAL**  
   Diff only touches `tests/test_coverage_baseline.py`: `_checks_real_recovery` skips the expensive second full real-publication run unless both publication scripts regressed; reorders parametrized cases so `both` runs first under xdist. Matches the bounded CI perf tasks marked done on the issue. **Remaining gap:** the Health 85 criterion requiring seven consecutive days of Gate p50 ≤ 10 min is still explicitly unchecked in `#703` (time-series closure, not deliverable in a single code PR).

3. **`Trend_Model_Project#6258` (`dc4d5ca70f`) → `#6256` — VERIFIED**  
   Diff adds `threading.Lock` around `_get_cost_process` in `runner.py`, cold-start concurrency test and extended serial/parallel parity in `tests/monte_carlo/test_costs.py`, and documents lock-protected initialization in `MonteCarlo.md`.

4. **`trip-planner#2081` (`32021e944c`) → `#5379` — VERIFIED**  
   Deletes `tests/scripts/test_autopilot_step_timer.py` (127 lines) after `autopilot_step_timer.py` was removed from the consumer sync plan in `#5379`; no stub replacement.

5. **`Trend_Model_Project#6262` (`290dbf6a61`) — VERIFIED**  
   Updates operator docs (`Agents.md`, `docs/WORKFLOW_GUIDE.md`, `docs/ci/WORKFLOW_SYSTEM.md`, etc.) to describe shared opener/closer instead of retired belt/auto-pilot entry points; tightens `tests/test_no_draft_pr_policy.py` to match shared-lane wording. Linked GitHub issue `#6261` is the template-sync delivery marker, not the functional spec; scope matches post-`#5379` fleet messaging.

6. **`Doc-Lineage#211`, `Deliverable-Render#170`, `Manager-Mosaic#180` — VERIFIED (Workflows `#5386` B2)**  
   Each removes the dead `autofix_gate_failure` `repository_dispatch` step from `.github/workflows/pr-00-gate.yml` only; matches consumer follow-up scope in `#5386`.

7. **`Workflows#5471` (`7ee895f52a`) → `#5444`, `#5445` — VERIFIED**  
   Diff fixes `tests/tools/test_ci_failure_triage.py` to compile the live sync manifest (`compile_manifest`) and assert root playbook delivery without a duplicate template copy — the failure mode documented on `#5445`.

8. **`Workflows#5459` (`9a014b64d0`) → `#3218` — VERIFIED**  
   Retires `health-41-repo-health.yml`, related scripts/tests/docs (14 files); not ledger-only.

9. **`Workflows#5478` (`7390336efc`) → `#5450` — VERIFIED**  
   Autofix prepare paths read `capabilities.pr_autofix` from `registry.yml` before runner reservation; includes JS unit tests in `autofix-prepare-ownership.test.js` and `agent-registry.test.js`.

10. **`Workflows#5464` (`68229ca106`) → `#5452` — VERIFIED**  
    Aligns Health 67 and integration notify job dev-tool pins; adds `tests/scripts/test_dev_tool_single_source.py`.

11. **`Workflows#5472` (`ca388accd7`) → `#5379` (E6) — VERIFIED**  
    Moves `docs/verification-concerns-1307.md` under `docs/reverification/` and updates `tests/docs/test_verification_concerns_1307.py`.

12. **`Workflows#5473` (`5ae07055c2`) — VERIFIED (E4)**  
    Deletes 12 caller-less CLIs and their dedicated tests per round-2 orphan audit; retains documented CLIs; manifest/docs updated in diff (24 files).

13. **`Workflows#5469` (`8a6b15251e`) → `#5443` — VERIFIED**  
    Removes seven unused `.github/scripts` deliverables and relocates tests to co-located `__tests__` paths (29 files).

14. **`Workflows#5486` (`8d915783bd`) → `#5456`, `#5470` — VERIFIED**  
    Removes unused `src/` tree from Workflows root, narrows Gate typecheck paths to `scripts/metrics`, updates layout tests and template drift allowlist.

15. **`Workflows#5467` (`7d1a381905`) → `#633` — VERIFIED**  
    Deletes broken `scripts/update_model_list.sh` shell helper and updates `docs/MODEL_MANAGEMENT.md` / rollout plan; no vacuous replacement.

16. **`Workflows#5474` (`b86cd9ede0`) → `#4562`, `#4564` — PARTIAL**  
    Archives `scripts/check_cursor_pr_outcome.py` and `tests/scripts/test_check_cursor_pr_outcome.py` at the pinned historical revision with documented offline recovery (per issue archival scope). **Gap:** `#4564` production acceptance criteria (observe live keepalive/orphan behavior for 14 days) remain explicitly open; PR body acknowledges unresolved post-deployment observation.

17. **`Workflows#5484` (`426755ba8a`) → `#5468` — VERIFIED**  
    Isolates fake LangSmith tracing to offline tests in `tests/langchain/` and `tests/tools/test_verify_opus_native_policy.py`.

18. **`Workflows#5476` (`60e158ccf4`) → `#4426` — VERIFIED**  
    Archives historical `#4426` coverage measurement/ranking/mutation-receipt suites under `docs/evidence/issue-4426/` with `tests/docs/test_issue_*` guards; PR documents executable recovery and roster deltas (archive intent, not re-implementation of ranked coverage work).