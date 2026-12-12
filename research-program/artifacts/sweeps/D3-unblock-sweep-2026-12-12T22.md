# D3-unblock-sweep — 2026-12-12T22

**Unit:** D3-unblock-sweep-2026-12-12T22 (attempt 1)  
**Query time (UTC):** 2026-12-12T22:21:18Z  
**Sources:** `SUPPORTED_REPOS` in `[LOCAL_HOME]/.codex/bin/handoff.sh`; `gh` read-only.

**Covered this run (8):** Workflows, Travel-Plan-Permission, Trend_Model_Project, Portable-Alpha-Extension-Model, Counter_Risk, Manager-Database, Inv-Man-Intake, Pension-Data.

**Deferred (next run, array order):** Ready, trip-planner, learning-management-system, Fine-Art-Archive, Doc-Lineage, Deliverable-Render, Manager-Mosaic. **Skipped by policy:** stranske/Orchestrator.

**Fleet note:** `~/.codex/status/fleet-status.md` (2026-12-12T22:01Z) reports **no system failures**; 14 check-in stalled warnings (including PR-Workflows-5889, PR-Workflows-5904).

## Constraint (strongest objection)

Track D prescribes GitHub mutations (issue bodies/labels, `agent:auto` on stalled PRs, fix PRs on red `main`). **OFFLOAD WORKSPACE RULES forbid all of those in this invocation.** Below is live fleet state plus **recommended** actions for a stateful executor.

**Confidence:** high on frozen/silent/stall/supply counts for this batch; high that consumer `main` tips show **0** failing check-runs on tip; medium on **Workflows** default-branch colour — tip `2de10c4` is clean now, but the last completed workflow named **Gate** on `main` remains **failure** (2026-10-16). Would change my mind: a failed Gate/CI run on the current `main` SHA.

---

## Summary table

