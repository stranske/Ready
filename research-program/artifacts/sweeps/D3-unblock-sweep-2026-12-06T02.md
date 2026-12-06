# D3-unblock-sweep — 2026-12-06T02

**Unit:** D3-unblock-sweep-2026-12-06T02 (attempt 2)  
**Query time (UTC):** 2026-12-06T03:17:42Z  
**Sources:** `SUPPORTED_REPOS` line 59 in `[LOCAL_HOME]/.codex/bin/handoff.sh`; `gh` read-only.

**Covered this run (8):** Workflows, Travel-Plan-Permission, Trend_Model_Project, Portable-Alpha-Extension-Model, Counter_Risk, Manager-Database, Inv-Man-Intake, Pension-Data.

**Deferred (next run, array order):** Ready, trip-planner, learning-management-system, Fine-Art-Archive, Doc-Lineage, Deliverable-Render, Manager-Mosaic. **Skipped by policy:** stranske/Orchestrator.

## Constraint (strongest objection)

Track D prescribes GitHub mutations (issue bodies/labels, `agent:auto` on stalled PRs, fix PRs on red `main`). **OFFLOAD WORKSPACE RULES forbid all of those in this invocation.** Below is live fleet state plus **recommended** actions for a stateful executor.

**Confidence:** high on frozen/silent/stall/supply counts and consumer **`CI` / Gate Fork** on current `main` tips; medium on **Workflows** default-branch health — tip `7cdf6d2` has no completed **`Gate`** on that SHA (last **`Gate`** on `main`: failure on `12cea89`, 2026-10-16). Would change my mind: a green **Gate** run on `7cdf6d2`.

---

## Summary table

| Repo | Frozen found | Repaired (agent) | Left for owner | Silent stall (recommend) | Stalled PRs +`agent:auto` | Main branch (Gate/CI) | Agent-ready supply |
|------|-------------:|-----------------:|----------------|---------------------------|---------------------------|------------------------|-------------------:|
| Workflows | 0 | 0 | — | 0 | **4** (#5606 ~112.5h, #5651 ~70.5h, #5697 ~55h, #5751 ~10.2h) | **Amber** (no Gate on tip `7cdf6d2`; tip commit status pending) | 2 |
| Travel-Plan-Permission | 0 | 0 | — | 0 | 0 | Green (Gate Fork success on tip `be690e0`) | 1 |
| Trend_Model_Project | 0 | 0 | — | 0 | 0 | Green (**CI** success on tip `8844785`; Settings Effectiveness job failed separately) | 0 |
| Portable-Alpha-Extension-Model | 0 | 0 | — | 0 | 0 | **Red `CI`** (failure on tip `7d22e76` — Black `tests/test_tracing.py`) | 0 |
| Counter_Risk | 0 | 0 | — | 0 | 0 | Green (Gate Fork success on tip `b21a3cc`) | 0 |
| Manager-Database | 0 | 0 | — | 0 | 0 | Green (**CI** success on tip `e3cc6e7`) | 0 |
| Inv-Man-Intake | 0 | 0 | — | 0 | 0 | Green (Gate Fork success on tip `313504b`) | 0 |
| Pension-Data | 0 | 0 | — | 0 | 0 | Green (Gate Fork success on tip `8ec05a3`) | 0 |

**Priority labels (`priority:*` / open issues, `gh issue list --limit 100`):** Workflows **3/15**; Travel-Plan-Permission **1/5**; Trend_Model_Project **0/2**; Portable-Alpha-Extension-Model **0/2**; Counter_Risk **0/2**; Manager-Database **0/2**; Inv-Man-Intake **0/2**; Pension-Data **0/2**. Shortfalls are mostly `tracker:durable` dashboards; **Workflows** agent-ready **#5339**, **#5569** still lack `priority:*` (opener cannot rank them). **Travel** agent-ready **#1805** has `priority:normal`.

**Agent-ready with `priority:*` (opener-selectable):** Travel-Plan-Permission **1** ([#1805](https://github.com/stranske/Travel-Plan-Permission/issues/1805)); Workflows **0** (only agent-ready items are automated alerts without priority).

---

## Genuinely needs the owner

No open issues carry `needs-human` or `agents:auto-pilot-pause` in this batch.

**Adjacent (not step-1 frozen; `agents:paused`):**

- [#5356](https://github.com/stranske/Workflows/issues/5356) — Codex worker fallback before model retirement. **Ask:** confirm successor models and deduplication policy; unpause and add `priority:*` if routing through opener.
- [#5725](https://github.com/stranske/Workflows/issues/5725) — evidence collection for #5655. **Ask:** confirm intended successor agent/model.
- [#5760](https://github.com/stranske/Workflows/issues/5760), [#5761](https://github.com/stranske/Workflows/issues/5761) — backlog evidence tasks (formatted/paused). **Ask:** release to opener when evidence targets are current.

OWNER_QUESTION: {"question": "For Workflows #5356 and #5725, confirm model/agent routing so paused issues can re-enter the opener queue?", "default": "Leave paused until owner returns; do not auto-unpause.", "expires_days": 7}

---

## Notable follow-ups (steps 1–4)

### Frozen issues (1)

None with `needs-human` / `agents:auto-pilot-pause`.

### Silent claims (1b)

None. No stale `status:in-progress` / `agent:*` on open issues without a matching open PR (>12h).

### Stalled agent PRs (2)

Recommend add **`agent:auto`** (keep existing `agent:*` labels) on:

- [**#5606**](https://github.com/stranske/Workflows/pull/5606) — `agent:cursor`, last update `2026-12-01T10:47:17Z`, ~112.5h.
- [**#5651**](https://github.com/stranske/Workflows/pull/5651) — `agent:gemini`, last update `2026-12-03T04:47:15Z`, ~70.5h.
- [**#5697**](https://github.com/stranske/Workflows/pull/5697) — `agent:cursor`, last update `2026-12-03T20:15:26Z`, ~55h.
- [**#5751**](https://github.com/stranske/Workflows/pull/5751) — `agent:vibe`, last update `2026-12-05T17:05:00Z`, ~10.2h.

Other open Workflows agent PRs updated within 4h (e.g. #5724, #5710, #5630).

### Default branch (3)

- **Portable-Alpha-Extension-Model:** Latest **`CI`** on `main` tip **`7d22e76`** failed **2026-12-05T01:16Z** — `black --check`: `tests/test_tracing.py` would be reformatted. **Recommend:** mechanical PR (run Black on that file). Open PR [#2569](https://github.com/stranske/Portable-Alpha-Extension-Model/pull/2569) is sync-only; does not fix lint.
- **Workflows:** Tip `7cdf6d2`; no **`Gate`** completion on tip; recent `main` activity includes campaign **Merge Sync PRs** failure (mechanical/campaign, not product Gate). Treat as **amber** until Gate runs green on tip.
- **Trend_Model_Project:** Tip **`CI`** green; scheduled **Settings Effectiveness Evaluation** failed on tip (four settings not wired through pipeline — **product/defect**, file issue rather than mechanical gate fix).
- **Others (this batch):** Latest **`CI`** or **Gate Fork** on current `main` tip **success**.

### Supply (4)

Agent-ready counts in summary table. Six repos in this batch have **0** agent-ready issues (only durable trackers or work in flight on PRs). **Workflows** supply **#5339**, **#5569** are automated monitors, not ranked implementation work.

---

## REFUTATION lines

(none in this batch)