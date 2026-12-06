# D3 unblock sweep — 2026-12-06T11

**Run:** attempt 1 · check date 2026-12-06 (UTC)  
**Mode:** Cursor offload (read-only on GitHub — no label edits, issue edits, or PR changes applied here)  
**Repos covered (8/15):** Workflows, Travel-Plan-Permission, Trend_Model_Project, Portable-Alpha-Extension-Model, Counter_Risk, Manager-Database, Inv-Man-Intake, Pension-Data  
**Deferred (next run):** Ready, trip-planner, learning-management-system, Fine-Art-Archive, Doc-Lineage, Deliverable-Render, Manager-Mosaic · **Skipped:** Orchestrator (policy)

---

## Summary table

| Repo | Frozen found | Frozen repaired | Left for owner | Stalled PRs → add `agent:auto` | Default branch (Gate/CI) | Agent-ready supply |
|------|-------------:|----------------:|----------------|--------------------------------|--------------------------|-------------------:|
| Workflows | 0 | 0 | 0 | 4 (#5751, #5697, #5651, #5606) | **Gate `main` last run FAIL** (2026-10-16); see §3 | 3 |
| Travel-Plan-Permission | 0 | 0 | 0 | 0 | green (recent `main` runs success) | 0 |
| Trend_Model_Project | 0 | 0 | 0 | 0 | green | 0 |
| Portable-Alpha-Extension-Model | 0 | 0 | 0 | 0 | green (`main` Gate success 2026-12-03) | 0 |
| Counter_Risk | 0 | 0 | 0 | 0 | green (no `Gate` workflow on `main`; health jobs success) | 0 |
| Manager-Database | 0 | 0 | 0 | 0 | green | 0 |
| Inv-Man-Intake | 0 | 0 | 0 | 0 | green | 0 |
| Pension-Data | 0 | 0 | 0 | 0 | green | 0 |

---

## 1 · Frozen issues (`needs-human`, `agents:auto-pilot-pause`)

None in the eight repos scanned.

**Related (not step-1 labels):** `stranske/Workflows#5356` is `agents:paused` for Codex fallback / model-retirement policy — genuinely needs owner product decision before opener work, not an agent-format unblock.

## 1b · Silent claims & `priority:*` gap

- **Silent claims released:** none. Only `agent:*`/`status:in-progress` candidate was `Workflows#3123` (`agent:needs-attention`, `tracker:durable`) — updated 2026-12-06, not stale; bot tracker, not an implementation claim.
- **`priority:*` vs open issues (opener cannot select without priority):**
  - **Workflows:** 2 / 15 (only `priority:normal` on paused backlog `#5760`, `#5725`; no priority on automation issues or trackers).
  - **All other repos this run:** 0 / N — every open issue is `tracker:durable` (dashboards/metrics); expected, not opener backlog.

## 2 · Stalled agent PRs (>4h, has `agent:*`, missing `agent:auto`)

Apply on live lane (not applied in offload):

| PR | Repo | Stall (~h) | Existing agent label |
|----|------|-----------:|----------------------|
| [#5751](https://github.com/stranske/Workflows/pull/5751) | Workflows | 18 | `agent:vibe` |
| [#5697](https://github.com/stranske/Workflows/pull/5697) | Workflows | 63 | `agent:cursor` |
| [#5651](https://github.com/stranske/Workflows/pull/5651) | Workflows | 78 | `agent:gemini` |
| [#5606](https://github.com/stranske/Workflows/pull/5606) | Workflows | 120 | `agent:cursor` |

**Command template:** `gh pr edit -R stranske/Workflows <n> --add-label agent:auto`

## 3 · Red default branch

### Workflows — action warranted (stale signal)

- Latest **`Gate` on `branch=main`:** failure, [run 38938420079](https://github.com/stranske/Workflows/actions/runs/38938420079) (2026-10-16, `workflow_dispatch`).
- **Failure:** `tests/workflows/test_agents_guard_registry_enabled.py` — enabled-agent list includes `muse` but pinned expectation omits it (mechanical pin/count drift).
- **Caveat (confidence ~0.85):** `main` tip 2026-12-06; recent **PR** Gate runs are green. If `main` Gate is no longer push-triggered, re-dispatch Gate on `main` or adjust the sweep rule — but per brief, the recorded `main` Gate conclusion is still **failure**.
- **Recommended fix:** PR updating the pinned enabled-route list in that test (or registry artifact) to match shipped `muse` route; then re-run Gate on `main`.

Other repos in this batch: no failing Gate/CI on recent `main` activity.

## 4 · Supply notes

- **Workflows agent-ready (3):** `#5762` consumer drift, `#5569` API rate alert, `#5339` backplane freshness — automation/sync issues, not typical opener implementation cards; paused backlog `#5760` / `#5725` / `#5356` are excluded from supply count.
- **Seven smaller repos:** supply **0** — open issues are durable trackers only; refill lane owns new work.

## Genuinely needs the owner

None with `needs-human` in this batch. See `#5356` above for paused owner-only model/fallback policy.

## Refutations

(none identified this run)

---

## Orchestrator handoff

1. Add `agent:auto` to the four Workflows PRs listed.  
2. Either heal `main` Gate pin test or document that `main` Gate dispatch is obsolete.  
3. Continue sweep at **Ready** on the next D3 run (checkpoint below).