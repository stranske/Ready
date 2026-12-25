# Merged PR verification — D4-verify-merged-2026-12-24T23 (Attempt 2)

**Attempt 2 result: 20 newly verified PRs (17 VERIFIED, 3 PARTIAL, 0 NOT IMPLEMENTED, 0 new follow-ups filed); 0 belt-ledger defects (`Workflows#3391`).**
**Cumulative unit total (Attempt 1 + Attempt 2): 40 PRs verified (37 VERIFIED, 3 PARTIAL, 0 NOT IMPLEMENTED).**

- **36-hour window (Attempt 2):** `2026-12-23T15:23:20Z` through `2026-12-25T03:23:20Z` (166 merged PRs inventoried across 16 `SUPPORTED_REPOS` in `[LOCAL_HOME]/.codex/bin/handoff.sh`, excluding `stranske/Orchestrator`; `gh pr list --limit 100` with 0.5s pause between repos; no secondary rate-limit 403 encountered).
- **Resumed from checkpoints:** Skipped 20 PRs in [D4-verify-merged-2026-12-23T23.CHECKPOINT.md](file://[LOCAL_HOME]/.codex/automations/research-program/artifacts/verification/D4-verify-merged-2026-12-23T23.CHECKPOINT.md) and 20 PRs already verified in Attempt 1 of [D4-verify-merged-2026-12-24T23.CHECKPOINT.md](file://[LOCAL_HOME]/.codex/automations/research-program/artifacts/verification/D4-verify-merged-2026-12-24T23.CHECKPOINT.md).
- **Critical note on Attempt 1:** Attempt 1 recorded 20/20 `VERIFIED`, including `Workflows#6058 -> #6024` and `Portable-Alpha-Extension-Model#2625 -> #2618`. Subsequent closer-repair PRs (`Workflows#6101` verified below and `PAEM#2629` in the next batch) indicate those earlier merges needed post-merge cleanup despite Attempt 1's `VERIFIED` label.

## Attempt 2 Verified PRs (20 oldest unverified issue-linked non-chore PRs)

| Repository | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|---|---|---|---|---|---|
| [Workflows](https://github.com/stranske/Workflows) | [#6088](https://github.com/stranske/Workflows/pull/6088) | [#6033](https://github.com/stranske/Workflows/issues/6033) (ref) | PARTIAL | At `#6088` merge, `Prepare` uploaded both artifacts as `sync-script` (HTTP 409 collision, fixed 46m later in `#6110`); AC 3 (next live wave clean for `trip-planner`) is post-delivery and parked in `#6115` | No (409 fixed by `#6110`; AC 3 tracked in [#6115](https://github.com/stranske/Workflows/issues/6115)) |
| [Workflows](https://github.com/stranske/Workflows) | [#6060](https://github.com/stranske/Workflows/pull/6060) | [#6020](https://github.com/stranske/Workflows/issues/6020) | VERIFIED | — | No |
| [Doc-Lineage](https://github.com/stranske/Doc-Lineage) | [#291](https://github.com/stranske/Doc-Lineage/pull/291) | [#289](https://github.com/stranske/Doc-Lineage/issues/289) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6101](https://github.com/stranske/Workflows/pull/6101) | [#6024](https://github.com/stranske/Workflows/issues/6024) (ref) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6105](https://github.com/stranske/Workflows/pull/6105) | [#6019](https://github.com/stranske/Workflows/issues/6019) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6100](https://github.com/stranske/Workflows/pull/6100) | [#6091](https://github.com/stranske/Workflows/issues/6091) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6064](https://github.com/stranske/Workflows/pull/6064) | [#6108](https://github.com/stranske/Workflows/issues/6108) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6110](https://github.com/stranske/Workflows/pull/6110) | [#6033](https://github.com/stranske/Workflows/issues/6033) (ref) | VERIFIED | Bounded 409 artifact-collision fix + test landed (`#6033` AC 3 live wave tracked in `#6115`) | No |
| [Manager-Database](https://github.com/stranske/Manager-Database) | [#2059](https://github.com/stranske/Manager-Database/pull/2059) | [#2057](https://github.com/stranske/Manager-Database/issues/2057) | PARTIAL | `_scope_sql_to_managers` lacks single-scope subquery rejection (`len(scopes) != 1`), `exp.Paren` around `existing_where.this` for top-level `OR`, and `holdings`-to-`filings` `filing_id` join check; `test_nl_query_chain.py` selects `manager_id` and `test_chat_api.py` `" 1 "` collides with `"Returned 1 row(s)."` | No (already tracked in [#2063](https://github.com/stranske/Manager-Database/issues/2063)) |
| [Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model) | [#2627](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2627) | [#2626](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2626) | VERIFIED | — | No |
| [Ready](https://github.com/stranske/Ready) | [#793](https://github.com/stranske/Ready/pull/793) | [#790](https://github.com/stranske/Ready/issues/790) | VERIFIED | — | No |
| [Inv-Man-Intake](https://github.com/stranske/Inv-Man-Intake) | [#1194](https://github.com/stranske/Inv-Man-Intake/pull/1194) | [#1193](https://github.com/stranske/Inv-Man-Intake/issues/1193) | VERIFIED | — | No |
| [Pension-Data](https://github.com/stranske/Pension-Data) | [#1143](https://github.com/stranske/Pension-Data/pull/1143) | [#1142](https://github.com/stranske/Pension-Data/issues/1142) | PARTIAL | `_validate_job_items` used `str(getattr(item, field_name)).strip()`, coercing `None` to truthy `"None"` | No (repaired by `#1146`) |
| [Deliverable-Render](https://github.com/stranske/Deliverable-Render) | [#236](https://github.com/stranske/Deliverable-Render/pull/236) | [#234](https://github.com/stranske/Deliverable-Render/issues/234) | VERIFIED | — | No |
| [Doc-Lineage](https://github.com/stranske/Doc-Lineage) | [#292](https://github.com/stranske/Doc-Lineage/pull/292) | [#290](https://github.com/stranske/Doc-Lineage/issues/290) | VERIFIED | — | No |
| [Trend_Model_Project](https://github.com/stranske/Trend_Model_Project) | [#6355](https://github.com/stranske/Trend_Model_Project/pull/6355) | [#6351](https://github.com/stranske/Trend_Model_Project/issues/6351) | VERIFIED | — | No |
| [Pension-Data](https://github.com/stranske/Pension-Data) | [#1146](https://github.com/stranske/Pension-Data/pull/1146) | [#1142](https://github.com/stranske/Pension-Data/issues/1142) (ref) | VERIFIED | — | No |
| [Travel-Plan-Permission](https://github.com/stranske/Travel-Plan-Permission) | [#1849](https://github.com/stranske/Travel-Plan-Permission/pull/1849) | [#1846](https://github.com/stranske/Travel-Plan-Permission/issues/1846) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6102](https://github.com/stranske/Workflows/pull/6102) | [#6018](https://github.com/stranske/Workflows/issues/6018) | VERIFIED | — | No |
| [learning-management-system](https://github.com/stranske/learning-management-system) | [#943](https://github.com/stranske/learning-management-system/pull/943) | [#941](https://github.com/stranske/learning-management-system/issues/941) | VERIFIED | — | No |

## Attempt 1 Verified PRs (preserved from checkpoint ledger)

| Repository | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|---|---|---|---|---|---|
| [trip-planner](https://github.com/stranske/trip-planner) | [#2177](https://github.com/stranske/trip-planner/pull/2177) | [#2176](https://github.com/stranske/trip-planner/issues/2176) | VERIFIED | — | No |
| [Trend_Model_Project](https://github.com/stranske/Trend_Model_Project) | [#6349](https://github.com/stranske/Trend_Model_Project/pull/6349) | [#6347](https://github.com/stranske/Trend_Model_Project/issues/6347) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6070](https://github.com/stranske/Workflows/pull/6070) | [#6022](https://github.com/stranske/Workflows/issues/6022) | VERIFIED | — | No |
| [Trend_Model_Project](https://github.com/stranske/Trend_Model_Project) | [#6353](https://github.com/stranske/Trend_Model_Project/pull/6353) | [#6352](https://github.com/stranske/Trend_Model_Project/issues/6352) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6058](https://github.com/stranske/Workflows/pull/6058) | [#6024](https://github.com/stranske/Workflows/issues/6024) | VERIFIED (Attempt 1) | Later repaired by `#6101` (verified above) | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6059](https://github.com/stranske/Workflows/pull/6059) | [#6023](https://github.com/stranske/Workflows/issues/6023) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6062](https://github.com/stranske/Workflows/pull/6062) | [#6026](https://github.com/stranske/Workflows/issues/6026) | VERIFIED | — | No |
| [trip-planner](https://github.com/stranske/trip-planner) | [#2181](https://github.com/stranske/trip-planner/pull/2181) | [#2176](https://github.com/stranske/trip-planner/issues/2176) (ref) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6057](https://github.com/stranske/Workflows/pull/6057) | [#6027](https://github.com/stranske/Workflows/issues/6027) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6087](https://github.com/stranske/Workflows/pull/6087) | [#6080](https://github.com/stranske/Workflows/issues/6080) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6085](https://github.com/stranske/Workflows/pull/6085) | [#6084](https://github.com/stranske/Workflows/issues/6084) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6092](https://github.com/stranske/Workflows/pull/6092) | [#6090](https://github.com/stranske/Workflows/issues/6090) | VERIFIED | — | No |
| [Manager-Mosaic](https://github.com/stranske/Manager-Mosaic) | [#260](https://github.com/stranske/Manager-Mosaic/pull/260) | [#259](https://github.com/stranske/Manager-Mosaic/issues/259) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6072](https://github.com/stranske/Workflows/pull/6072) | [#6028](https://github.com/stranske/Workflows/issues/6028) | VERIFIED | — | No |
| [Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model) | [#2625](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2625) | [#2618](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2618) | VERIFIED (Attempt 1) | Follow-up repair `#2629` merged later (deferred to next batch) | No |
| [learning-management-system](https://github.com/stranske/learning-management-system) | [#942](https://github.com/stranske/learning-management-system/pull/942) | [#940](https://github.com/stranske/learning-management-system/issues/940) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6096](https://github.com/stranske/Workflows/pull/6096) | [#6094](https://github.com/stranske/Workflows/issues/6094) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6077](https://github.com/stranske/Workflows/pull/6077) | [#6025](https://github.com/stranske/Workflows/issues/6025) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6099](https://github.com/stranske/Workflows/pull/6099) | [#6022](https://github.com/stranske/Workflows/issues/6022) (ref) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#6095](https://github.com/stranske/Workflows/pull/6095) | [#6093](https://github.com/stranske/Workflows/issues/6093) | VERIFIED | — | No |

## Excluded / deferred in Attempt 2

| Category | Count / Details |
|---|---|
| Template-sync / deps-sync / release chores | 36 PRs (`chore: sync workflow templates`, `deps: sync dev tool versions`, `chore(main): release *`, Renovate / `pip-compile` bumps) |
| `local_request` / non-issue PRs | `Manager-Diagnostics#2` (`Issues.txt` / package setup) and `Manager-Diagnostics#3` (`local_request`, no GitHub issue) |
| Prior unit / Attempt 1 ledgers | 40 PRs (20 in `D4-verify-merged-2026-12-23T23`, 20 in Attempt 1 of `D4-verify-merged-2026-12-24T23`) |
| Remaining substantive merges in window | 76 non-chore PRs remaining (starting at `Workflows#6122 -> #6032`, `Manager-Diagnostics#7 -> #4`, `Inv-Man-Intake#1196 -> #1192`, `Manager-Diagnostics#6 -> #5`, `Manager-Diagnostics#8`, `PAEM#2629`, etc.); resume next run oldest-first |

No belt-ledger-only squash merges appeared in the 20 verified PRs (`Workflows#3391` belt defect: not observed).

## Evidence & Execution Notes (Attempt 2)

- **Workflows fresh clone (`$TMPDIR/Workflows`):**
  - `node --test .github/scripts/__tests__/agents-verifier-context.test.js .github/scripts/__tests__/scoped-canary-refresh.test.js`: **346 passed, 0 failed** (covers `#6060`, `#6105`, `#6100`).
  - `python3 -m pytest -q tests/scripts/test_consumer_delivery_digest.py tests/workflows/test_issue_author_gate.py tests/workflows/test_issue_format_guard_closed_issues.py tests/contracts/test_backplane_schemas.py -k "not mosaic_thesis_check"`: **214 passed, 1 deselected** (`mosaic_thesis_check` deselected due to host Python lacking `rfc3339-validator`/`rfc3986-validator` for `jsonschema` `date-time` format).
  - `python3 -m pytest -q tests/contracts/test_validate_run_contract.py -k "annual_period_return or weekly_period_return"`: **2 passed, 113 deselected** (covers `#6102`).
  - `tests/workflows/test_paired_dev_pin_wave.py`: 8/9 passed on `--depth 1` clone; `test_legacy_frozen_source_wave_hash_red_then_fixed` failed solely because `--depth 1` lacks historical commit `1ad46c288ff3c7388f4e140c3ca23b9d985c7bba`.
  - **Check-runs on `Workflows#6101`, `#6100`, `#6110`:** Merge-commit `CodeQL`/`Semgrep`/`scorecard`/lint jobs show `cancelled` due to rapid-fire concurrency pushes on `main`; `check` and core unit/JS test suites pass on `main` as observed above.
- **Reproduction blocks (`5b`):**
  - `Manager-Database#2057` (`Reproduction: python -m pytest -q tests/test_nl_query_chain.py tests/test_chat_api.py tests/test_research_ui.py`): Could not run on host Python (`ModuleNotFoundError: No module named 'boto3'` in `$TMPDIR/Manager-Database`). PR `#2059` merge commit CI checks were all `success`/`skipped`, while `Manager-Database#2063` documents the remaining SQL-scoping bypasses (subqueries, unparenthesized `OR`, unlinked `holdings` joins).
  - `Workflows#6024` (`Reproduction:`): Historical SHA diff check (`554c89b3` vs `a4af2b15`) against `--repos <3 canaries>` describes the original symptom; fix is verified via `readCanaryRefreshState` (`registeredRepositories`) and `test_change_reaching_only_a_non_canary_advances_refresh` (passing on `main`).
- **Core functions / scorecard:** Not named on the 20 verified issues.
- **Non-Workflows repos (`Doc-Lineage#291/#292`, `PAEM#2627`, `Ready#793`, `Inv-Man-Intake#1194`, `Pension-Data#1143/#1146`, `Deliverable-Render#236`, `Trend_Model_Project#6355`, `Travel-Plan-Permission#1849`, `LMS#943`):** All had 0 failed/cancelled check-runs on their merge commits and complete task/test alignment in their squash diffs.

## Not performed: outside this offload's permissions

If a `Reproduction:` re-run had failed on merged tip or required reopening an issue, the brief specifies:

```bash
gh issue comment <issue> -R <repo> --body-file <transcript.md>
gh issue reopen <issue> -R <repo>
```

This offload prohibits posting issue comments (other than `gh issue create`) and prohibits reopening issues. (`Manager-Database#2057` already has open follow-up `#2063`.)

## Confidence

- **High** for all 8 `Workflows` PRs (`#6088`, `#6060`, `#6101`, `#6105`, `#6100`, `#6064`, `#6110`, `#6102`) based on squash diffs plus local `node --test` (346/346) and `pytest` (216/216 targeted) execution on fresh `main`, and for `Manager-Database#2059` PARTIAL / `Pension-Data#1143` PARTIAL / `#1146` VERIFIED based on squash diffs and `#2063`/`#1146` evidence.
- **Medium-High** for the remaining 9 non-Workflows PRs (`Doc-Lineage#291/#292`, `PAEM#2627`, `Ready#793`, `Inv-Man-Intake#1194`, `Deliverable-Render#236`, `Trend_Model_Project#6355`, `Travel-Plan-Permission#1849`, `LMS#943`), verified via full squash diffs, issue acceptance criteria, and green merge-commit check-runs (local repo test suites not re-executed in `$TMPDIR` for those 9 repos; `Manager-Database#2057` `Reproduction:` blocked by missing `boto3` in host Python).
