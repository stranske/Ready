## Why

`.github/workflows/health-86-repeated-failure-alert.yml:41` runs `.github/scripts/repeated_failure_alert.js`, which watches two workflows in `WATCHED_WORKFLOWS` (`.github/scripts/repeated_failure_alert.js:10-20`): `Merge Sync PRs` (`.github/workflows/maint-71-merge-sync-prs.yml`, JavaScript) and `Maint 52 Sync Dev Versions` (`.github/workflows/maint-52-sync-dev-versions.yml`, Python). Every executable step in `.github/workflows/maint-52-sync-dev-versions.yml:313-333` runs Python (`scripts/update_versions_from_pypi.py`, `scripts/list_registered_consumer_repos.py`, `scripts/pair_dev_pin_wave.py`, `scripts/sync_dev_dependencies.py`), and its unit suite is `tests/scripts/test_sync_dev_dependencies.py` (`pytest`). However, `composeIssueBody` in `.github/scripts/repeated_failure_alert.js:88-115` unconditionally emits `.github/scripts/__tests__/` as the regression test directory (`:104`) and `node --test` over `.github/scripts/__tests__/` as the acceptance command (`:108`), even when `workflowName` is `Maint 52 Sync Dev Versions` and `config.repairScript` is `scripts/sync_dev_dependencies.py`.

This is a current defect in issue generation for `Maint 52 Sync Dev Versions`: on a 3-run failure streak on `main`, Health 86 files a `priority:high` issue directing the coding agent and closer verification to write a Node.js test under `.github/scripts/__tests__/` and run `node --test` rather than adding and gating a `pytest` regression test against `scripts/sync_dev_dependencies.py`.

## Scope

In scope: `.github/scripts/repeated_failure_alert.js`, `.github/scripts/__tests__/repeated-failure-alert.test.js`, and `tests/workflows/test_repeated_failure_alert_issue.py`.

Out of scope: `.github/workflows/health-86-repeated-failure-alert.yml` trigger/token setup, `.github/workflows/maint-52-sync-dev-versions.yml` logic, and `.github/scripts/issue_format.py`.

## Non-Goals

- Do NOT split Health 86 into separate workflows per language or modify `WATCHED_WORKFLOWS` workflow coverage beyond test-target metadata.
- Do NOT remove the `node --test` gate on `.github/scripts/__tests__/` for JavaScript-backed `Merge Sync PRs` alert bodies.
- Scaffold-only completion does NOT count: `tests/workflows/test_repeated_failure_alert_issue.py::test_maint52_alert_issue_targets_python_pytest_suite` must fail when `composeIssueBody` emits `.github/scripts/__tests__/` or `node --test` for `Maint 52 Sync Dev Versions`, and pass when restored.

## Tasks

- [ ] Add test-target metadata per entry in `WATCHED_WORKFLOWS` inside `.github/scripts/repeated_failure_alert.js` so `Merge Sync PRs` targets `.github/scripts/__tests__/` with `node --test` and `Maint 52 Sync Dev Versions` targets `tests/scripts/` with `python -m pytest tests/scripts/test_sync_dev_dependencies.py`.
- [ ] Update `composeIssueBody` in `.github/scripts/repeated_failure_alert.js` to render the workflow entry's configured regression test directory in `## Tasks` and its configured test command in `## Acceptance Criteria`.
- [ ] Add unit assertions in `.github/scripts/__tests__/repeated-failure-alert.test.js` verifying `Maint 52 Sync Dev Versions` generated bodies reference `tests/scripts/` and `pytest` while `Merge Sync PRs` bodies still reference `.github/scripts/__tests__/` and `node --test`.
- [ ] Add `test_maint52_alert_issue_targets_python_pytest_suite` in `tests/workflows/test_repeated_failure_alert_issue.py` verifying `composeIssueBody` for `Maint 52 Sync Dev Versions` passes `.github/scripts/issue_format.py` and does not emit `.github/scripts/__tests__/` or `node --test`.

## Acceptance Criteria

- [ ] `node --test .github/scripts/__tests__/repeated-failure-alert.test.js` passes all tests including the `Maint 52 Sync Dev Versions` body test.
- [ ] `python -m pytest tests/workflows/test_repeated_failure_alert_issue.py tests/workflows/test_repeated_failure_alert_workflow.py` passes including `tests/workflows/test_repeated_failure_alert_issue.py::test_maint52_alert_issue_targets_python_pytest_suite`.
- [ ] Deliberate break and revert: temporarily change `composeIssueBody` in `.github/scripts/repeated_failure_alert.js` to hardcode `node --test` on `.github/scripts/__tests__/` for `Maint 52 Sync Dev Versions`, confirm `python -m pytest tests/workflows/test_repeated_failure_alert_issue.py::test_maint52_alert_issue_targets_python_pytest_suite` fails, then revert the break and verify the test passes.

## Implementation Notes

Verified against `stranske/Workflows` commit `dff83611d069b8104d1c0a9c0c24eeab50e7c1dd`. Running `node` on `.github/scripts/repeated_failure_alert.js` `composeIssueBody` for `Maint 52 Sync Dev Versions` currently outputs `Add a regression test under .github/scripts/__tests__/` and the Node test runner gate instead of `tests/scripts/` and `pytest`.
