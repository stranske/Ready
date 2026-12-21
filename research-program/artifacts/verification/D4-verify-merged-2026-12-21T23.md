# Merged PR verification — attempt 1

**Result: 13 eligible PRs verified (12 VERIFIED, 1 PARTIAL remediated on `main` by a later merge in-window); 0 follow-ups filed.**

36-hour window: **2026-12-20T11:03:38Z** through **2026-12-21T23:03:38Z** (run start). Inventory used `gh pr list -R stranske/<repo> --state merged --search 'merged:>=2026-12-20' --limit 100` with ~0.5s pause between repos. Squash diffs: `gh pr diff`. No secondary rate-limit 403 observed.

| Repository | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|---|---|---|---|---|---|
| [Trend_Model_Project](https://github.com/stranske/Trend_Model_Project) | [#6335](https://github.com/stranske/Trend_Model_Project/pull/6335) | [#6333](https://github.com/stranske/Trend_Model_Project/issues/6333) | VERIFIED | — | No |
| [Deliverable-Render](https://github.com/stranske/Deliverable-Render) | [#223](https://github.com/stranske/Deliverable-Render/pull/223) | [#222](https://github.com/stranske/Deliverable-Render/issues/222) | VERIFIED | — | No |
| [Pension-Data](https://github.com/stranske/Pension-Data) | [#1132](https://github.com/stranske/Pension-Data/pull/1132) | [#1131](https://github.com/stranske/Pension-Data/issues/1131) | VERIFIED | — | No |
| [Trend_Model_Project](https://github.com/stranske/Trend_Model_Project) | [#6334](https://github.com/stranske/Trend_Model_Project/pull/6334) | [#6332](https://github.com/stranske/Trend_Model_Project/issues/6332) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#5967](https://github.com/stranske/Workflows/pull/5967) | [#5965](https://github.com/stranske/Workflows/issues/5965) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#5969](https://github.com/stranske/Workflows/pull/5969) | [#5968](https://github.com/stranske/Workflows/issues/5968) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#5878](https://github.com/stranske/Workflows/pull/5878) | [#5876](https://github.com/stranske/Workflows/issues/5876) (+ [#5986](https://github.com/stranske/Workflows/issues/5986)) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#5984](https://github.com/stranske/Workflows/pull/5984) | [#5983](https://github.com/stranske/Workflows/issues/5983) (+ [#5605](https://github.com/stranske/Workflows/issues/5605)) | VERIFIED | — | No |
| [learning-management-system](https://github.com/stranske/learning-management-system) | [#933](https://github.com/stranske/learning-management-system/pull/933) | [#927](https://github.com/stranske/learning-management-system/issues/927) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#5982](https://github.com/stranske/Workflows/pull/5982) | [#5981](https://github.com/stranske/Workflows/issues/5981) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#5980](https://github.com/stranske/Workflows/pull/5980) | [#5979](https://github.com/stranske/Workflows/issues/5979) | VERIFIED | — | No |
| [Workflows](https://github.com/stranske/Workflows) | [#5990](https://github.com/stranske/Workflows/pull/5990) | [#5989](https://github.com/stranske/Workflows/issues/5989) | PARTIAL | Exact `create-github-app-token` digest assert replaced with `re.fullmatch` on any 40-hex SHA in `test_verify_to_new_pr_token.py` / `test_sync_manifest_delivery.py` (weaker than issue AC intent) | No (repaired by [#5992](https://github.com/stranske/Workflows/pull/5992) same window) |
| [Workflows](https://github.com/stranske/Workflows) | [#5992](https://github.com/stranske/Workflows/pull/5992) | [#5989](https://github.com/stranske/Workflows/issues/5989) (ref) | VERIFIED | — | No |

## Excluded (in window, not verified)

| Repository | PR | Reason |
|---|---|---|
| Doc-Lineage | [#269](https://github.com/stranske/Doc-Lineage/pull/269) | Merged before window cutoff (`2026-12-20T05:33:18Z`) |
| Travel-Plan-Permission | [#1840](https://github.com/stranske/Travel-Plan-Permission/pull/1840) | Before cutoff; dev dependency sync |
| learning-management-system | [#932](https://github.com/stranske/learning-management-system/pull/932) | Before cutoff; dev dependency sync |
| Portable-Alpha-Extension-Model | [#2604](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2604) | Dependency chore |
| Ready | [#780](https://github.com/stranske/Ready/pull/780), [#781](https://github.com/stranske/Ready/pull/781) | github-actions / dependency chores |
| Travel-Plan-Permission | [#1841](https://github.com/stranske/Travel-Plan-Permission/pull/1841) | Dependency chore |
| trip-planner | [#2169](https://github.com/stranske/trip-planner/pull/2169), [#2171](https://github.com/stranske/trip-planner/pull/2171) | Dependency chores |
| Workflows | [#5970](https://github.com/stranske/Workflows/pull/5970), [#5971](https://github.com/stranske/Workflows/pull/5971) | Recurring automation; no `closingIssuesReferences` |
| Workflows | [#5973](https://github.com/stranske/Workflows/pull/5973), [#5974](https://github.com/stranske/Workflows/pull/5974), [#5976](https://github.com/stranske/Workflows/pull/5976) | github-actions / dependency chores |
| Workflows | [#5977](https://github.com/stranske/Workflows/pull/5977), [#5987](https://github.com/stranske/Workflows/pull/5987), [#5991](https://github.com/stranske/Workflows/pull/5991), [#5993](https://github.com/stranske/Workflows/pull/5993) | Release chores |

No belt-ledger-only squash merges in the verified set. Workflows#3391 belt defect: not observed.

## Evidence notes (selected)

- **Interop modules (6335, 1132, 223, 6334):** Diff adds the cited modules, tests, and fixtures. Local runs on current `main` shallow clones: `tests/data/test_fact_set_metrics.py` 4 passed; `tests/interop` 6 passed; `tests/interop/test_resolve_report.py` 6 passed; `tests/store/test_metric_facts.py` 22 passed (coverage plugin fail-under when run alone; tests themselves passed).
- **Workflows contracts/recipes (5967, 5969, 5982):** Diff extends validators and adds recipe JSON + `test_run_recipe.py` cases. Local: `tests/contracts/test_validate_run_contract.py` + `test_backplane_schemas.py` 203 passed; `test_returns_path_recipe_is_valid_and_ordered` and `test_identity_path_recipe_is_valid_and_ordered` passed; `run_recipe.py --check` for both recipes exited 0. Full cross-repo recipe runs and deliberate-break transcripts were **not** re-driven in this offload (PR bodies document them; confidence would rise after a local `run_recipe.py … --out` on Maint-95 Python).
- **Gate diagnostics (5878 / 5986):** Diff changes PR snapshot `_links` stripping, deliberate-break stdin piping, and failure-tracker stack-token selection; adds `test_gate_failure_stack_token.py`. Local: 58 passed in `test_gate_trigger_contract.py` + `test_gate_failure_stack_token.py`; `node --test .github/scripts/__tests__/maint-post-ci.test.js` 37 passed on `main`. PR-head [Gate run 50832809235](https://github.com/stranske/Workflows/actions/runs/50832809235) reports success.
- **Repair scope (5984):** Diff extends `maint-post-ci.js` and tests so a green Gate strips `tracked-pr` but keeps issues open when a closing/open repair PR exists. Local `maint-post-ci.test.js` 37 passed (includes new unfinished-repair replay cases).
- **Cosmetic repair bodies (5980):** Local `tests/workflows/test_standalone_maintenance_bodies.py` 21 passed on `main`.
- **App token gate (5990 → 5992):** #5990 weakened pin checks to regex; #5992 restores exact `acaece7d8da19e4b5d04e168913c70a76932682e` asserts and updates successor SHA. Local on `main`: `pytest -k test_app_token_is_scoped_and_template_matches_source` 1 passed; token/sync tests 38 passed.
- **LMS demo gate (933):** Diff enables `format_check: true`, adds `conftest.py` hook to drop `--cov-fail-under` for the sole named demo test invocation, and adds `test_gate_python_ci_runs_format_check_and_enforces_coverage_floor`. Local with `/opt/anaconda3/bin/python3`: named `-k test_weekly_review_report_verifiable_minimum_demo_evidence_for_a_selected_owner_slice` 2 passed in 1.7s. PR branch [Gate runs](https://github.com/stranske/learning-management-system/actions/runs/50836706860) report success for the demo fix branch.

**Reproduction blocks:** None of the linked issues contained a `Reproduction:` block; no reopen path triggered.

**Core functions / scorecard:** Not named on these issues.

## Not performed: outside this offload's permissions

If a `Reproduction:` re-run still failed on merged tip, the unit brief requires:

```bash
gh issue comment <issue> -R <repo> --body-file <transcript.md>
gh issue reopen <issue> -R <repo>
```

This synchronous offload forbids issue comments and reopening issues. Not applicable this run (no `Reproduction:` blocks).

Filing follow-up issues for PARTIAL/NOT IMPLEMENTED **is** authorized; none filed (#5990 gap already closed on `main` by #5992).

## Fleet status

`fleet-status.md` generated **2026-12-21T23:01:17Z** reports **no system failures** (one check-in stall warning). Fresh enough; not refreshed during this run.

## Confidence

**High** for module/recipe contract PRs where named tests were executed on current `main`. **Medium** for #5969/#5982 full recipe runs and deliberate-break evidence (relied on squash diff + PR transcripts + `--check`/ordering tests). **Would change verdict:** mandatory `Reproduction:` still failing; vacuous-only tests; or belt ledger `done` without artifacts (Workflows#3391).