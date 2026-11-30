# D4 verify merged — 2026-11-30T01

**Window:** merged since `2026-11-28T13:06:00Z` (36h) · **Fleet:** `SUPPORTED_REPOS` minus `Orchestrator` · **Cap:** 15/20 PRs verified this run · **Offload:** read-only `gh`; no follow-up issues filed (orchestrator offload rule).

**Scope filter:** skipped template-sync (`chore: sync workflow templates`), dependency (`deps:`), and other chore-only merges (~83 in window, not enumerated).

**Method:** squash diff (`gh pr diff`), issue acceptance criteria read from `gh issue view`; no `Reproduction:` blocks in this batch.

| Repo | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|------|-----|-------|---------|----------------|-----------------|
| Workflows | [#5572](https://github.com/stranske/Workflows/pull/5572) | [#5568](https://github.com/stranske/Workflows/issues/5568) (context; does not close) | VERIFIED | — | no (offload) |
| Portable-Alpha-Extension-Model | [#2554](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2554) | [#2329](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2329) | VERIFIED | Live CI on sync PR #2328 not re-checked | no (offload) |
| Trend_Model_Project | [#6271](https://github.com/stranske/Trend_Model_Project/pull/6271) | [#6270](https://github.com/stranske/Trend_Model_Project/issues/6270) | VERIFIED | Live sync-core classification / PR #6268 CI not re-checked | no (offload) |
| Manager-Database | [#1968](https://github.com/stranske/Manager-Database/pull/1968) | [#1967](https://github.com/stranske/Manager-Database/issues/1967) | VERIFIED | Live sync PR #1965 / Python 3.14 CI not re-checked | no (offload) |
| Workflows | [#5583](https://github.com/stranske/Workflows/pull/5583) | [#5527](https://github.com/stranske/Workflows/issues/5527) | VERIFIED | Live Maint-71 / sync-core silence not re-checked (manifest skip was #5531; this PR adds regression tests) | no (offload) |
| Manager-Database | [#1969](https://github.com/stranske/Manager-Database/pull/1969) | [#1966](https://github.com/stranske/Manager-Database/issues/1966) | VERIFIED | Live sync PR / python 3.13 CI not re-checked | no (offload) |
| Workflows | [#5591](https://github.com/stranske/Workflows/pull/5591) | [#5552](https://github.com/stranske/Workflows/issues/5552) | PARTIAL | Squash diff has workflow `env:` isolation only—no merged pytest/JS deliberate-break regression for `zizmor/template-injection`; post-merge code-scanning count not checked | no (offload) |
| Workflows | [#5592](https://github.com/stranske/Workflows/pull/5592) | [#5560](https://github.com/stranske/Workflows/issues/5560) | PARTIAL | Scoped `create-github-app-token` edits + allowlist fingerprint comment only—no in-diff deliberate-break test; zizmor SARIF gate not run here | no (offload) |
| Workflows | [#5582](https://github.com/stranske/Workflows/pull/5582) | [#5489](https://github.com/stranske/Workflows/issues/5489) | VERIFIED | Live Maint-71 / PAEM #2550 thread not re-checked | no (offload) |
| Trend_Model_Project | [#6272](https://github.com/stranske/Trend_Model_Project/pull/6272) | [#6269](https://github.com/stranske/Trend_Model_Project/issues/6269) | VERIFIED | Live sync-core / python 3.14 on #6268 not re-checked | no (offload) |
| Workflows | [#5589](https://github.com/stranske/Workflows/pull/5589) | [#5556](https://github.com/stranske/Workflows/issues/5556) | VERIFIED | Post-merge open code-scanning alert count not re-checked | no (offload) |
| Workflows | [#5596](https://github.com/stranske/Workflows/pull/5596) | [#5551](https://github.com/stranske/Workflows/issues/5551) | PARTIAL | Re-pin to `b9310ccb…` + test expectation in `test_sync_manifest_delivery.py` only—missing `config/template-drift-allowlist.txt` refresh, deliberate-break test in merge, post-merge alert `wc -l` gate | no (offload) |
| Workflows | [#5594](https://github.com/stranske/Workflows/pull/5594) | [#5555](https://github.com/stranske/Workflows/issues/5555) | VERIFIED | Post-merge code-scanning agents excessive-permissions count not re-checked | no (offload) |
| Workflows | [#5584](https://github.com/stranske/Workflows/pull/5584) | [#5559](https://github.com/stranske/Workflows/issues/5559) | VERIFIED | Post-merge code-scanning not re-checked | no (offload) |
| Workflows | [#5599](https://github.com/stranske/Workflows/pull/5599) | [#5558](https://github.com/stranske/Workflows/issues/5558) | PARTIAL | Agents-* token scoping in YAML + allowlist only—no merged regression tests for deliberate-break / zizmor SARIF jq gate | no (offload) |

## Notes

- **#5572:** Repair after #5568 path move; does not implement M5 wholesale—judged against its stated scope (test + yaml comment paths).
- **#5583 / #5527:** Fix is test-guard on existing `skip_repos` manifest contract per PR body (#5531 landed manifest).
- **PARTIAL zizmor lanes (#5591, #5592, #5599, #5596):** Workflow edits look substantive (not stubs), but acceptance criteria explicitly require deliberate-break and/or Health 74 fingerprints not present in the squash diff—treat as merge-ready security fixes with incomplete verification harness in-tree.
- **Belt ledger rule:** No ledger-only merges in this batch.
- **Confidence:** High on diff-vs-static AC for test-heavy PRs; medium on live/sync-core and code-scanning AC (not exercised this offload).

**Next run:** resume ledger in `D4-verify-merged-2026-11-30T01.CHECKPOINT.md`; oldest-unverified queue empty for this window unless new merges land.