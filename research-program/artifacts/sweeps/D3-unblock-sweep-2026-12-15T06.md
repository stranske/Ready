# Unblock sweep — 2026-12-15 (attempt 3 complete)

**Fleet (read first):** [SYSTEM FAILURE] learning-management-system — no successful Gate in 24h; latest failures are on renovate PR Gate runs, not a observed `main` push Gate ([run 49457865376](https://github.com/stranske/learning-management-system/actions/runs/49457865376): `test_fastapi_install_stays_on_compose_validated_minor` vs `fastapi>=0.168,<0.169`).

**Offload:** no GitHub edits (labels, issues, PRs, comments). Repairs and `agent:auto` reroutes require a permitted writer.

| Repository | Frozen found / repaired / owner | Stalled agent PRs | Main Gate or CI | Agent-ready |
|---|---|---|---|---:|
| Workflows | 0 / 0 / 0 | [#5878](https://github.com/stranske/Workflows/pull/5878), [#5606](https://github.com/stranske/Workflows/pull/5606): need `agent:auto` (not applied) | Unknown (no Gate/CI in latest main runs) | 2 |
| Travel-Plan-Permission | 0 / 0 / 0 | 0 | Unknown | 0 |
| Trend_Model_Project | 0 / 0 / 0 | 0 | Unknown | 0 |
| Portable-Alpha-Extension-Model | 0 / 0 / 0 | 0 | Unknown | 0 |
| Counter_Risk | 0 / 0 / 0 | 0 | Unknown | 0 |
| Manager-Database | 0 / 0 / 0 | 0 | Unknown | 0 |
| Inv-Man-Intake | 0 / 0 / 0 | 0 | Unknown | 0 |
| Pension-Data | 0 / 0 / 0 | 0 | Unknown | 0 |
| Ready | 0 / 0 / 0 | 0 | Unknown | 1 |
| trip-planner | 0 / 0 / 0 | 0 | [CI success](https://github.com/stranske/trip-planner/actions/runs/49450288361) | 0 |
| learning-management-system | 0 / 0 / 0 | 0 | No Gate/CI on `main` in latest runs; repo Gate failing on renovate PR (see fleet failure) | 0 |
| Fine-Art-Archive | 0 / 0 / 0 | 0 | Unknown | 0 |
| Doc-Lineage | 1 / 0 / 0 | 0 | Unknown | 1 |
| Deliverable-Render | 1 / 0 / 0 | 0 | Unknown | 1 |
| Manager-Mosaic | 0 / 0 / 0 | 0 | Unknown | 1 |

**Frozen (not repaired):** [Doc-Lineage #1](https://github.com/stranske/Doc-Lineage/issues/1) and [Deliverable-Render #1](https://github.com/stranske/Deliverable-Render/issues/1) are Renovate **Dependency Dashboard** trackers with `agents:auto-pilot-pause` after format-guard caps; bot comments state opener-core will rewrite and **no human action** is required. Left unchanged per sweep rule on bot-maintained trackers.

**Silent claims:** none in any repo (no stale `status:in-progress` / `agent:*` without an open PR).

**Stalled agent PRs:** Workflows #5878 (`agent:codex`, `agents:local-loop`) and #5606 (`agent:cursor`, `agents:local-loop`) — unchanged; add `agent:auto` only via permitted writer.

**Priority-labelled / open:** Workflows 2/12; Travel-Plan-Permission 0/4; Trend_Model_Project 0/2; Portable-Alpha-Extension-Model 0/2; Counter_Risk 0/2; Manager-Database 0/2; Inv-Man-Intake 0/2; Pension-Data 0/2; Ready 1/3; trip-planner 0/2; learning-management-system 0/4; Fine-Art-Archive 0/4; Doc-Lineage 0/2; Deliverable-Render 0/2; Manager-Mosaic 1/3. Workflows [#5945](https://github.com/stranske/Workflows/issues/5945) still lacks `priority:*`.

**Genuinely needs the owner:** none among `needs-human` frozen issues. [Manager-Mosaic #223](https://github.com/stranske/Manager-Mosaic/issues/223) (paused backlog) explicitly requires a one-off owner Windows corpus scan after #222 — not labelled frozen.

**Coverage:** all fifteen `SUPPORTED_REPOS` entries processed across attempts 1–3; **Orchestrator excluded**. **Deferred:** none. Raw JSON: `artifacts/sweeps/D3-unblock-sweep-2026-12-15T06.<Repo>.json`.
