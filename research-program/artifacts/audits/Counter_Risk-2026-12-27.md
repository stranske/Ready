Scorecard: 6 work / 1 partial / 0 broken / 0 fabricated / 1 not exercised of 8; journey: passes; surfaces unscored 0; closed-still-broken 0.
Forward half: separate review, see forward-status

**Issues filed:** 1 — [#1375](https://github.com/stranske/Counter_Risk/issues/1375) (P2 stale `docs/audit/20-functionality-wiring.md` body claims superseded limit BLOCKER and removed `enable_llm_logging` field).

**Phase 3 candidates:** 8

## Run summary

| Item | Value |
|------|--------|
| Unit | `D-audit-Counter_Risk--2026-12-27T14-14-24Z` (attempt 1) |
| Tip audited | `main` @ `90eb13bd9aa466684fa2194131498b9b5fbf58f7` |
| Trigger | audit-refill: scorecard 2026-11-26 >30d old; open agent-ready count 0 |
| Prior scorecard | 2026-11-26 @ `83a89871776c5fa7ea4977f87f338445b3331a3d` |

## Phase 0 — scope

- **In scope:** `src/counter_risk/`, `config/`, `tests/`, operator docs; dimensions 1–3 + mandatory scorecard.
- **Out of scope:** `.github/` (Workflows sync), `design-system/`, `node_modules/`, dimensions 4–8 (forward unit `D5-forward-Counter_Risk`, graded 2026-12-24).
- **Verification:** live CLI/pytest on macOS; CF7 Windows bundle not exercised.

## Phase 1 — orient

- 3506 tests collected; 3388 passed on `-m "not slow and not release"` (7 local env failures: `tests/test_sitecustomize.py` xdist shim x3, `tests/test_validate_release_bundle.py` missing `gh` x4).
- Tip commit: *Prevent historical workbooks from overwriting another variant’s run artifact* (#1347).

## Phase 1.5 — scorecard

Canonical mirror: `artifacts/audits/Counter_Risk-2026-12-27-SCORECARD.md`.

- Primary journey: fixture-replay run → full package + `manifest.json` (unitdir `run-out/`).
- Varying-input: HHI 1.0 vs 0.25 on concentrated/even synthetic portfolios via `compute_concentration_metrics`.
- Closed core-function re-runs: #1370 change_attribution suite green (116 tests); #1353 euro-format class covered by passing parser tests.

## Dimensions 1–3

| Dim | Result |
|-----|--------|
| D1 | No new correctness defect verified; mixed-sign HHI uses magnitude (`tests/compute/test_concentration_metrics.py::test_concentration_metrics_use_absolute_magnitude_for_mixed_sign_notionals` passes). |
| D2 | Parser/coercer consolidation debt documented in-repo; no new isolated duplication defect this round. |
| D3 | Limit `percent_of_total` scoped per `entity_type` on tip (`src/counter_risk/compute/limits.py:294-305`). **Docs defect:** `docs/audit/20-functionality-wiring.md` summary and §mis-wired still describe the pre-fix BLOCKER and cite removed `WorkflowConfig.enable_llm_logging` at `config.py:118` → filed #1375. `run.json` still absent by documented contract only (`docs/contracts/run-contract-v1.md:16-17`). |

## Phase 3 — adversarial disposal

| key | disposition |
|-----|-------------|
| C1 run.json | Drop — documented no emitter; gate skips by design. |
| C2 OutputContext.warnings | Drop — interior; warnings flow via shared list to manifest. |
| C3 percent denominator | Drop — fixed on tip; tests green. |
| C4 #1370 | Drop — 116 change_attribution tests pass. |
| C5 #1353 euro | Drop — fixed; targeted tests pass. |
| C6 20-functionality-wiring body | **Keep → #1375** |
| C7 frozen path | Drop — NOT EXERCISED (CF7). |
| C8 PRODUCT_CONTRACT status column | Drop — stale date only; not a product defect. |

## Filing

- [#1375](https://github.com/stranske/Counter_Risk/issues/1375) — `priority:normal` applied at create; **`agents:formatted` not yet on issue** ~2m after create (no new Issues-triggered format-guard run in `gh run list`; re-check run for issue-open event).

## Continuity

- Intake log: appended `stranske/Counter_Risk|…/issue-body-20fw.md|https://github.com/stranske/Counter_Risk/issues/1375` to `~/.codex/orchestrator/measurement/intake-2026-09-04.log`.
- Phase 3 artifact: `artifacts/audits/Counter_Risk-2026-12-27-phase3.json`.
- Checkpoint: `artifacts/audits/D-audit-Counter_Risk--2026-12-27T14-14-24Z.CHECKPOINT.md`.

## Not performed: outside this offload's permissions

- None.