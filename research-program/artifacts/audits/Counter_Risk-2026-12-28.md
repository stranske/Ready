Scorecard: 6 work / 1 partial / 0 broken / 0 fabricated / 1 not exercised of 8; journey: passes; surfaces unscored 0; closed-still-broken 0.
Forward half: separate review, see forward-status

**Issues filed:** 2 — [#1386](https://github.com/stranske/Counter_Risk/issues/1386) (P2 stale `AUDIT_REPORT.md` executive summary), [#1387](https://github.com/stranske/Counter_Risk/issues/1387) (P2 stale `23-windows-readiness.md` frozen crash/skip narrative).

**Phase 3 candidates:** 8

## Run summary

| Item | Value |
|------|--------|
| Unit | `D-audit-Counter_Risk--2026-12-28T14-33-32Z` (attempt 2) |
| Tip audited | `main` @ `c8142e88f3d39eed7d3a41f62d221409922746cf` |
| Trigger | audit-refill: coverage debt 1 (`not exercised` CF7) unchanged since 2026-12-27 |
| Prior scorecard | 2026-12-27 @ `90eb13bd9aa466684fa2194131498b9b5fbf58f7` |

## Phase 0 — scope

- **In scope:** `src/counter_risk/`, `config/`, `tests/`, operator docs; dimensions 1–3 + mandatory scorecard.
- **Out of scope:** `.github/` (Workflows sync), `design-system/`, `node_modules/`, dimensions 4–8 (forward unit graded 2026-12-24).
- **Verification:** live CLI/pytest on macOS; CF7 Windows bundle not exercised.

## Phase 1 — orient

- 3513 tests collected; 3416 match `not slow and not release`.
- Tip commit: workflow template sync (#1374); no application-code delta since prior audit.

## Phase 1.5 — scorecard

Canonical mirror: `artifacts/audits/Counter_Risk-2026-12-28-SCORECARD.md`.

- Primary journey: fixture-replay → full package + `manifest.json` (`run-out/`).
- Varying-input: mixed-sign concentration regression; limit percent denominator tests; report-date suite.
- **Coverage debt:** CF7 remains `NOT EXERCISED` (unchanged; cannot drain off macOS).

## Dimensions 1–3

| Dim | Result |
|-----|--------|
| D1 | No new runtime defect verified; concentration/limit regressions green on targeted pytest. |
| D2 | No new consolidation defect filed (dead `pipeline.py` module already absent). |
| D3 | Two **documentation** defects filed where dimension audit bodies contradict frozen-path and limit-escalation fixes on tip (#1386, #1387). Open code defect [#1382](https://github.com/stranske/Counter_Risk/issues/1382) (float band at 90%) already tracked. |

## Phase 3 — adversarial verification (disposition)

| key | claim | disposition |
|-----|-------|-------------|
| C1 | `AUDIT_REPORT.md` executive summary lists fixed BLOCKERs as current | **Filed #1386** |
| C2 | `23-windows-readiness.md` claims frozen reconciliation crash / skipped limits | **Filed #1387** |
| C3 | `10-pipeline.md` body still claims fail-breach never RED | Drop: same fixes cited in #1386 scope; defer separate doc issue |
| C4 | `22-design-ux.md` body XLSM/GUI BLOCKER narrative | Drop: open [#1385](https://github.com/stranske/Counter_Risk/issues/1385) |
| C5 | Utilization band wrong at exactly 90% for some limits | Drop: open [#1382](https://github.com/stranske/Counter_Risk/issues/1382) |
| C6 | NaN WAL via `exposure_maturity_schedule` | INSUFFICIENT_EVIDENCE: coercer path refactored; no `_coerce_float` on tip |
| C7 | Shadow `pipeline.py` duplicate module | INSUFFICIENT_EVIDENCE: module absent |
| C8 | CF7 frozen bundle path | NOT EXERCISED: platform boundary |

## Dedup / closed-issue checks

- #1375 (wiring doc): **CLOSED** on tip; body matches current code.
- #1380 (change attribution): `tests/test_change_attribution_report.py` 120 passed — not closed-still-broken.

## Issue filing

| Issue | Title |
|-------|--------|
| [#1386](https://github.com/stranske/Counter_Risk/issues/1386) | AUDIT_REPORT executive summary stale BLOCKERs |
| [#1387](https://github.com/stranske/Counter_Risk/issues/1387) | 23-windows-readiness frozen crash narrative stale |

Format guard: no new workflow run yet for #1386/#1387 (issue open ~1 min); recheck `gh run list -R stranske/Counter_Risk` on accept.

## Storage

- Scorecard: `Code/Audits/Counter_Risk/2026-12-28-SCORECARD.md` (mirror under `artifacts/audits/`).
- Ledger: appended `AUDIT_LEDGER.md` entry 2026-12-28.
- Intake log: `intake-2026-09-04.log` lines for #1386–#1387.

## Verdict

Product core path **works** on macOS maintainer CLI; **coverage debt unchanged** at 1 (`CF7` Windows verification). Refill restored agent-ready backlog with two verified doc defects; no new runtime BLOCKER found on tip.