| Repo | Frozen found | Repaired (agent) | Left for owner | Silent stall (recommend) | Stalled PRs +`agent:auto` | Main branch (Gate/CI) | Agent-ready supply |
|------|-------------:|-----------------:|----------------|---------------------------|---------------------------|------------------------|-------------------:|
| Workflows | 0 | 0 | — | 0 | **2** (#5878 ~58h, #5606 ~276h) | **Amber** (tip `2de10c4`, 0 failures on-tip; last **Gate** on `main` **failure** 2026-10-16) | 4 |
| Travel-Plan-Permission | 0 | 0 | — | 0 | 0 | Green (tip `50994c5`) | 1 |
| Trend_Model_Project | 0 | 0 | — | 0 | 0 | Green (tip `1388646`) | 1 |
| Portable-Alpha-Extension-Model | 0 | 0 | — | 0 | 0 | Green (tip `222c479`) | 1 |
| Counter_Risk | 0 | 0 | — | 0 | 0 | Green (tip `1851e16`) | 1 |
| Manager-Database | 0 | 0 | — | 0 | 0 | Green (tip `92c3a54`) | 1 |
| Inv-Man-Intake | 0 | 0 | — | **1** (#1167 ~20h, no PR) | 0 | Green (tip `0d41080`) | 0 |
| Pension-Data | 0 | 0 | — | 0 | 0 | Green (tip `890f4a5`) | 1 |

**Priority labels (`priority:*` / open issues, limit 60):** Workflows **2/14**; Travel-Plan-Permission **0/5**; Trend_Model_Project **0/3**; Portable-Alpha-Extension-Model **0/3**; Counter_Risk **0/3**; Manager-Database **0/3**; Inv-Man-Intake **1/3**; Pension-Data **0/3**. Gaps are mostly `tracker:durable` rows, sync/auth automation, or issues without rankings ([#5931](https://github.com/stranske/Workflows/issues/5931) has no `priority:*`).

**Opener-selectable (agent-ready + `priority:*`, not paused):** **1** in this batch — [#5894](https://github.com/stranske/Workflows/issues/5894) (`priority:high`) is credential maintenance, not implementation work.

---

## Genuinely needs the owner

| Issue | Reason |
|-------|--------|
| [#5894](https://github.com/stranske/Workflows/issues/5894) | `CODEX_AUTH_JSON` GitHub secret expires ~2026-12-13 14:59 UTC — requires `codex login --device-auth` and updating the repo/org secret (not agent-fixable). |

No open issues carry `needs-human` in this batch.

---

## Notable follow-ups (steps 1–4)

### Frozen issues

None with `needs-human` or `agents:auto-pilot-pause`. ([#5856](https://github.com/stranske/Workflows/issues/5856) from prior sweeps is **closed** — no longer frozen.)

### Silent claims (1b)

[**#1167**](https://github.com/stranske/Inv-Man-Intake/issues/1167) — `status:in-progress` + `experiment:reserved` + `priority:high`, last update 2026-12-12T02:45:51Z (~20h), **no open PR** referencing it. Opener comment (2026-12-12T00:57Z) reserved for a comparative experiment with “start as usual after 3h if no experiment launches”; that grace period is long past. **Recommend:** remove `status:in-progress` (and consider clearing `experiment:reserved` if Orchestrator is not actively running the experiment) so opener-core can select the issue.

### Stalled agent PRs (2)

Recommend add **`agent:auto`** (keep existing `agent:codex` / `agent:cursor`) on:

- [**#5878**](https://github.com/stranske/Workflows/pull/5878) — `agent:codex` + `agents:local-loop`, last update `2026-12-10T12:16:41Z`, ~58h.
- [**#5606**](https://github.com/stranske/Workflows/pull/5606) — `agent:cursor` + `agents:local-loop` + `autofix:escalated`, last update `2026-12-01T10:47:17Z`, ~276h.

Other `agent:*` PR on Workflows ([#5857](https://github.com/stranske/Workflows/pull/5857), `agent:cursor`) updated within 4h — not stalled.

### Default branch (3)

No mechanical fix PR recommended in this batch. Seven consumer repos: latest `main` tips have **0** failing check-runs. **Workflows:** amber per last completed **Gate** on `main` (2026-10-16 failure); current tip workflows largely success/skipped.

### Supply (4)

Counts in summary table (excludes `needs-human`, `agents:pause`, `agents:paused`, `status:in-progress`, `tracker:durable`, `dependencies`, `epic`).

**Workflows (4):** [#5931](https://github.com/stranske/Workflows/issues/5931) model pin refresh (no priority), [#5908](https://github.com/stranske/Workflows/issues/5908) consumer drift, [#5894](https://github.com/stranske/Workflows/issues/5894) auth expiry, [#5339](https://github.com/stranske/Workflows/issues/5339) registry tracker.

**Consumers (1 each except Inv-Man-Intake):** Travel [#1822](https://github.com/stranske/Travel-Plan-Permission/issues/1822), Trend [#6310](https://github.com/stranske/Trend_Model_Project/issues/6310), PAEM [#2581](https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2581), Counter_Risk [#1313](https://github.com/stranske/Counter_Risk/issues/1313), Manager-Database [#2028](https://github.com/stranske/Manager-Database/issues/2028), Pension-Data [#1114](https://github.com/stranske/Pension-Data/issues/1114).

---

## REFUTATION lines

_(none this run)_

---

## Actions for stateful executor (offload could not apply)

1. `gh pr edit 5878 -R stranske/Workflows --add-label agent:auto`
2. `gh pr edit 5606 -R stranske/Workflows --add-label agent:auto`
3. `gh issue edit 1167 -R stranske/Inv-Man-Intake --remove-label status:in-progress` (and clear `experiment:reserved` if no active experiment)
4. Owner: refresh `CODEX_AUTH_JSON` per [#5894](https://github.com/stranske/Workflows/issues/5894) before 2026-12-13 14:59 UTC