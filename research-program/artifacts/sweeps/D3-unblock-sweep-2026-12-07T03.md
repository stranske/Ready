# Unblock sweep — 2026-12-07 03:24–03:26 UTC

**System failure:** Fleet status reports [Agents Guard has no successful run in Workflows-Integration-Tests in 24 hours](https://github.com/stranske/Workflows-Integration-Tests/actions/runs/47723051047). This repository is outside this run's first eight.

**Covered:** Workflows, Travel-Plan-Permission, Trend_Model_Project, Portable-Alpha-Extension-Model, Counter_Risk, Manager-Database, Inv-Man-Intake, Pension-Data. **Deferred:** Ready, trip-planner, learning-management-system, Fine-Art-Archive, Doc-Lineage, Deliverable-Render, Manager-Mosaic. Orchestrator is excluded by instruction.

| Repository | Frozen found / repaired | Owner decisions | Stalled PRs rerouted | Latest main Gate or CI | Agent-ready supply |
|---|---:|---:|---:|---|---:|
| Workflows | 0 / 0 | 0 | 0; #5606 proposed below | Gate failed Oct 16 on an old SHA; current main unknown | 4 |
| Travel-Plan-Permission | 0 / 0 | 0 | 0 | CI success | 0 |
| Trend_Model_Project | 0 / 0 | 0 | 0 | CI success | 0 |
| Portable-Alpha-Extension-Model | 0 / 0 | 0 | 0 | CI **failed on current main** | 0 |
| Counter_Risk | 0 / 0 | 0 | 0 | CI success | 0 |
| Manager-Database | 0 / 0 | 0 | 0 | CI success | 0 |
| Inv-Man-Intake | 0 / 0 | 0 | 0 | CI success | 0 |
| Pension-Data | 0 / 0 | 0 | 0 | CI success | 0 |

No qualifying stale implementation claims were found. Workflows [#3123](https://github.com/stranske/Workflows/issues/3123) has an `agent:*` label but is a durable monitoring tracker and was left alone. No frozen owner decisions were found in the covered repositories.

**Actionable observations, not performed:**

- [Portable-Alpha CI](https://github.com/stranske/Portable-Alpha-Extension-Model/actions/runs/47460190500) failed Black formatting on `tests/test_tracing.py`; its head `7d22e76e5520466a797b8918f545ecc5104fa67b` matches current main. A narrowly scoped formatting repair is needed. No PR was created: offload instructions prohibit GitHub writes and commits.
- [Workflows PR #5606](https://github.com/stranske/Workflows/pull/5606) has `agent:cursor`, was last updated Dec 1, and lacks `agent:auto`. The sweep rule calls for adding `agent:auto` without removing existing labels. It also has `agents:local-loop`, indicating an existing owner; the owning lane should reconcile that ownership before applying the proposed reroute. No label was changed.
- [Workflows Gate](https://github.com/stranske/Workflows/actions/runs/38938420079) last ran on main Oct 16 and failed a registry-enabled route assertion. Its SHA differs from current main, so it does not establish current failure or justify a mechanical repair; current main Gate health is unknown. Gate is configured for PRs and manual dispatch.

**Priority labels:** Priority-labelled / all open issues: Workflows 0/13; Travel-Plan-Permission 0/4; Trend_Model_Project 0/2; Portable-Alpha-Extension-Model 0/2; Counter_Risk 0/2; Manager-Database 0/2; Inv-Man-Intake 0/2; Pension-Data 0/2. These denominators include automated and durable trackers and do not imply every issue needs a priority. Excluding automated, durable, dependency and epic labels leaves one apparent implementation candidate, [Workflows #5356](https://github.com/stranske/Workflows/issues/5356), without a priority label.

Supply uses the requested literal exclusion labels and is not a guarantee of opener eligibility. GitHub reads used up to 300 open issues and 200 open PRs per repository; no returned list reached its limit. No GitHub writes, issue closures, refutation comments, or code changes were made.
