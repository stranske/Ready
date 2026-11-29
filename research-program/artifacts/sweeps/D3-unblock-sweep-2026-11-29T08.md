# D3 unblock sweep — 2026-11-29T08

**Run:** attempt 1 · **checked** 2026-11-29T08:20Z (local) · **mode:** offload (read-only GitHub; actions below are *recommended* for a writer session).

**Covered (8/15 fleet repos, order from `SUPPORTED_REPOS`):** Workflows, Travel-Plan-Permission, Trend_Model_Project, Portable-Alpha-Extension-Model, Counter_Risk, Manager-Database, Inv-Man-Intake, Pension-Data.

**Deferred next run:** Ready, trip-planner, learning-management-system, Fine-Art-Archive, Doc-Lineage, Deliverable-Render, Manager-Mosaic. (**Orchestrator** skipped per policy; not counted in the eight.)

## Summary table

| Repo | Frozen found | Frozen repaired | Left for owner | Silent claims released | Stalled PRs → `agent:auto` | Default branch (Gate / CI) | Agent-ready supply |
|------|-------------:|----------------:|----------------|----------------------:|---------------------------:|----------------------------|-------------------:|
| Workflows | 0 | 0 | 0 | 0 | 0 | Gate **failure** (2026-10-16, manual); no fresher Gate/CI on `main` in query window | 14 |
| Travel-Plan-Permission | 0 | 0 | 0 | 0 | 0 | Gate success · CI success | 0 |
| Trend_Model_Project | 0 | 0 | 0 | 0 | 0 | CI **success** (2026-11-28) | 2 |
| Portable-Alpha-Extension-Model | 0 | 0 | 0 | 0 | 0 | Gate success · CI success | 0 |
| Counter_Risk | 0 | 0 | 0 | 0 | 0 | CI success | 0 |
| Manager-Database | 0 | 0 | 0 | 0 | 0 | CI **failure** (2026-11-28) | 2 |
| Inv-Man-Intake | 0 | 0 | 0 | 0 | 0 | CI success | 0 |
| Pension-Data | 0 | 0 | 0 | 0 | 0 | CI success | 0 |

## Step 1 — frozen issues (`needs-human`, `agents:auto-pilot-pause`)

None open in this batch (label search per repo).

## Step 1b — silent claims & `priority:*` coverage

- **Silent claims** (`status:in-progress` or `agent:*`, stale >12h, no blocking open PR): **none** in this batch.
- **`priority:*` vs open issues** (opener cannot select without priority):
  - **Workflows:** 10 / 24 labeled (14 implementation/sync/bot issues lack `priority:*`; security cluster 5551–5559 is labeled).
  - **All other repos in this batch:** 0 / N where N>0; every open issue is `tracker:durable`, `sync`/`automated`, or dependency dashboard — not opener backlog.

## Step 2 — stalled agent PRs (>4h, has `agent:*`)

| Repo | PR | Status |
|------|-----|--------|
| Workflows | [#5304](https://github.com/stranske/Workflows/pull/5304) | Updated 2026-11-29T07:26Z; already has `agent:auto` — **no action** |
| Others | — | No open PRs with `agent:*` |

## Step 3 — red default branch

| Repo | Finding | Recommended action |
|------|---------|-------------------|
| **Manager-Database** | Latest **CI** on `main` failed ([run 46176831352](https://github.com/stranske/Manager-Database/actions/runs/46176831352)): `tests.test_github_rate_limited_wrapper_sync::test_github_rate_limited_wrapper_has_expected_exports` — wrapper out of sync with approved fixture. **Mechanical.** | Sync `github_rate_limited_wrapper` (or fixture) in a PR; issues [#1966](https://github.com/stranske/Manager-Database/issues/1966)/[#1967](https://github.com/stranske/Manager-Database/issues/1967) already track sync-context failures. |
| **Workflows** | Latest **Gate** on `main` is **failure** from 2026-10-16 (`workflow_dispatch` only); no push-triggered Gate/CI failure newer than that in `gh run list`. | Treat as **stale signal** unless branch protection still requires Gate on every push; re-run Gate on current `main` or confirm protection checks before investing in a fix. |
| Others in batch | Latest Gate and/or CI **success** on `main`. | — |

## Step 4 — supply

See table. **Workflows** is the only repo here with meaningful opener supply (14). Consumer repos in this batch are tracker/sync-heavy or empty.

## Genuinely needs the owner

Nothing carrying `needs-human` in this batch. Related human gate (not relabeled):

- **Workflows PR [#5409](https://github.com/stranske/Workflows/pull/5409)** — records owner approval for Trend round-2 candidate; documentation/audit PR, not an auto-pilot issue. **Ask:** confirm merge policy for audit-only PRs once CI is green.

## REFUTATION lines

*(none — sync tracker issues #6269/#6270 and #1966/#1967 still match failing sync/CI context; Trend `main` CI is green but those issues target sync-PR matrix legs, not plain `main` success alone.)*

## Offload note

Label edits, issue body fixes, and PR creation were **not** applied in this invocation per offload policy. Re-run without offload or hand recommended rows to opener/closer lanes.