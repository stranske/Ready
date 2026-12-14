# Merged-PR verification — incomplete

Window used for discovery: 2026-12-13 09:52:44 UTC through 2026-12-14 21:52:44 UTC. The fleet status generated at 21:41 UTC reported no system failures. Discovery queried each supported repository except the explicitly excluded repositories, with a 100-PR per-repository limit; no pagination beyond that limit was verified. Template sync and dependency chores were excluded from the candidate list below. A reference alone does not mean an issue is closed by a PR, so issue mapping still requires confirmation.

| Repo | PR | Issue reference | Verdict | Unmet criteria | Follow-up filed |
|---|---|---|---|---|---|
| learning-management-system | #923 | #921 | UNKNOWN — verification incomplete | Not determined | No |
| Counter_Risk | #1317 | #1315 | Not reviewed | Not determined | No |
| Counter_Risk | #1321 | #1315 | Not reviewed | Not determined | No |
| Portable-Alpha-Extension-Model | #2589 | #2584 | Not reviewed | Not determined | No |
| trip-planner | #2153 | #2148 | Not reviewed | Not determined | No |
| trip-planner | #2159 | #2147 | Not reviewed | Not determined | No |
| Counter_Risk | #1322 | #1315 | Not reviewed | Not determined | No |
| trip-planner | #2160 | #2147 | Not reviewed | Not determined | No |
| Workflows | #5942 | #5940 | Not reviewed | Not determined | No |
| Counter_Risk | #1323 | #1315 | Not reviewed | Not determined | No |

Manager-Database #2034 and Workflows #5947 did not have issue references in their PR bodies in the discovery response; closing references and other linking mechanisms remain unchecked. This table is a candidate list, not an exhaustive verified inventory.

For #923, the diff changes `src/lms/demo.py` to use all distinct selected topic IDs for the study-coach row and expands the fixture and regression in `src/lms/demo_seed.py` and `tests/demo/test_minimum_demo_run.py`. The issue asks for this behavior, explicit missing-ID checks, real CLI execution, persisted row counts, and focused test and formatting gates. The PR reports a deliberate-break failure and focused pass, but those are author claims, and a check-runs API lookup returned no matching merge-commit checks. PR-head CI shows Python jobs succeeded, whereas the PR describes a failing repository-wide Black job on an unrelated file. Whether the issue's specific CI requirement is satisfied on the merge remains unresolved; do not infer a verified verdict from the PR description. No follow-up was filed without a completed assessment.

No PR is recorded as completed in the checkpoint. The counter-risk diffs were downloaded for #1317, #1321, #1322 and #1323, but were not assessed criterion by criterion. The requested verification and follow-up work remains outstanding.

## Resume evidence, 2026-12-14 22:12 UTC

The unit-specific checkpoint was absent on resume; the program checkpoint records the first attempt as incomplete, and no PR can safely be treated as completed. The brief-specific `CHECKPOINT.md` was not present. For LMS #923, the diff shows the selected-topic count and missing IDs in `src/lms/demo.py`, and direct assertions for the requested cases and real CLI output in `tests/demo/test_minimum_demo_run.py`. PR-head Python 3.13 and 3.14 CI passed; its `Python CI / lint-format` job was skipped, so this does not establish the explicitly required format CI pass. The original issue's closer comment records acceptance of that gap, but it is an automated closer disposition, not evidence that the named criterion passed. The requested independent test execution, merge-commit gate evidence, and complete acceptance review remain outstanding. No follow-up has been filed; no completed-verification ledger entry has been made.

## Resume evidence, 2026-12-14 22:29 UTC

No completed PR verification was found in the unit checkpoint (the file does not exist) or the program checkpoint; the brief directory has no `CHECKPOINT.md`. The existing clone of learning-management-system is at `c13f0398fd4054889418896c9ec37d71761725fd`, not the #923 merge commit `20acfad3a4c63c32f00f90b5a7e471fb5ac95f27`, and its selected `.venv/bin/python` cannot import pytest. Consequently the focused regression was not run and its under-two-minute acceptance criterion remains unverified. The PR-head `Python CI / lint-format` check was skipped; this is not a passing format job. No follow-up was filed and no PR is marked complete. The fleet-status snapshot at 22:12:58 UTC reports no system failures.

## Completed verification, 2026-12-14 22:30 UTC — supersedes the #923 UNKNOWN row above

| Repo | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|---|---|---|---|---|---|
| learning-management-system | [#923](https://github.com/stranske/learning-management-system/pull/923) | [#921](https://github.com/stranske/learning-management-system/issues/921) | PARTIAL | The exact named focused command exits 1 because the focused run misses the repository-wide 80% coverage floor; the named `lint-format` CI job was skipped, not passed. | [#927](https://github.com/stranske/learning-management-system/issues/927) |

The merge-commit snapshot (`20acfad3a4c63c32f00f90b5a7e471fb5ac95f27`) was unpacked into temporary storage; a temporary environment used the clone-selected Python 3.14.3 and the merge's `requirements-dev.lock`. Both selected test variants passed, but the exact command returned 1 in 14.50 seconds because coverage was 38.46% against 80% (`pyproject.toml`). Pinned Ruff 0.17.6 reported all three specified files formatted. The PR-head [format CI job](https://github.com/stranske/learning-management-system/actions/runs/49097131957/job/151026759398) was skipped. The diff implements deduplication and the coach row in `src/lms/demo.py`, and adds exact-ID, command, persistence and output assertions in `tests/demo/test_minimum_demo_run.py`; the test executes meaningful assertions. Deliberate-break evidence remains an author claim, not independently reproduced. The remaining candidate rows above remain unreviewed; this is a partial run.
