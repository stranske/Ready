# Merged implementation verification — D4-verify-merged-2026-12-17T22

Checked **2026-12-17 ~22:24–22:35 UTC**. Discovery window: merges on `stranske/*` lane repos at or after **2026-12-16T10:24:02Z** (36 h before run start), excluding `stranske/Orchestrator`. Skipped dependency sync PRs (`deps: sync dev tool versions`), release chores (`chore(main): release`), template/dev-tool bulk updates, and merges with no closing issue reference (e.g. `learning-management-system#926`).

**Five** substantive merged PRs were in scope; all five are assessed below. **Confidence:** high on diff evidence and cited CI; moderate on “next sync-core round” live classification (not re-run here; regenerated sync PR heads were checked where the issue named them).

| Repo | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|------|-----|-------|---------|----------------|-----------------|
| [Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model) | [#2592](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2592) | [#2584](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2584) | **VERIFIED** | — | — |
| [Workflows](https://github.com/stranske/Workflows) | [#5954](https://github.com/stranske/Workflows/pull/5954) | [#5953](https://github.com/stranske/Workflows/issues/5953) | **VERIFIED** | — | — |
| [trip-planner](https://github.com/stranske/trip-planner) | [#2166](https://github.com/stranske/trip-planner/pull/2166) | [#2165](https://github.com/stranske/trip-planner/issues/2165) | **VERIFIED** | — | — |
| [Trend_Model_Project](https://github.com/stranske/Trend_Model_Project) | [#6321](https://github.com/stranske/Trend_Model_Project/pull/6321) | [#6320](https://github.com/stranske/Trend_Model_Project/issues/6320) | **VERIFIED** | — | — |
| [Manager-Database](https://github.com/stranske/Manager-Database) | [#2038](https://github.com/stranske/Manager-Database/pull/2038) | [#2037](https://github.com/stranske/Manager-Database/issues/2037) | **VERIFIED** | — | — |

## Per-PR evidence

### Portable-Alpha-Extension-Model #2592 / #2584

Merge `ad9dd3af9696b415d2673fd127468741328dc89f`. Not a belt-only commit (substantive code + tests).

| Criterion | Evidence |
|-----------|----------|
| Default selection makes zero hosted provider calls | `verify_default_smoke_selection` drops `PA_LLM_LIVE`, subprocess collect; module adds socket-guard subprocess path and documents acceptance `pytest -k test_weekly_review_verify_the_exact_provider_generated_config_chat_edit_in_the_opt_in_smoke`. |
| Empty / wrong / heuristic output fails | `test_assert_exact_provider_config_chat_patch_rejects_non_provider_edits` (parametrized); extended `test_offline_controls_reject_empty_wrong_and_heuristic_provider_edits`; weekly_review drives `run_config_chat_live_smoke` with httpx transport mocks and `AssertionError`/`ValueError` on bad replies. |
| Opted-in run passes only on exact edit | `run_config_chat_live_smoke` → `run_config_patch_provider_chain` + `build_config_patch_invoke_llm` (no wizard wrapper); `assert_exact_provider_config_chat_patch` on `CONFIG_CHAT_SMOKE_EXPECTED_PATCH_SET`. |
| Named focused regression | `test_weekly_review_verify_the_exact_provider_generated_config_chat_edit_in_the_opt_in_smoke` added/retained; alignment test for documented `-k` command. |
| Production callable without wizard heuristics | `build_config_patch_invoke_llm` in `pa_core/llm/config_patch_chain.py`; `run_config_patch_provider_chain` uses it. |

**Gate:** PR checks — `Gate / gate` pass, `Python CI / python 3.14` pass ([run 49929140423](https://github.com/stranske/Portable-Alpha-Extension-Model/actions/runs/49929140423)). No `Reproduction:` block on the issue.

---

### Workflows #5954 / #5953

Merge `e546586abeb3e8c045b2095ffdda87489925806d`.

| Criterion | Evidence |
|-----------|----------|
| Focused named tests exit 0 | Diff updates workflow/action pins to `0.177.4` and removes hard-coded `0.177.1` assertion in `test_reusable_verifier_uploads_terminal_disposition_artifact`; expectations derived via `_extract_codex_cli_pin()` and `CODEX_CLI_PACKAGE`. **CI:** `Gate / gate` pass on PR ([#5954](https://github.com/stranske/Workflows/pull/5954)). Local replay blocked by pytest-asyncio deprecation internal-error on shared Anaconda pytest; not treated as a merge gap. |
| Full `test_verifier_terminal_disposition.py` | Same module; gate job passed full Python CI on PR head. |
| No `0.177.1` verifier pin assertions | Remaining `0.177.1` hits in repo are comments, repo-review defaults, or **non-verifier** `reusable-codex-run.yml` — not verifier `@openai/codex` contract assertions per issue scope. |
| `@openai/codex@` pin consistency | `reusable-agents-verifier.yml`, `verifier-codex-cli/package.json`, and lockfile aligned to `0.177.4`. |

No `Reproduction:` block.

---

### trip-planner #2166 / #2165

Merge `c858c927abd316be47db7f7bebcd11e0fd8ddd05`.

| Criterion | Evidence |
|-----------|----------|
| Source fix for pin conflict | `RUFF_VERSION` / `pyproject.toml` `0.17.7`, `TPP_PINNED_REF` → `be22f7e…`, new `tests/fixtures/tpp_dev_pins/be22f7e…/pyproject.toml`, regression test `test_issue_2165_ruff_0_17_7_sync_requires_paired_tpp_revision` (in diff). |
| Named gate on sync PR #2164 | After fix merged, sync PR [#2164](https://github.com/stranske/trip-planner/pull/2164) merged `fb84aa2…`; check **`Python CI / python 3.14`** **success** ([run 49986440018](https://github.com/stranske/trip-planner/actions/runs/49986440018/job/154079647358)); `Gate / gate` pass ([49986440087](https://github.com/stranske/trip-planner/actions/runs/49986440087)). |
| Deliberate-break | Documented on PR body (12 failures in `test_cross_repo_dev_pins.py` when old pin restored); not independently re-run in this unit. |
| Live sync-core | Not re-run; sync PR green after pairing fix. |

---

### Trend_Model_Project #6321 / #6320

Merge `4272a45aa592cebeff46ea24d7e9cf9403439232`.

| Criterion | Evidence |
|-----------|----------|
| Fix at source | Version-aware logic in `tests/test_xdist_loadgroup_compat.py` (`_LEGACY_XDIST_NODEID`, `_NATIVE_XDIST_GROUPS`, new tests for native xdist ≥3.9); shim documented in `tests/_xdist_loadgroup_compat.py`. |
| Named gate | PR **`Python CI / python 3.13`** success ([49997121339](https://github.com/stranske/Trend_Model_Project/actions/runs/49997121339)); focused run cited in `docs/evidence/issue-6320-closer-acceptance.md`. |
| Sync PR #6319 | Head `34e59f21…` is **0 commits behind** main (includes this merge) and **1 commit ahead** (dep bump only). **`Python CI / python 3.13`** **success** on open sync PR #6319 at verification time. |

---

### Manager-Database #2038 / #2037

Merge `86eaf98ce39ebba7edb3248c64e679a2bfaef010`.

| Criterion | Evidence |
|-----------|----------|
| Source fix | `tests/test_issue_1888_coverage.py` renames loop variable `call` → `query_call` (F402). |
| Regression test | New `tests/test_issue_2037_loop_variable_shadowing.py` — AST-based shadowing guard (substantive, not vacuous). |
| Named gate on sync PR #2036 | [#2036](https://github.com/stranske/Manager-Database/pull/2036) merged with fix on main; **`Python CI / lint-ruff`** **success** ([50005808744](https://github.com/stranske/Manager-Database/actions/runs/50005808744/job/154143141182)). |
| Deliberate-break | Documented on PR #2038 body with failing regression names; not independently re-run here. |

---

## Skipped (in window, out of verification scope)

| Repo | PR | Reason |
|------|-----|--------|
| Multiple | `deps: sync dev tool versions` (#2164, #2036, etc.) | Dependency chore |
| Workflows | #5940, #5955, #5956, #5944 | Dev-tool bulk / release / dependency update |
| learning-management-system | #926 | No `closingIssuesReferences`; dependency bump |

## Not performed: outside this offload's permissions

If a linked issue had contained `Reproduction:` and the defect still reproduced, the brief requires `gh issue comment` with transcript and `gh issue reopen`. **This offload forbids issue comments and reopening issues.** No issue in this run had a `Reproduction:` block; no comment/reopen was needed.

**Command a full-permission lane would use (template):** `gh issue comment <n> -R stranske/<repo> --body '...'` and `gh issue reopen <n> -R stranske/<repo>`.

## Belt ledger

No PR in this run was solely `.agents/issue-*-ledger.yml`; rule 3b not triggered.