# D4 merged implementation verification — 2026-12-19

Window fixed at 2026-12-18 10:49:44 UTC through 2026-12-19 22:49:44 UTC. Queried 15 supported repositories, excluding Orchestrator: 18 merged PRs found, of which 17 are template-sync or dependency chores and one is in scope. No secondary rate limit occurred. The previous unit deferred the eligible PR; it had no completed verification in the checkpoint ledger.

| Repository | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|---|---|---|---|---|---|
| Travel-Plan-Permission | [#1838](https://github.com/stranske/Travel-Plan-Permission/pull/1838) | [#1832](https://github.com/stranske/Travel-Plan-Permission/issues/1832) | VERIFIED | None established | None needed |

Merge commit: [b33bb0c11a3f988e2988890037d8a95feb6905a5](https://github.com/stranske/Travel-Plan-Permission/commit/b33bb0c11a3f988e2988890037d8a95feb6905a5). The actual PR diff adds `ApprovalEngine.from_runtime_config` in `src/travel_plan_permission/approval.py`, selecting the environment loader when `APPROVAL_RULES` is present and the existing file/package loader otherwise; `src/travel_plan_permission/expense_review.py` uses it in the shared evaluator. The `tests/python/test_approval_engine.py` parameterized cases assert override, file, and package outcomes. The `tests/python/test_http_service.py` override and default cases inspect the submitted report before redirect and the resulting detail page, including status and rule. They are meaningful assertions, not no-raise tests. Malformed YAML also gets explicit POST and GET coverage.

Acceptance checks, individually:

1. **Configured override on POST and GET:** the diff asserts a manager-review override produces flagged status and its rule on both paths. [Python 3.14 PR CI](https://github.com/stranske/Travel-Plan-Permission/actions/runs/50279550402/job/155082435891) explicitly reports both portal override and default cases passed.
2. **Absent override preserves defaults:** the same test asserts auto-approval and the default rule, and direct engine tests cover file and packaged defaults. All three direct cases are explicitly passed in that CI log.
3. **Deliberate break and restoration:** the PR's verification record says the direct-default-loader revert made the override regression fail and that the restored command passed 50 selected tests. This is reported execution evidence, not an independently observed transcript; the CI log independently confirms the restored tests passed. No `Reproduction:` block is present in the issue.

The PR Python 3.14 full suite reports 1,805 passed, 14 skipped and 3 expected failures; Python 3.13 and the PR gate also succeeded. This establishes the named regression cases ran in PR CI, rather than merely that a check was green. No Python or gate check run was returned on the squash merge commit itself; the result above is PR-head CI, not a claim of post-merge CI or a fresh local rerun. The issue contains no separate post-merge CI requirement. Confidence is high for the code paths and moderate for the recorded deliberate-break execution because its transcript was not available. A contrary execution transcript or a failing merged-tip run would change the verdict.

## Not performed: outside this offload's permissions

None applicable: no reproduction persisted and no issue comment, reopen, label change, or other prohibited GitHub mutation was warranted. Filing a new issue was permitted, but no unmet criterion was established.
