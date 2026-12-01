# D4 verify merged — 2026-12-01T01

**Window:** merged since `2026-11-29T13:19:09Z` (36h) · **Fleet:** `SUPPORTED_REPOS` minus `Orchestrator` · **Cap:** 20/20 PRs verified this run · **Offload:** read-only `gh`; no follow-up issues filed (orchestrator offload rule).

**Scope filter:** skipped template-sync, `deps:` / Renovate chores (e.g. Workflows #5615), and other merges with no linked issue (~9 chores in window, not enumerated).

**Method:** squash diff (`gh pr diff`), issue acceptance criteria from `gh issue view`; no issue in this batch carried a `Reproduction:` block (re-run not required).

| Repo | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|------|-----|-------|---------|----------------|-----------------|
| Trend_Model_Project | [#6271](https://github.com/stranske/Trend_Model_Project/pull/6271) | [#6270](https://github.com/stranske/Trend_Model_Project/issues/6270) | VERIFIED | Live sync PR #6268 / python 3.13 CI not re-checked | no (offload) |
| Manager-Database | [#1968](https://github.com/stranske/Manager-Database/pull/1968) | [#1967](https://github.com/stranske/Manager-Database/issues/1967) | VERIFIED | Live sync PR #1965 / python 3.14 CI not re-checked | no (offload) |
| Workflows | [#5583](https://github.com/stranske/Workflows/pull/5583) | [#5527](https://github.com/stranske/Workflows/issues/5527) | VERIFIED | Live Maint-71 / sync-core silence not re-checked | no (offload) |
| Manager-Database | [#1969](https://github.com/stranske/Manager-Database/pull/1969) | [#1966](https://github.com/stranske/Manager-Database/issues/1966) | VERIFIED | Live sync PR / python 3.13 CI not re-checked | no (offload) |
| Workflows | [#5591](https://github.com/stranske/Workflows/pull/5591) | [#5552](https://github.com/stranske/Workflows/issues/5552) | PARTIAL | Squash diff moves template-injection into step `env:` only—no merged pytest deliberate-break / offline SARIF gate for `zizmor/template-injection`; post-merge alert count not checked | no (offload) |
| Workflows | [#5592](https://github.com/stranske/Workflows/pull/5592) | [#5560](https://github.com/stranske/Workflows/issues/5560) | PARTIAL | Scoped `create-github-app-token` on three workflows + template fingerprint comment—no in-diff deliberate-break or offline zizmor `github-app` regression test | no (offload) |
| Workflows | [#5582](https://github.com/stranske/Workflows/pull/5582) | [#5489](https://github.com/stranske/Workflows/issues/5489) | VERIFIED | Live Maint-71 / consumer sync not re-checked | no (offload) |
| Trend_Model_Project | [#6272](https://github.com/stranske/Trend_Model_Project/pull/6272) | [#6269](https://github.com/stranske/Trend_Model_Project/issues/6269) | VERIFIED | Live sync-core / python 3.14 on #6268 not re-checked | no (offload) |
| Workflows | [#5589](https://github.com/stranske/Workflows/pull/5589) | [#5556](https://github.com/stranske/Workflows/issues/5556) | PARTIAL | Job-scoped permissions + new `test_zizmor_lane5556_workflow_permissions.py` static YAML guard—no merged deliberate-break SARIF jq gate; code-scanning count not re-checked | no (offload) |
| Workflows | [#5596](https://github.com/stranske/Workflows/pull/5596) | [#5551](https://github.com/stranske/Workflows/issues/5551) | PARTIAL | Re-pin `generated-delivery-seal` + test expectation only—missing allowlist refresh / deliberate-break impostor-commit probe in merge; post-merge zizmor count not run | no (offload) |
| Workflows | [#5594](https://github.com/stranske/Workflows/pull/5594) | [#5555](https://github.com/stranske/Workflows/issues/5555) | VERIFIED | Post-merge code-scanning agents excessive-permissions count not re-checked | no (offload) |
| Workflows | [#5584](https://github.com/stranske/Workflows/pull/5584) | [#5559](https://github.com/stranske/Workflows/issues/5559) | VERIFIED | Post-merge `github-app` alert count not re-checked | no (offload) |
| Workflows | [#5599](https://github.com/stranske/Workflows/pull/5599) | [#5558](https://github.com/stranske/Workflows/issues/5558) | PARTIAL | Agents-* token scoping + template fingerprints only—no merged offline zizmor / deliberate-break regression in squash diff | no (offload) |
| Workflows | [#5604](https://github.com/stranske/Workflows/pull/5604) | [#5603](https://github.com/stranske/Workflows/issues/5603) | NOT IMPLEMENTED | Diff is `.gitignore` `.local-bin/` only—does not address `docs/STRUCTURE.md` / `test_index_lists_exactly_the_tracked_directories`, ruff pin gate, or full Gate job recovery in AC | no (offload) |
| Workflows | [#5600](https://github.com/stranske/Workflows/pull/5600) | [#5554](https://github.com/stranske/Workflows/issues/5554) | PARTIAL | Audited `# zizmor: ignore[dangerous-triggers]` annotations land across workflows/templates—no in-diff deliberate-break SARIF test for remaining error sites; jq gate not run here | no (offload) |
| Workflows | [#5602](https://github.com/stranske/Workflows/pull/5602) | [#5561](https://github.com/stranske/Workflows/issues/5561) | VERIFIED | Post-merge template `github-app` alert count not re-checked | no (offload) |
| Inv-Man-Intake | [#1128](https://github.com/stranske/Inv-Man-Intake/pull/1128) | [#1126](https://github.com/stranske/Inv-Man-Intake/issues/1126) | VERIFIED | Named `pytest tests/cli/test_ingest_entrypoint.py -k operator_confirmation` not executed locally (diff adds two-run operator-confirmation path + CLI tests) | no (offload) |
| Counter_Risk | [#1295](https://github.com/stranske/Counter_Risk/pull/1295) | [#1294](https://github.com/stranske/Counter_Risk/issues/1294) | VERIFIED | Windows Excel click-through deferred per issue scope; bundle layout regression tests present in diff | no (offload) |
| Manager-Database | [#1978](https://github.com/stranske/Manager-Database/pull/1978) | [#1974](https://github.com/stranske/Manager-Database/issues/1974) | VERIFIED | Owner scoped UI counts to follow-up; diff includes API + dispatch skipped-outcome + history tests | no (offload) |
| Trend_Model_Project | [#6279](https://github.com/stranske/Trend_Model_Project/pull/6279) | [#6275](https://github.com/stranske/Trend_Model_Project/issues/6275) | VERIFIED | Tests not executed locally; diff updates README keys + `test_readme_configuration_block_*` with deliberate reject of deprecated keys | no (offload) |

## Notes

- **Belt ledger rule:** No ledger-only merges in this batch.
- **#5604 vs #5603:** Gate-failure issue expects directory-index, ruff/pin, and full Gate green; merge only ignores local tooling artifacts—treat as scaffold-sized partial fix, not gate recovery.
- **zizmor lanes:** Workflow YAML edits are substantive (not constant stubs), but several merges lean on production fixes without the issue’s SARIF jq / deliberate-break harness in the squash diff—logged as PARTIAL, not NOT IMPLEMENTED.
- **Confidence:** High on product PRs with pytest in diff (Inv-Man-Intake, Counter_Risk, Manager-Database, TMP #6279); medium on sync-core live gates and code-scanning post-merge counts (not exercised this offload).

**Next run:** resume ledger in `D4-verify-merged-2026-12-01T01.CHECKPOINT.md`; ~30 linked issues merges remain in window (oldest-unverified: Workflows #5602+ queue continues after #6279 / Manager-Mosaic #192, etc.).