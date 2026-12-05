# D3 unblock sweep — 2026-12-05T18 (attempt 1)

**Offload mode:** GitHub reads only — no label edits, issue edits, comments, or PRs from this run. **Recommended remedies** are listed for a writer session to apply.

**Run budget:** 8 repos processed (order from `SUPPORTED_REPOS` in `handoff.sh`). **Deferred to next run:** `Ready`, `trip-planner`, `learning-management-system`, `Fine-Art-Archive`, `Doc-Lineage`, `Deliverable-Render`, `Manager-Mosaic`. **Skipped by policy:** `Orchestrator`.

Check time: 2026-12-05T18:44Z.

## Summary table

| Repo | Frozen repaired | Frozen (owner) | Silent claims released | Stalled PRs → `agent:auto` | Default branch (Gate/CI) | Agent-ready supply |
|------|-----------------|----------------|--------------------------|----------------------------|--------------------------|-------------------|
| Workflows | 0 | 0 | 0 | 3 (recommended) | No `CI` workflow; last `Gate` on `main` is 2026-10-16 dispatch **failure** (stale) | 5 |
| Travel-Plan-Permission | 0 | 0 | 0 | 0 | **Green** — latest `main` **CI** `push` success 2026-12-05 | 1 |
| Trend_Model_Project | 0 | 0 | 0 | 0 | **Green** — latest `main` **CI** `push` success 2026-12-05 | 0 |
| Portable-Alpha-Extension-Model | 0 | 0 | 0 | 0 | **Red** — latest `main` **CI** `push` **failure** (Black) | 0 |
| Counter_Risk | 0 | 0 | 0 | 0 | **Green** — latest `main` **CI** `push` success 2026-12-05 | 0 |
| Manager-Database | 0 | 0 | 0 | 0 | **Green** — latest `main` **CI** `push` success 2026-12-05 (prior push failed) | 0 |
| Inv-Man-Intake | 0 | 0 | 0 | 0 | **Green** — latest `main` **CI** `push` success 2026-12-05 | 0 |
| Pension-Data | 0 | 0 | 0 | 0 | **Green** — latest `main` **CI** `push` success 2026-12-05 | 0 |

## Genuinely needs the owner

None with `needs-human` or `agents:auto-pilot-pause` in the eight repos covered.

**Parked backlog (not opener-selectable):** [Workflows#5356](https://github.com/stranske/Workflows/issues/5356) — `agents:paused`; needs an owner decision on Codex worker fallback before GPT-5.6 Terra retires.

**Evidence-gated backlog:** [Workflows#5725](https://github.com/stranske/Workflows/issues/5725) — `agents:paused` + `priority:normal`; closer parked for full-suite pytest receipt, Maint 71 thread disposition, and sync-core readback (not agent-fixable without those artifacts).

## Priority label gap (`priority:*` vs open issues)

| Repo | Counts | Notes |
|------|--------|-------|
| Workflows | 4 / 16 | Implementation gaps without `priority:*`: [#5569](https://github.com/stranske/Workflows/issues/5569) (rate-limit alert). Trackers/automation/paused account for the rest. |
| Travel-Plan-Permission | 1 / 5 | Gap is trackers only. |
| Trend_Model_Project | 0 / 2 | Trackers only. |
| Portable-Alpha-Extension-Model | 0 / 2 | Trackers only; [#2570](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2570) closed. |
| Counter_Risk | 0 / 2 | Trackers only. |
| Manager-Database | 0 / 2 | Trackers only (prior impl issues closed). |
| Inv-Man-Intake | 0 / 2 | Trackers only. |
| Pension-Data | 0 / 2 | Trackers only. |

**Recommended:** Add `priority:normal` (or appropriate tier) to Workflows#5569 if the opener should pick up the rate-limit alert; otherwise treat as automation-only.

## Step 1 — Frozen issues

No open issues labelled `needs-human` or `agents:auto-pilot-pause` in repos covered this run.

## Step 1b — Silent claims

No `status:in-progress` on open issues in covered repos. No open issues with `agent:*` labels stale >12h without a matching open PR. Active work has live PRs (e.g. Workflows#5754/#5755 → PRs #5756/#5759; Travel#1805 → PR #1810).

## Step 2 — Stalled agent PRs (>4h without update, missing `agent:auto`)

**Recommended** add `agent:auto` (keep existing `agent:*`):

| PR | Age | Agent label |
|----|-----|-------------|
| [Workflows#5697](https://github.com/stranske/Workflows/pull/5697) | ~46h | `agent:cursor` |
| [Workflows#5651](https://github.com/stranske/Workflows/pull/5651) | ~62h | `agent:gemini` |
| [Workflows#5606](https://github.com/stranske/Workflows/pull/5606) | ~104h | `agent:cursor` |

All three carry `agents:local-loop`; none have `agent:auto`.

## Step 3 — Red default branch

**Portable-Alpha-Extension-Model:** Run [47460190500](https://github.com/stranske/Portable-Alpha-Extension-Model/actions/runs/47460190500) — job `Python CI / lint-format` — Black would reformat `tests/test_tracing.py`. **Mechanical fix:** format that file on `main` (PR). Recommended for a writer session.

**Workflows:** No `CI` workflow; recent `main` activity is automation workflows, not product Gate/CI. Last `Gate` `workflow_dispatch` on `main` failed 2026-10-16.

Other covered repos: latest `main` **CI** `push` succeeded (see table).

## Step 4 — Supply

Agent-ready = open, excluding `needs-human`, `agents:pause`, `agents:paused`, `status:in-progress`, `tracker:durable`, `dependencies`, `epic`.

| Repo | Agent-ready |
|------|-------------|
| Workflows | 5 (#5755, #5754, #5752, #5569, #5339) |
| Travel-Plan-Permission | 1 (#1805) |
| Trend_Model_Project | 0 |
| Portable-Alpha-Extension-Model | 0 |
| Counter_Risk | 0 |
| Manager-Database | 0 |
| Inv-Man-Intake | 0 |
| Pension-Data | 0 |