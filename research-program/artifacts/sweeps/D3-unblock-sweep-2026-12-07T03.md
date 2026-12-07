# Unblock sweep — 2026-12-07 (attempts 1–3)

**Attempt 3:** All 14 fleet repos (Orchestrator excluded) were already in `CHECKPOINT.md`; run-budget skip — **0 repos newly processed**, live GitHub re-read to refresh branch state and stalled items.

**Fleet status (2026-12-07T03:47Z):** No system failures; workflow startup failures recovered. Prior sweep note about Workflows-Integration-Tests Agents Guard is no longer in SYSTEM FAILURES.

**Covered across attempts 1–3:** Workflows, Travel-Plan-Permission, Trend_Model_Project, Portable-Alpha-Extension-Model, Counter_Risk, Manager-Database, Inv-Man-Intake, Pension-Data, Ready, trip-planner, learning-management-system, Fine-Art-Archive, Doc-Lineage, Deliverable-Render, Manager-Mosaic. **Deferred:** none.

| Repository | Frozen found / repaired | Owner decisions | Stalled PRs rerouted | Latest main Gate or CI | Agent-ready supply |
|---|---:|---:|---:|---|---:|
| Workflows | 0 / 0 | 0 | 0; [#5606](https://github.com/stranske/Workflows/pull/5606) needs `agent:auto` (see below) | Gate **failed** 2026-10-16 (no newer Gate on `main`) | 4 |
| Travel-Plan-Permission | 0 / 0 | 0 | 0 | CI success | 0 |
| Trend_Model_Project | 0 / 0 | 0 | 0 | CI success | 0 |
| Portable-Alpha-Extension-Model | 0 / 0 | 0 | 0 | CI **failed** 2026-12-05 (Black); keepalives green | 0 |
| Counter_Risk | 0 / 0 | 0 | 0 | CI success | 0 |
| Manager-Database | 0 / 0 | 0 | 0 | CI success; **Nightly Regression failed** 2026-12-07 (API container exit 1) | 0 |
| Inv-Man-Intake | 0 / 0 | 0 | 0 | CI success | 0 |
| Pension-Data | 0 / 0 | 0 | 0 | CI success | 0 |
| Ready | 0 / 0 | 0 | 0 | CI success (recent jobs skipped) | 0 |
| trip-planner | 0 / 0 | 0 | 0 | CI / health success | 1 |
| learning-management-system | 0 / 0 | 0 | 0 | CI **failed** on current `main` `41b45e4` (Black) | 0 |
| Fine-Art-Archive | 0 / 0 | 0 | 0 | CI success | 0 |
| Doc-Lineage | 1 / 0 | 0 | 0 | CI success | 1 |
| Deliverable-Render | 1 / 0 | 0 | 0 | CI success | 1 |
| Manager-Mosaic | 0 / 0 | 1 | 0 | CI success | 1 |

**Silent claims (1b):** None actionable. [#3123](https://github.com/stranske/Workflows/issues/3123) is stale >12h with `agent:needs-attention` but is `tracker:durable` LangSmith monitoring — not an implementation claim.

## Genuinely needs the owner

- [Manager-Mosaic #223](https://github.com/stranske/Manager-Mosaic/issues/223): requires a one-off `mosaic-run --scan` on the Windows work computer after #222 smoke; labelled `agents:paused` and `priority:high` — ask owner to run scan or waive the criterion.

**Dependency dashboards (frozen, left alone):** [Doc-Lineage #1](https://github.com/stranske/Doc-Lineage/issues/1), [Deliverable-Render #1](https://github.com/stranske/Deliverable-Render/issues/1) — `agents:auto-pilot-pause`; Renovate/sync bot trackers.

## Actionable observations (offload: no GitHub writes)

- **Stalled agent PR:** [#5606](https://github.com/stranske/Workflows/pull/5606) — `agent:cursor`, last update 2026-12-01, >4h stale, no `agent:auto`; also `agents:local-loop` — reconcile local-loop ownership before adding `agent:auto`.
- **Red default branch (mechanical):** [LMS CI](https://github.com/stranske/learning-management-system/actions/runs/47673220842) — Black on `src/lms/__main__.py`, `src/lms/importers/csv_graph.py`. [Portable-Alpha CI](https://github.com/stranske/Portable-Alpha-Extension-Model/actions/runs/47460190500) — Black on `tests/test_tracing.py`.
- **Red default branch (not mechanical):** [Manager-Database Nightly Regression](https://github.com/stranske/Manager-Database/actions/runs/47746290239) — `manager-database-api-1` exited (1) during compose up; file/fix as product defect, not formatting.
- **Workflows Gate on `main`:** last [Gate run](https://github.com/stranske/Workflows/actions/runs/38938420079) failed 2026-10-16; no succeeding Gate observed on current `main` — investigate separately from keepalive-only greens.
- **Opener priority gap:** [trip-planner #2108](https://github.com/stranske/trip-planner/issues/2108) is agent-ready but has no `priority:*` ([Workflows #3423](https://github.com/stranske/Workflows/issues/3423)).

**Priority labels (`priority:*` / open issues):** Workflows 0/13; Travel-Plan-Permission 0/4; Trend_Model_Project 0/2; Portable-Alpha 0/2; Counter_Risk 0/2; Manager-Database 0/2; Inv-Man-Intake 0/2; Pension-Data 0/2; Ready 0/2; trip-planner 0/3; learning-management-system 0/3; Fine-Art-Archive 0/4; Doc-Lineage 0/2; Deliverable-Render 0/2; Manager-Mosaic 1/3.

Counts: up to 100 open issues per repo; frozen supply uses instructed label exclusions. No refutations, mutations, or commits this invocation.