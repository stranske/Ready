# D3-unblock-sweep — 2026-11-30T00

**Unit:** D3-unblock-sweep-2026-11-30T00  
**Query time (UTC):** 2026-11-30T00:33:17Z  
**Sources:** `SUPPORTED_REPOS` line 59 in `[LOCAL_HOME]/.codex/bin/handoff.sh`; `gh` read-only.

**Covered this run (8):** Workflows, Travel-Plan-Permission, Trend_Model_Project, Portable-Alpha-Extension-Model, Counter_Risk, Manager-Database, Inv-Man-Intake, Pension-Data.

**Deferred (next run, array order):** Ready, trip-planner, learning-management-system, Fine-Art-Archive, Doc-Lineage, Deliverable-Render, Manager-Mosaic. **Skipped by policy:** stranske/Orchestrator.

## Constraint (strongest objection)

Track D prescribes GitHub mutations (issue bodies/labels, `agent:auto` on PRs, fix PRs on red `main`). **OFFLOAD WORKSPACE RULES forbid all of those in this invocation.** Below is live fleet state plus **recommended** actions for a stateful executor.

**Confidence:** high on issue/PR labels and consumer `main` CI conclusions; medium on Workflows default-branch health — named **Gate** on `main` last *completed* run is October failure while tip `75c3c48` shows **pending** with zero legacy statuses and no failed check-runs in the first 100 fetched (**would change my mind:** a completed green Gate run on `75c3c48` or a posted failing check-run on that SHA).

---

## Summary table

| Repo | Frozen found | Repaired (agent) | Left for owner | Silent stall (recommend) | Stalled PRs +`agent:auto` | Main branch (Gate/CI) | Agent-ready supply |
|------|-------------:|-----------------:|----------------|---------------------------|---------------------------|------------------------|-------------------:|
| Workflows | 0 | 0 | — | 0 | 0 (all `agent:*` PRs &lt;4h) | **Amber** (Gate run failure stale Oct; `75c3c48` pending) | 7 |
| Travel-Plan-Permission | 0 | 0 | — | 0 | 0 | Green (`CI` success 2026-11-29T17:05Z) | 0 |
| Trend_Model_Project | 0 | 0 | — | 0 | 0 | Green (`CI` success 2026-11-29T19:13Z) | 0 |
| Portable-Alpha-Extension-Model | 0 | 0 | — | 0 | 0 | Green (`CI` success 2026-11-29T17:05Z) | 0 |
| Counter_Risk | 0 | 0 | — | 0 | 0 | Green (`CI` success 2026-11-29T05:34Z) | 0 |
| Manager-Database | 0 | 0 | — | 0 | 0 | **Red** (`CI` failure [46293003280](https://github.com/stranske/Manager-Database/actions/runs/46293003280) @ 2026-11-29T18:03Z) | 0 |
| Inv-Man-Intake | 0 | 0 | — | 0 | 0 | Green (`CI` success 2026-11-29T05:35Z) | 0 |
| Pension-Data | 0 | 0 | — | 0 | 0 | Green (`CI` success 2026-11-29T05:35Z) | 0 |

**Priority labels (`priority:*` / open issues):** Workflows **5/17**; Travel-Plan-Permission **0/4**; Trend_Model_Project **0/2**; Portable-Alpha-Extension-Model **0/2**; Counter_Risk **0/2**; Manager-Database **0/2**; Inv-Man-Intake **0/2**; Pension-Data **0/2**. Consumer repos in this batch are tracker-only.

**Implementation-shaped issues missing `priority:*` (Workflows, opener-selectable):** [#5339](https://github.com/stranske/Workflows/issues/5339), [#5569](https://github.com/stranske/Workflows/issues/5569). Zizmor security batch (#5554–#5561) already carries `priority:normal`.

---

## Genuinely needs the owner

No open issues carry `needs-human` or `agents:auto-pilot-pause`.

**Adjacent (not step-1 frozen):** [#5356](https://github.com/stranske/Workflows/issues/5356) (`agents:paused`, `agents:formatted`) — opener-core parked for Codex worker fallback before GPT-5.6 Terra retirement. **Ask:** confirm successor models and dedup/fallback rules; then unpause and add `priority:*` if routing through opener.

---

## Notable follow-ups (steps 1–4)

### Frozen issues (1)

None repairable or blocked on `needs-human` / `agents:auto-pilot-pause`.

### Silent claims (1b)

None. No stale `status:in-progress` / `agent:*` without an open PR reference (&gt;12h) in this batch.

### Stalled agent PRs (2)

None requiring **new** `agent:auto` (&gt;4h since update). Active agent PRs on Workflows (#5584–#5600, #5304 with existing `agent:auto`) all updated within the last ~4h.

### Default branch (3)

- **Manager-Database:** Latest `main` **CI** **failure** on merge commit for rate-limit wrapper sync ([46293003280](https://github.com/stranske/Manager-Database/actions/runs/46293003280)). Multiple jobs failed at **lxml** wheel build on Python 3.14 (`libxml2`/`libxslt` dev packages). Treat as **mechanical CI/environment** until proven otherwise — executor should fix workflow deps or pin runner Python, not guess at product logic.
- **Workflows:** Tip `75c3c48` (2026-11-29T23:48Z) **pending**; last completed **Gate** workflow on `main` is stale failure (2026-10-16). No frozen issues; security PR wave active. Monitor Gate publisher / integration status on tip.
- **Others (this batch):** Latest **CI** check on `main` **success**.

### Supply (4)

Agent-ready (excluded labels per brief): Workflows **7** (#5339, #5554–#5561, #5569). All other covered repos **0** (dependency/metrics trackers only).

---

## Refutation lines

(none)

---

**Executor actions (non-offload):** Continue deferred seven repos on next D3 pass; repair Manager-Database `main` CI (lxml / Py3.14); add `priority:*` on Workflows #5339/#5569 if opener selection is intended; re-check Workflows `75c3c48` once Gate status publishes.