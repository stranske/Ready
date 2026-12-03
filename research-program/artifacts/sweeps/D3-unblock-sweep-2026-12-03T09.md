# D3 unblock sweep — 2026-12-03

Read-only snapshot around 09:48 UTC. Eight repositories covered, in fleet order; seven deferred: Ready, trip-planner, learning-management-system, Fine-Art-Archive, Doc-Lineage, Deliverable-Render, Manager-Mosaic. GitHub mutations and PR creation are prohibited in this offload, so no labels, bodies, issues or PRs were changed. No frozen issues or stale issue claims were found in the covered repositories.

| Repository | Frozen found / repaired; owner holds | Stalled agent PRs rerouted | Latest identifiable main Gate/CI | Agent-ready supply |
|---|---|---|---|---:|
| Workflows | 0 / 0; none | 0; #5651 and #5606 require disposition | Historical Gate failed Oct 16; current state unknown | 4 |
| Travel-Plan-Permission | 0 / 0; none | 0 | CI success Dec 3 | 0 |
| Trend_Model_Project | 0 / 0; none | 0 | CI success Dec 3 | 0 |
| Portable-Alpha-Extension-Model | 0 / 0; none | 0 | CI failed Dec 3 | 0 |
| Counter_Risk | 0 / 0; none | 0 | CI success Dec 2 | 0 |
| Manager-Database | 0 / 0; none | 0 | CI success Dec 2 | 0 |
| Inv-Man-Intake | 0 / 0; none | 0 | CI success Dec 3 | 1 |
| Pension-Data | 0 / 0; none | 0 | CI success Dec 2 | 0 |

- [Portable CI failure](https://github.com/stranske/Portable-Alpha-Extension-Model/actions/runs/47015791487): Black would reformat `tests/test_tracing.py`. A formatting repair and PR remain unperformed; live-tip reproduction was not checked.
- [Workflows #5651](https://github.com/stranske/Workflows/pull/5651) and [#5606](https://github.com/stranske/Workflows/pull/5606) were last updated over four hours ago and have `agent:*` without `agent:auto`. Both also have `agents:local-loop`, indicating an existing local owner; recheck ownership and current policy before changing routing. The historical [Gate failure](https://github.com/stranske/Workflows/actions/runs/38938420079) was a registry test expecting four routes when `muse` was present. It is from October and does not establish the present branch's health.
- Priority-labelled / all open issues: Workflows 0/14; Travel-Plan-Permission 0/4; Trend_Model_Project 0/2; Portable-Alpha-Extension-Model 0/2; Counter_Risk 0/2; Manager-Database 0/2; Inv-Man-Intake 1/3; Pension-Data 0/2. Totals include durable trackers and other non-implementation issues, so the shortfall is not itself proof that those items need priority labels. Workflows #5665 is an unprioritized implementation issue.
- Supply follows the specified label exclusions literally; it can include items with an open PR or other non-work labels. Lists were below the 60-issue and 100-PR limits. No underlying issue claim was investigated sufficiently to justify a REFUTED line.

Per-repository raw snapshots and failed logs are in the unit workspace; the checkpoint records discovery, not completed repairs. Current conditions may have changed after the snapshot.
