# Merged PR verification — attempt 1

**Result: 13 eligible PRs verified (11 VERIFIED, 2 PARTIAL with one follow-up filed); 0 belt ledger defects (Workflows#3391).**

36-hour window: **2026-12-21T11:10:43Z** through **2026-12-22T23:10:43Z** (run start). Inventory: `gh pr list -R stranske/<repo> --state merged --search 'merged:>=2026-12-21' --limit 100` with ~0.5s pause between repos; squashes via `gh pr diff`. No secondary rate-limit 403 observed.

| Repository | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|---|---|---|---|---|---|
| [Workflows](https://github.com/stranske/Workflows) | [#5976](https://github.com/stranske/Workflows/pull/5976) | [#5975](https://github.com/stranske/Workflows/issues/5975) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#5969](https://github.com/stranske/Workflows/pull/5969) | [#5968](https://github.com/stranske/Workflows/issues/5968) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#5878](https://github.com/stranske/Workflows/pull/5878) | [#5876](https://github.com/stranske/Workflows/issues/5876) (+ [#5986](https://github.com/stranske/Workflows/issues/5986)) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#5984](https://github.com/stranske/Workflows/pull/5984) | [#5983](https://github.com/stranske/Workflows/issues/5983) (+ [#5605](https://github.com/stranske/Workflows/issues/5605)) | VERIFIED | — | No |
| [learning-management-system](https://github.com/stranske/learning-management-system) | [#933](https://github.com/stranske/learning-management-system/pull/933) | [#927](https://github.com/stranske/learning-management-system/issues/927) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#5982](https://github.com/stranske/Workflows/pull/5982) | [#5981](https://github.com/stranske/Workflows/issues/5981) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#5980](https://github.com/stranske/Workflows/pull/5980) | [#5979](https://github.com/stranske/Workflows/issues/5979) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#5990](https://github.com/stranske/Workflows/pull/5990) | [#5989](https://github.com/stranske/Workflows/issues/5989) | PARTIAL | Token pin asserts use `re.fullmatch` on any 40-hex SHA instead of the exact Renovate successor digest required by #5989 AC | No (superseded on `main` by [#5992](https://github.com/stranske/Workflows/pull/5992)) |
| [Workflows](https://github.com/stranske/Workflows) | [#5992](https://github.com/stranske/Workflows/pull/5992) | [#5989](https://github.com/stranske/Workflows/issues/5989) (ref) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#5994](https://github.com/stranske/Workflows/pull/5994) | [#5985](https://github.com/stranske/Workflows/issues/5985) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#5996](https://github.com/stranske/Workflows/pull/5996) | [#5995](https://github.com/stranske/Workflows/issues/5995) | VERIFIED | — | No |
| [Doc-Lineage](https://github.com/stranske/Doc-Lineage) | [#274](https://github.com/stranske/Doc-Lineage/pull/274) | [#273](https://github.com/stranske/Doc-Lineage/issues/273) | PARTIAL | Squash diff is test-only (`tests/workflows/test_gate_summary_sync_pr_272.py`); no production edit to `.github/scripts/gate_summary.py` or Gate workflow wiring; tests use synthetic `SummaryContext` rather than the workflow entry path | [Yes #275](https://github.com/stranske/Doc-Lineage/issues/275) |
| [Workflows](https://github.com/stranske/Workflows) | [#6000](https://github.com/stranske/Workflows/pull/6000) | [#5999](https://github.com/stranske/Workflows/issues/5999) | VERIFIED | — | No |

## Excluded (in window, not verified)

| Repository | PR | Reason |
|---|---|---|
| Trend_Model_Project | [#6335](https://github.com/stranske/Trend_Model_Project/pull/6335), [#6334](https://github.com/stranske/Trend_Model_Project/pull/6334) | Merged before cutoff (`2026-12-21T11:10:43Z`) |
| Deliverable-Render | [#223](https://github.com/stranske/Deliverable-Render/pull/223) | Before cutoff |
| Pension-Data | [#1132](https://github.com/stranske/Pension-Data/pull/1132) | Before cutoff |
| All listed repos | template-sync PRs (`workflow:source-sync` / `chore: sync workflow templates`) | Template-sync chore |
| Workflows, Ready, trip-planner, etc. | `#5973`, `#5974`, Ready `#780`–`#785`, trip-planner `#2169`–`#2172`, Portable-Alpha `#2604`, Travel-Plan `#1841` | Dependency / github-actions chores |
| Workflows | [#5970](https://github.com/stranske/Workflows/pull/5970), [#5971](https://github.com/stranske/Workflows/pull/5971) | Automation corpus; no closing issue |
| Workflows | [#5991](https://github.com/stranske/Workflows/pull/5991), [#5993](https://github.com/stranske/Workflows/pull/5993), [#5997](https://github.com/stranske/Workflows/pull/5997), [#6001](https://github.com/stranske/Workflows/pull/6001) | Release chores |

No belt-ledger-only squash merges in the verified set. Workflows#3391 belt defect: not observed.

## Evidence notes (selected)

- **#5976 / #5975:** Diff advances `@openai/codex` to `0.179.0` in lockstep across `reusable-agents-verifier.yml`, verifier action `package.json` / lockfile, `renovate.json`, and `test_renovate_fleet_policy.py`. On current `main` (shallow clone): named verifier terminal tests 2 passed; `test_renovate_fleet_policy.py` + `test_check_codex_cli_freshness.py` 26 passed.
- **#5994 / #5985 and #6000 / #5999:** Diff adds rule A17 in `scripts/interop_self_check.py`, refuses empty expected-pages, and (in #6000) runs `validate_fact_sets` on `computed_from` inputs; named tests present in squash diff. On `main`: `pytest -k "computed_fact or empty_expected or level2_fixture"` 5 passed; schema-invalid input test added in #6000.
- **#5996 / #5995:** Diff names tuple `_COMPUTED_FACT_READ_ERRORS` for Black 3.14+ and adds deliberate-break coverage in `tests/test_ci_python_standard.py`.
- **Interop recipes (#5969, #5982):** Diff adds `recipes/returns-path.json` / `identity-path.json` and `test_run_recipe.py` cases; on `main` `-k is_valid_and_ordered` 3 passed (full cross-repo `run_recipe.py` real runs not re-driven here).
- **Gate diagnostics (#5878):** `maint-post-ci.js` / gate trigger changes plus `test_gate_failure_stack_token.py`; on `main` 58 pytest cases passed in gate contract stack-token module pair.
- **Repair scope (#5984):** `maint-post-ci.test.js` 37 passed on `main`.
- **Cosmetic bodies (#5980):** Diff updates `test_standalone_maintenance_bodies.py` pin expectations only.
- **App token (#5990 → #5992):** #5990 weakens to regex pin in diff; #5992 restores exact `actions/create-github-app-token@acaece7d8da19e4b5d04e168913c70a76932682e` asserts; `test_app_token_is_scoped_and_template_matches_source` 1 passed on `main`.
- **LMS demo (#933):** Diff adds `conftest.py` coverage hook and enables format check; named demo `-k test_weekly_review_report_verifiable_minimum_demo_evidence_for_a_selected_owner_slice` 2 passed on `main` in ~5.8s.
- **Doc-Lineage #274:** Diff is solely `tests/workflows/test_gate_summary_sync_pr_272.py` (6 pytest cases pass on `main`); sync PR #272 Gate run 51152576022 reported `summary` success before merge, but no production fix appears in #274 squash evidence.

**Reproduction blocks:** None of the linked issues contained a `Reproduction:` block.

**Core functions / scorecard:** Not named on these issues.

## Not performed: outside this offload's permissions

If a `Reproduction:` re-run still failed on merged tip, the unit brief requires:

```bash
gh issue comment <issue> -R <repo> --body-file <transcript.md>
gh issue reopen <issue> -R <repo>
```

This synchronous offload forbids issue comments (except follow-up filing authorized by the brief) and forbids reopening issues. Not applicable this run (no `Reproduction:` blocks).

Follow-up filing via `gh issue create` **is** authorized; [#275](https://github.com/stranske/Doc-Lineage/issues/275) filed for #274 PARTIAL.

## Fleet status

`fleet-status.md` generated **2026-12-22T23:03:41Z** reports **no system failures** (check-in stall warning). Fresh enough; not refreshed during this run.

## Confidence

**High** for Workflows/LMS PRs where named tests were executed on current `main`. **Medium** for interop recipe full `run_recipe.py --out` cross-repo runs (diff + ordering/`--check` tests only). **High** that #274 is PARTIAL on squash-diff evidence alone; **medium** on whether a latent #272 failure remains (would change if the next sync-core round re-surfaces the finding).