# Unblock sweep — 2026-12-07 (attempts 1–2 complete)

**System failure:** Fleet status reports [Agents Guard has no successful run in Workflows-Integration-Tests in 24 hours](https://github.com/stranske/Workflows-Integration-Tests/actions/runs/47723051047). That repo is not in `SUPPORTED_REPOS`.

**Covered (15 fleet repos, Orchestrator excluded):** Workflows, Travel-Plan-Permission, Trend_Model_Project, Portable-Alpha-Extension-Model, Counter_Risk, Manager-Database, Inv-Man-Intake, Pension-Data, Ready, trip-planner, learning-management-system, Fine-Art-Archive, Doc-Lineage, Deliverable-Render, Manager-Mosaic. **Deferred:** none (this unit’s run budget satisfied across two attempts).

| Repository | Frozen found / repaired | Owner decisions | Stalled PRs rerouted | Latest main Gate or CI | Agent-ready supply |
|---|---:|---:|---:|---|---:|
| Workflows | 0 / 0 | 0 | 0; [#5606](https://github.com/stranske/Workflows/pull/5606) proposed below | Gate failed Oct 16 on old SHA; current main Gate not observed this run | 4 |
| Travel-Plan-Permission | 0 / 0 | 0 | 0 | CI success | 0 |
| Trend_Model_Project | 0 / 0 | 0 | 0 | CI success | 0 |
| Portable-Alpha-Extension-Model | 0 / 0 | 0 | 0 | CI **failed on current main** (Black) | 0 |
| Counter_Risk | 0 / 0 | 0 | 0 | CI success | 0 |
| Manager-Database | 0 / 0 | 0 | 0 | CI success | 0 |
| Inv-Man-Intake | 0 / 0 | 0 | 0 | CI success | 0 |
| Pension-Data | 0 / 0 | 0 | 0 | CI success | 0 |
| Ready | 0 / 0 | 0 | 0 | CI success | 0 |
| trip-planner | 0 / 0 | 0 | 0 | CI success | 1 |
| learning-management-system | 0 / 0 | 0 | 0 | CI **failed on current main** (Black) | 0 |
| Fine-Art-Archive | 0 / 0 | 0 | 0 | CI success | 0 |
| Doc-Lineage | 1 / 0 | 0 | 0 | CI success | 1 |
| Deliverable-Render | 1 / 0 | 0 | 0 | CI success | 1 |
| Manager-Mosaic | 0 / 0 | 1 | 0 | CI success | 1 |

No qualifying silent claims (`status:in-progress` or `agent:*` on issues, no open PR, stale >12h) in the seven repos finished on attempt 2; attempt 1 found none in the first eight. Workflows [#3123](https://github.com/stranske/Workflows/issues/3123) carries `agent:needs-attention` but is a durable monitoring tracker and was left alone.

## Genuinely needs the owner

- [Manager-Mosaic #223](https://github.com/stranske/Manager-Mosaic/issues/223): body requires a one-off `mosaic-run --scan` on the Windows work computer against the real corpus after #222 smoke passes; explicitly not agent-assignable.

Frozen **Dependency Dashboard** issues with `agents:auto-pilot-pause` ([Doc-Lineage #1](https://github.com/stranske/Doc-Lineage/issues/1), [Deliverable-Render #1](https://github.com/stranske/Deliverable-Render/issues/1)) were not repaired here: bot-maintained Renovate/sync trackers; format-guard comments state opener-core will rewrite automatically and no human action is required.

## Actionable observations (not performed — offload prohibits GitHub writes)

- [Portable-Alpha CI](https://github.com/stranske/Portable-Alpha-Extension-Model/actions/runs/47460190500): Black on `tests/test_tracing.py` at current main — mechanical formatting PR.
- [learning-management-system CI](https://github.com/stranske/learning-management-system/actions/runs/47673220842): Black would reformat `src/lms/__main__.py` and `src/lms/importers/csv_graph.py` at head `41b45e4a4315e31d193037524101af0fdf110901` — mechanical formatting PR.
- [Workflows PR #5606](https://github.com/stranske/Workflows/pull/5606): `agent:cursor`, stale >4h, no `agent:auto`; also `agents:local-loop` — reconcile local ownership before reroute.
- [trip-planner #2108](https://github.com/stranske/trip-planner/issues/2108): agent-ready follow-up (closer returned to opener after stalled #2109) but has no `priority:*` label; opener cannot select it ([Workflows #3423](https://github.com/stranske/Workflows/issues/3423)).
- Open sync PR [#2098](https://github.com/stranske/trip-planner/pull/2098) is sealed delivery, not an `agent:*` stall case.

**Priority labels (priority:\* / open issues):** Workflows 0/13; Travel-Plan-Permission 0/4; Trend_Model_Project 0/2; Portable-Alpha-Extension-Model 0/2; Counter_Risk 0/2; Manager-Database 0/2; Inv-Man-Intake 0/2; Pension-Data 0/2; Ready 0/2; trip-planner 0/3; learning-management-system 0/3; Fine-Art-Archive 0/4; Doc-Lineage 0/2; Deliverable-Render 0/2; Manager-Mosaic 1/3. Denominators include durable/automated trackers. Implementation-shaped gaps: Workflows [#5356](https://github.com/stranske/Workflows/issues/5356); trip-planner #2108.

Supply counts use the instructed literal label exclusions; dependency-dashboard bodies without `tracker:durable` still count if they lack an exclusion label. GitHub reads used up to 300 open issues and 200 open PRs per repo; lists did not hit limits. No GitHub mutations, refutation comments, or commits in this invocation.