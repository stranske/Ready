# Audit — stranske/Workflows — 2026-12-04 — tip fc93068189f97ce4134b08ca5cb0bc74e6fbe4a3

Scorecard: 7 work / 0 partial / 0 broken / 0 fabricated / 0 not exercised of 7; journey: passes; surfaces unscored 0; closed-still-broken 0.

Issues filed: 1 — https://github.com/stranske/Workflows/issues/5722

REFUTED: https://github.com/stranske/Workflows/issues/4411 — `validate_backplane_registry.py` exits 0 with `blocking_count=0`; expired deferrals are stale warnings tracked by #5339, not CI blockers.

## Run report

**Trigger:** Track D refill — prior scorecard 2026-11-03 (>30d); open agent-ready supply low (1 formatted issue).

**Tip delta:** One commit on top of the 2026-11-03 tip (`62672b61` → `fc930681`, sync delivery #5714/#5715 aligning `gate_summary` for consumer Python 3.15 black). Host Gate gained `app_baseline_kit_required` detect output wiring; consumer template gate still omits that output (interior drift until template rollout).

**Phase 1.5 scorecard (C1–C7):**

| id | score | probe |
|---|---|---|
| C1 consumer sync manifest | WORKS | `pytest -k "manifest or sync_manifest" -o asyncio_default_fixture_loop_scope=function` → 506 passed, 2 skipped |
| C2 backplane validator | WORKS | `pytest tests/scripts/test_validate_run_contract.py` → 95 passed; varying invalid fixtures reject in `--self-smoke` |
| C3 capability bundle | WORKS | `node --test capability-bundle-contract.test.js` |
| C4 metrics dashboard | WORKS | `pytest tests/metrics/test_metrics_dashboard.py` → 2 passed (path moved from retired `tests/e2e/`) |
| C5 belt rate-limit proxy | WORKS | `node --test github-rate-limited-wrapper.test.js github-api-with-retry.test.js` |
| C6 sync plan compile | WORKS | `sync_manifest_compiler.py --manifest .github/sync-manifest.yml` → 254 entries; repeat hash stable |
| C7 Gate classifier | WORKS | `node --test detect-changes.test.js`; `pytest tests/workflows/test_gate_summary_action_boundary.py` → 30 passed |

**Primary journey:** Consumer sync compile + manifest tests + Gate classifier tests green without live Maint-68 delivery (same policy as 2026-11-03).

**Dimension highlights (interior):**
- `gate_detect_output_diff.py` runs clean on host vs template but is not invoked in Gate CI (`docs/orchestrator/pr-verification-evidence-plan.md:48`) → filed #5722.
- Backplane registry: six stale warnings; operational tracker #5339 open (not re-filed).
- Open P1 maint: #4387 closed/fixed on tip (Maint 39 no longer dispatches github-models); #5356 remains the only pre-existing `agents:formatted` opener.

**Dedup:** No open issue matched gate_detect CI wiring (#2557 covered CLI tests only). #5339 owns deferral freshness admin work.

**Artifacts:** `Code/Audits/Workflows/2026-12-04-SCORECARD.md`; surface inventory scratch `unitdirs/.../2026-12-04-surface-inventory.txt`.