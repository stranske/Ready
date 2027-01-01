# D4 merged-issue verification

Window: 2026-12-30 12:13:26 UTC through 2027-01-01 00:13:26 UTC. Discovery across the supported fleet found merged PRs; verification proceeds oldest first. The checkpoint is the authoritative per-PR ledger. **Incomplete:** five PRs recorded; the next oldest eligible PR is Workflows #6732. This pass stopped before reaching the 20-PR cap; remaining candidates are unverified.

| Repo | PR | Issue | Verdict | Unmet criteria / evidence limits | Follow-up filed |
|---|---|---|---|---|---|
| Workflows | [#6701](https://github.com/stranske/Workflows/pull/6701) | [#6698](https://github.com/stranske/Workflows/issues/6698) | VERIFIED, moderate confidence | Forbidden path absent at merge and tracked PR final head; guard tests added at `tests/scripts/test_no_single_issue_gate_scripts.py:180` and `:192`. Named tests exist at `:82` and `:112`; successful [Gate run](https://github.com/stranske/Workflows/actions/runs/52732078479) covered all four requested jobs on an earlier PR head. Exact local pytest success is reported by the PR, not independently rerun; current PR checks also show success. Migration had already landed in #6679. | None |

| Workflows | [#6727](https://github.com/stranske/Workflows/pull/6727) | [#6725](https://github.com/stranske/Workflows/issues/6725) | VERIFIED, moderate confidence | `tools/check_model_pins.py:814` scans structured and remaining JSON literals; regression at `tests/tools/test_check_model_pins.py:856` asserts four stale pins and their paths. PR records pre-fix failure `0 == 4` and post-fix pass; successful Python CI and summary are visible. Transcript was not independently rerun. | None |

| Workflows | [#6645](https://github.com/stranske/Workflows/pull/6645) | [#6642](https://github.com/stranske/Workflows/issues/6642) | PARTIAL | Fix and three regression tests landed; live prompt and combined-test break recorded. The actual PR task checkboxes lack the required fix and dedicated gate links; separate break evidence for the two marked dedicated gates was not found. | [#6918](https://github.com/stranske/Workflows/issues/6918) |

| Workflows | [#6697](https://github.com/stranske/Workflows/pull/6697) | [#6694](https://github.com/stranske/Workflows/issues/6694) | PARTIAL | Four helpers and tests changed; CI passed. Blind adjudication and the post-adjudication status check were not demonstrated; promotion is conditional on MEETS. | [#6919](https://github.com/stranske/Workflows/issues/6919) |

| Workflows | [#6700](https://github.com/stranske/Workflows/pull/6700) | [#6684](https://github.com/stranske/Workflows/issues/6684), [#6713](https://github.com/stranske/Workflows/issues/6713) | PARTIAL against #6684 | Latest scheduled run succeeded, but its published report has 9 unknown of 17 non-excluded rows. The exact original report command failed on the 7 MB Contents API response. Full CF3 scorecard: NOT-EXERCISED; no isolated varying-input drive. Backfill may still drain in future runs. | [#6921](https://github.com/stranske/Workflows/issues/6921) |

## Not performed: outside this offload's permissions

For the still-incomplete #6684 reproduction, the brief directs a lane to post the command/output transcript with `gh issue comment 6684 -R stranske/Workflows --body-file <transcript>` and reopen with `gh issue reopen 6684 -R stranske/Workflows`. This offload forbids comments and reopening issues. The reproduction and its limitations are recorded above and in the checkpoint; follow-up #6921 was filed.
