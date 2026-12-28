Scorecard: 6 work / 1 partial / 0 broken / 0 fabricated / 1 not exercised of 8; journey: passes; surfaces unscored 0; closed-still-broken 0
Forward half: separate review, see forward-status

**Issues filed:** 1 — [#1385](https://github.com/stranske/Counter_Risk/issues/1385) (P2 stale `docs/audit/22-design-ux.md` body claims superseded XLSM/GUI BLOCKERs).

**Phase 3 candidates:** 9

## Run summary

| Item | Value |
|------|--------|
| Unit | `D-audit-Counter_Risk--2026-12-28T02-23-16Z` (attempt 1) |
| Tip audited | `main` @ `cd11439236164c7cfeff71211a005bea45c74d7a` |
| Trigger | audit-refill: open agent-ready ≤25% of last set; coverage debt 1 unchanged since 2026-11-26 |
| Prior scorecard | 2026-12-27 @ `90eb13bd9aa466684fa2194131498b9b5fbf58f7` |

## Phase 0 — scope

- **In scope:** `src/counter_risk/`, `config/`, `tests/`, operator docs; dimensions 1–3 + mandatory scorecard.
- **Out of scope:** `.github/` (Workflows sync), `design-system/`, `node_modules/`, dimensions 4–8 (forward unit `D5-forward-Counter_Risk`, graded 2026-12-24).
- **Verification:** live CLI/pytest on macOS; CF7 Windows bundle not exercised.

## Phase 1 — orient

- 3509 tests collected (`pytest --collect-only`).
- Tip commit: explicit CAD/CHF/AUD/CNY currency format reporting (#1384).
- CI: recent `Gate` workflow runs on side branches queued 25–50h; no fresh main Gate conclusion in the last five runs list entries.

## Phase 1.5 — scorecard

Canonical mirror: `artifacts/audits/Counter_Risk-2026-12-28-SCORECARD.md`.

- Primary journey: fixture-replay run → full package + `manifest.json` (unitdir `run-out/`).
- Varying-input: concentration mixed-sign/HHI tests; limit `percent_of_total` scoping tests.
- [#1380](https://github.com/stranske/Counter_Risk/issues/1380) reproduction block re-run on tip (prior-month row selection still wrong; issue remains open).

## Dimensions 1–3

| Dim | Result |
|-----|--------|
| D1 | No new correctness defect verified on tip beyond already-open [#1380](https://github.com/stranske/Counter_Risk/issues/1380) (P1 change_attribution prior-month) and [#1382](https://github.com/stranske/Counter_Risk/issues/1382) (P3 utilization band float edge). Currency format expansion (#1384) covered by `tests/parsers/test_numeric.py`. |
| D2 | Parser/coercer consolidation debt documented in-repo; no new isolated duplication defect this round. |
| D3 | **Docs defect:** `docs/audit/22-design-ux.md` summary and body still describe inert XLSM labels, missing Ask-about, and main-thread GUI freeze despite fixes → filed [#1385](https://github.com/stranske/Counter_Risk/issues/1385). `docs/audit/23-windows-readiness.md` still cites pre-`resolve_runtime_path` frozen-path BLOCKERs at stale line refs — deduped (no second filing; same historical-snapshot class as [#1375](https://github.com/stranske/Counter_Risk/issues/1375)/#1385). `run.json` still absent by documented contract only (`docs/contracts/run-contract-v1.md:16-17`). |

## Phase 3 — adversarial disposal

| key | disposition |
|-----|-------------|
| C1 22-design-ux stale body | **Keep → #1385** |
| C2 #1380 change_attribution | Drop — already open; reproduction confirmed on tip |
| C3 #1382 utilization 90% band | Drop — already open |
| C4 run.json emitter | Drop — documented no emitter; gate skips by design |
| C5 percent denominator | Drop — fixed on tip; tests green |
| C6 frozen path reconciliation | Drop — code uses `_name_registry_path` / `_resolve_limits_config_path` with `resolve_runtime_path` when frozen; doc stale only |
| C7 CF7 frozen bundle | Drop — NOT EXERCISED (CF7) |
| C8 #1375 wiring doc | Drop — closed; `20-functionality-wiring.md` body now matches tip |
| C9 GUI headless operator errors | Drop — [#1272](https://github.com/stranske/Counter_Risk/issues/1272) closed; headless tests pass |

## Filing

- [#1385](https://github.com/stranske/Counter_Risk/issues/1385) — `priority:normal` + `bug` at create; format guard verdict not yet visible in `gh run list` (~minutes after create).

## Continuity

- Intake log: appended `stranske/Counter_Risk|…/issue-body-22-design-ux.md|https://github.com/stranske/Counter_Risk/issues/1385` to `~/.codex/orchestrator/measurement/intake-2026-09-04.log`.
- Checkpoint: `artifacts/audits/D-audit-Counter_Risk--2026-12-28T02-23-16Z.CHECKPOINT.md`.

## Not performed: outside this offload's permissions

- None.

## Coverage debt note

`N not exercised` remains **1** (`CF7` Windows frozen bundle), unchanged since 2026-11-26 per refill trigger. Reducing it requires a Windows host running `docs/RELEASE_CHECKLIST.md`, not macOS audit capacity.