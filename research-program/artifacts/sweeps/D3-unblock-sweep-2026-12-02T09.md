# D3 unblock sweep — 2026-12-02T09

**Run:** attempt 1 · checked at `2026-12-02T09:23:24Z`  
**Mode:** offload (read-only on GitHub — no label/PR/issue edits applied; actions listed below for the owning automation)

## Coverage

| Status | Repositories |
|--------|----------------|
| **Covered (8)** | Workflows, Travel-Plan-Permission, Trend_Model_Project, Portable-Alpha-Extension-Model, Counter_Risk, Manager-Database, Inv-Man-Intake, Pension-Data |
| **Deferred (7)** | Ready, trip-planner, learning-management-system, Fine-Art-Archive, Doc-Lineage, Deliverable-Render, Manager-Mosaic |
| **Skipped** | Orchestrator (lane policy) |

## Summary table

| Repo | Frozen repaired | Frozen (owner) | Silent claims released | Stalled PR re-route | Default branch | Agent-ready supply |
|------|-----------------|----------------|------------------------|---------------------|----------------|-------------------|
| Workflows | 0 | 0† | 0 | **1 pending** (#5606) | green‡ | 2 |
| Travel-Plan-Permission | 0 | 0 | 0 | 0 | green | 0 |
| Trend_Model_Project | 0 | 0 | 0 | 0 | green | 0 |
| Portable-Alpha-Extension-Model | 0 | 0 | 0 | 0 | green | 0 |
| Counter_Risk | 0 | 0 | 0 | 0 | green | 0 |
| Manager-Database | 0 | 0 | 0 | 0 | green | 0 |
| Inv-Man-Intake | 0 | 0 | 0 | 0 | green | 0 |
| Pension-Data | 0 | 0 | 0 | 0 | green | 0 |

†No `needs-human` / `agents:auto-pilot-pause` in this pass; see owner queue below.  
‡No failing `Gate` or other workflow run on `main` in the last 50 runs; HEAD `9233b7d` (2026-12-02).

## Priority label gap (opener selection)

| Repo | Open impl. issues (excl. `tracker:durable`, `dependencies`) | With `priority:*` |
|------|--------------------------------------------------------------|-------------------|
| Workflows | 3 (#5569, #5356, #5339) | 0 |

Consumer repos in this batch have no non-tracker implementation issues open.

## Actions for owning automation (not applied in offload)

1. **Stalled agent PR —** [stranske/Workflows#5606](https://github.com/stranske/Workflows/pull/5606): `agent:cursor`, last update `2026-12-01T10:47:17Z` (~23h). **Add** label `agent:auto` (keep `agent:cursor` and `agents:local-loop`). PR Gate checks are green; stall is capacity routing, not CI.

## Genuinely needs the owner

| Issue | Reason |
|-------|--------|
| [stranske/Workflows#5356](https://github.com/stranske/Workflows/issues/5356) | Parked with `agents:paused`; opener/closer comments cite an **owner decision** on shared Codex worker fallback policy before GPT-5.6 Terra retires (2026-12-23) — product/policy, not an agent-editable spec gap. |

**Note:** #5569 (API rate limit alert) and #5339 (backplane registry freshness) are agent-readable but lack `priority:*`, so the opener lane cannot rank them until a priority label is added (human or policy bot).

## Frozen issues (`needs-human` / `agents:auto-pilot-pause`)

None in the eight repos checked (label-filtered `gh issue list`).

## Silent claims (`status:in-progress` / `agent:*` on issues, >12h, no linked open PR)

None.

## Branch CI (step 3)

All eight repos: recent `main` activity and health/PR workflows succeeding; no actionable red default-branch failure in the last 50 `main` runs per repo. Historical Workflows `Gate` failure on `main` (2026-10-16) is not the latest run pattern (no newer failing `Gate` on `main` in the sampled window).

## Agent-ready supply (step 4)

Counts exclude `needs-human`, `agents:pause*`, `status:in-progress`, `tracker:durable`, `dependencies`, `epic`. Fleet segment total **2**, both in Workflows.

---

*End of sweep artifact.*