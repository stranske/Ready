# D3 unblock sweep — 2026-12-14T14

Read-only offload, checked 14:47 UTC. Eight repositories covered in configured order; deferred: Ready, trip-planner, learning-management-system, Fine-Art-Archive, Doc-Lineage, Deliverable-Render, Manager-Mosaic. Orchestrator is outside the permitted scope. Fleet status at 14:17 UTC reported no system failures.

| Repository | Frozen found / repaired | Owner-blocked frozen | Stalled PRs rerouted | Default-branch Gate/CI | Agent-ready supply |
|---|---:|---|---|---|---:|
| Workflows | 0 / 0 | — | 0; 2 recommended below | Latest Gate failed Oct 16; present main state unknown | 2 |
| Travel-Plan-Permission | 0 / 0 | — | 0 | CI success Dec 14 | 0 |
| Trend_Model_Project | 0 / 0 | — | 0 | CI success Dec 14 | 0 |
| Portable-Alpha-Extension-Model | 0 / 0 | — | 0 | CI success Dec 14 | 0 |
| Counter_Risk | 0 / 0 | — | 0 | CI success Dec 14 | 0 |
| Manager-Database | 0 / 0 | — | 0 | CI success Dec 14 | 0 |
| Inv-Man-Intake | 0 / 0 | — | 0 | CI success Dec 14 | 0 |
| Pension-Data | 0 / 0 | — | 0 | CI success Dec 14 | 0 |

No stale claimed issues were found in the eight repositories. No frozen issue requires owner action. Counts use up to 500 open issues and PRs per repository; supply uses the requested exclusion labels.

**Unapplied actions:** Add `agent:auto`, retaining existing agent labels, to [Workflows #5878](https://github.com/stranske/Workflows/pull/5878) and [#5606](https://github.com/stranske/Workflows/pull/5606). Both exceed four hours without an update. This offload prohibits GitHub mutations.

**Priority:** Workflows has 2 of 3 open implementation issues priority-labelled; [#5945](https://github.com/stranske/Workflows/issues/5945) lacks one. It has 12 open issues in total. The other seven each have 0 of 0 implementation issues labelled; their total open issue counts are respectively 4, 2, 2, 2, 2, 2 and 2. Implementation counts exclude durable trackers, dependencies and epics; total-open counts include them.

**Workflows Gate:** [The most recent main Gate run](https://github.com/stranske/Workflows/actions/runs/38938420079) failed on 2026-10-16. Its failed logs identify `tests/workflows/test_agents_guard_registry_enabled.py::test_shipped_registry_preserves_existing_enabled_routes`, with an expected enabled-route list mismatch on Python 3.12 and 3.13. This historical failure does not establish that current main is red or that the old mismatch remains. No Gate/CI run appeared among its latest 100 main runs. Current reproduction and a fresh-tip assessment are needed before proposing a fix. Separately, #5945 tracks a recent PR-level Gate failure, not proof of a main failure. No PR or issue was created because this offload forbids those actions.

No refutations established. Confidence is high for observed labels, runs and counts; current Workflows main test health is unknown without a current run.

**Attempt 2, 15:05 UTC:** Resumed from the unit checkpoint; its eight-repository budget was already exhausted, so no additional repositories were processed. The requested `briefs/CHECKPOINT.md` does not exist; the unit checkpoint and shared sweeps checkpoint were read. Fleet status at 14:49 UTC reported no system failures. Findings above remain the 14:47 UTC snapshot, not a fresh GitHub read.
