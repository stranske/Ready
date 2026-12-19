# Unblock sweep — 2026-12-19 UTC

**Runs:** attempt 1 + attempt 2 · **fleet:** 14 repos from `SUPPORTED_REPOS` (`stranske/Orchestrator` skipped per brief).

**Covered:** Workflows, Travel-Plan-Permission, Trend_Model_Project, Portable-Alpha-Extension-Model, Counter_Risk, Manager-Database, Inv-Man-Intake, Pension-Data, Ready, trip-planner, learning-management-system, Fine-Art-Archive, Doc-Lineage, Deliverable-Render, Manager-Mosaic.

**Deferred:** none (eight-repo budget consumed across two runs; only Orchestrator excluded).

| Repository | Frozen found / repaired | Owner needed | Stalled PRs rerouted | Main branch (Gate/CI) | Agent-ready | Priority / open |
|---|---:|---:|---:|---|---:|---:|
| Workflows | 0 / 0 | 0 | 0 | Amber — no Gate in last 5 `main` runs; Health 45 failed 2026-12-18 | 2 | 1 / 12 |
| Travel-Plan-Permission | 0 / 0 | 0 | 0 | [CI success](https://github.com/stranske/Travel-Plan-Permission/actions/runs/50281391013) | 0 | 0 / 4 |
| Trend_Model_Project | 0 / 0 | 0 | 0 | [CI success](https://github.com/stranske/Trend_Model_Project/actions/runs/50251026938) | 0 | 0 / 2 |
| Portable-Alpha-Extension-Model | 0 / 0 | 0 | 0 | [CI success](https://github.com/stranske/Portable-Alpha-Extension-Model/actions/runs/50245423362) | 0 | 0 / 2 |
| Counter_Risk | 0 / 0 | 0 | 0 | [CI success](https://github.com/stranske/Counter_Risk/actions/runs/50245264120) | 0 | 0 / 2 |
| Manager-Database | 0 / 0 | 0 | 0 | [CI success](https://github.com/stranske/Manager-Database/actions/runs/50245391656) | 0 | 0 / 2 |
| Inv-Man-Intake | 0 / 0 | 0 | 0 | [CI success](https://github.com/stranske/Inv-Man-Intake/actions/runs/50245312444) | 0 | 0 / 2 |
| Pension-Data | 0 / 0 | 0 | 0 | [CI success](https://github.com/stranske/Pension-Data/actions/runs/50253555713) | 0 | 0 / 2 |
| Ready | 0 / 0 | 0 | 0 | [CI success](https://github.com/stranske/Ready/actions/runs/50245340219); no Gate run on recent `main` | 1 | 1 / 3 |
| trip-planner | 0 / 0 | 0 | 0 | [CI success](https://github.com/stranske/trip-planner/actions/runs/50245367840) | 0 | 0 / 2 |
| learning-management-system | 0 / 0 | 0 | 0 | [CI failure](https://github.com/stranske/learning-management-system/actions/runs/50245481267) — `lint-format` / Black on `src/lms/importers/csv_graph.py` | 0 | 0 / 4 |
| Fine-Art-Archive | 0 / 0 | 1 | 0 | [CI success](https://github.com/stranske/Fine-Art-Archive/actions/runs/50245508306) | 0 | 0 / 4 |
| Doc-Lineage | 2 / 0 | 0 | 0 | [CI success](https://github.com/stranske/Doc-Lineage/actions/runs/50245559136) | 1 | 0 / 2 |
| Deliverable-Render | 2 / 0 | 0 | 0 | [CI success](https://github.com/stranske/Deliverable-Render/actions/runs/50245582660) | 2 | 0 / 3 |
| Manager-Mosaic | 0 / 0 | 1 | 0 | [CI success](https://github.com/stranske/Manager-Mosaic/actions/runs/50245610470) | 1 | 1 / 3 |

Frozen **found** in Doc-Lineage and Deliverable-Render are Renovate **Dependency Dashboard** issues (`agents:auto-pilot-pause`); left unchanged per brief (bot trackers, not agent work). No `needs-human` issues in this fleet pass.

## Genuinely needs the owner

- [Manager-Mosaic#223](https://github.com/stranske/Manager-Mosaic/issues/223) — one-off real-corpus `mosaic-run --scan` on the owner Windows machine after `#222` smoke; explicitly parked with `agents:paused`.
- [Fine-Art-Archive#469](https://github.com/stranske/Fine-Art-Archive/issues/469) — physical e-ink hardware not purchased; palette measurement blocked on device.

## Silent claims (1b)

No open issues with `status:in-progress` or `agent:*` stale >12h without an open referencing PR in the fourteen repos checked.

**Priority vs open (implementation-shaped):** Workflows — 3 non-tracker issues, 1 with `priority:*` (`#5952`, `#5828` unlabelled). Deliverable-Render — `#217` has no `priority:*` (opener cannot select). Other repos: only durable/sync trackers or already labelled (`Ready#752`, `Manager-Mosaic#223`). Dashboard rows in the main table use full open-issue counts.

## Stalled agent PRs (>4h, `agent:*` present, no `agent:auto`)

| Repo | PR | Action if permitted |
|---|---|---|
| Workflows | [#5878](https://github.com/stranske/Workflows/pull/5878) (`agent:codex`, updated 2026-12-10) | Add `agent:auto` |
| Workflows | [#5606](https://github.com/stranske/Workflows/pull/5606) (`agent:cursor`, updated 2026-12-01) | Add `agent:auto` |
| Deliverable-Render | [#218](https://github.com/stranske/Deliverable-Render/pull/218) (`agent:cursor`, updated 2026-12-18T07:28Z) | Add `agent:auto` |

## Red default branch — lane follow-up

- **learning-management-system:** mechanical — run Black on `src/lms/importers/csv_graph.py` on `main` (see [run 50245481267](https://github.com/stranske/learning-management-system/actions/runs/50245481267)). Not a product-defect guess; opener/closer PR, not filed as a new issue here.
- **Workflows:** see attempt-1 note — Health 45 Agents Guard failure on `main` ([50231314643](https://github.com/stranske/Workflows/actions/runs/50231314643)); routing/wakeup logic, not a one-line pin fix.

## Not performed: outside this offload's permissions

- `gh pr edit 5878 -R stranske/Workflows --add-label agent:auto` — label edits forbidden on offload.
- `gh pr edit 5606 -R stranske/Workflows --add-label agent:auto` — same.
- `gh pr edit 218 -R stranske/Deliverable-Render --add-label agent:auto` — stalled >4h; label edits forbidden on offload.
- `gh issue edit 217 -R stranske/Deliverable-Render --add-label priority:normal` — opener ordering; label edits forbidden.
- `gh issue edit 5952,5828 -R stranske/Workflows --add-label priority:*` — same.
- PR on **learning-management-system** reformatting `csv_graph.py` — no `git push` / PR create from offload.
- Frozen-issue body edits / label removal on dashboards — trackers intentionally untouched.

Point-in-time `gh` read at sweep time; no GitHub writes were made.