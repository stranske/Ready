# D3 unblock sweep — 2026-12-04T02

Read-only snapshot ~02:08–02:12 UTC. **Eight repositories covered** (fleet order, skipping Orchestrator): Workflows, Travel-Plan-Permission, Trend_Model_Project, Portable-Alpha-Extension-Model, Counter_Risk, Manager-Database, Inv-Man-Intake, Pension-Data. **Seven deferred** to the next run: Ready, trip-planner, learning-management-system, Fine-Art-Archive, Doc-Lineage, Deliverable-Render, Manager-Mosaic.

This invocation is an **offload**: no GitHub labels, issue bodies, comments, or PRs were changed. **Recommended** repairs for a mutating run are called out explicitly.

| Repository | Frozen found / repaired | Left for owner | Stalled agent PRs (add `agent:auto`) | Main branch Gate/CI | Agent-ready supply |
|---|---|---|---|---|---:|
| Workflows | 1 / 0 | [#5669](https://github.com/stranske/Workflows/issues/5669) — format-guard cap + evidence backlog | [#5697](https://github.com/stranske/Workflows/pull/5697), [#5651](https://github.com/stranske/Workflows/pull/5651), [#5606](https://github.com/stranske/Workflows/pull/5606) | Post CI **success** 01:56 UTC; named `Gate` on main last **failure** 2026-10-16 (no newer Gate on main) | 4 |
| Travel-Plan-Permission | 0 / 0 | — | — | Gate **success** 2026-12-03 | 0 |
| Trend_Model_Project | 0 / 0 | — | — | No `Gate` workflow; keepalive/PR health **success** | 0 |
| Portable-Alpha-Extension-Model | 0 / 0 | — | — | Gate **success** 2026-12-03 | 0 |
| Counter_Risk | 0 / 0 | — | — | No `Gate` workflow; fleet health **success** | 0 |
| Manager-Database | 0 / 0 | — | — | No `Gate` workflow; fleet health **success** (one run in progress) | 0 |
| Inv-Man-Intake | 0 / 0 | — | — | Fleet health **success** | 0 |
| Pension-Data | 0 / 0 | — | — | Fleet health **success** | 0 |

## Frozen / pause issues

- **Workflows [#5669](https://github.com/stranske/Workflows/issues/5669)** — `agents:auto-pilot-pause` (not `needs-human`). Format-guard hit attempt cap after path-validation failures on workflow-name citations; closer-core parked evidence follow-up for #5655. Tasks are checked; acceptance criteria still open. Opener comment states opener-core will rewrite without owner action — **not agent-repairable in this sweep** without a validated body rewrite and live artifact checks. **Leave labelled.**

No open issues carried `needs-human` in the covered repos. Dependency dashboards and durable trackers untouched.

## Silent stale claims (1b)

None in covered repos: zero open issues with `status:in-progress` or `agent:*` issue labels.

**Priority labels** (priority-labelled / open non-tracker, non-dependency implementation issues): Workflows **2/5** — unprioritized: [#5569](https://github.com/stranske/Workflows/issues/5569), [#5356](https://github.com/stranske/Workflows/issues/5356), [#5339](https://github.com/stranske/Workflows/issues/5339). Other covered repos: **0/0** (trackers only).

## Stalled agent PRs (>4h, `agent:*` present, no `agent:auto`)

| PR | Agent label | Last update | Note |
|---|---|---|---|
| [#5697](https://github.com/stranske/Workflows/pull/5697) | `agent:cursor` | 2026-12-03T20:15Z | `agents:local-loop` — add **`agent:auto`** per stall policy |
| [#5651](https://github.com/stranske/Workflows/pull/5651) | `agent:gemini` | 2026-12-03T04:47Z | `agents:local-loop` — add **`agent:auto`** |
| [#5606](https://github.com/stranske/Workflows/pull/5606) | `agent:cursor` | 2026-12-01T10:47Z | `agents:local-loop` — add **`agent:auto`** |

Active agent PRs updated within 4h (no action): #5674, #5598, #5710, #5707, #5630, #5304.

## Default branch

No **current** mechanical red default branch in covered repos at tip (`Maint 46 Post CI` green on Workflows). The workflow file named `Gate` on `main` last completed with **failure** on 2026-10-16; nothing newer on that workflow — treat as stale unless a mutating run re-dispatches Gate and confirms still broken.

## Genuinely needs the owner

| Issue | One-line ask |
|---|---|
| [Workflows #5669](https://github.com/stranske/Workflows/issues/5669) | After maint-71 success runs (2 since 2026-12-03), is post-#5657 pytest + consumer PR #2569 evidence sufficient to clear acceptance and unpark, or is scope obsolete? |

## REFUTED

(none — no issue claim was checked against live tip and found invalid)