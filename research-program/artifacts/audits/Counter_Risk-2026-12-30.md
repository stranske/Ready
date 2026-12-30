Scorecard: 6 work / 2 partial / 0 broken / 0 fabricated / 0 not exercised of 8; journey: passes; surfaces unscored 0; closed-still-broken 0.
Forward half: separate review, see forward-status

**Issues filed:** 1 — [#1404](https://github.com/stranske/Counter_Risk/issues/1404) (P3 `docs/langsmith_fleet.md` omits `concentration-metrics` in Records intro).

**Phase 3 candidates:** 6

## Run summary

| Item | Value |
|------|--------|
| Unit | `D-audit-Counter_Risk--2026-12-30T02-53-13Z` (attempt 1) |
| Tip audited | `main` @ `82ea63439b31c7125ba151ef1a3482267629c587` |
| Trigger | audit-refill: coverage debt 1 (`not exercised` CF7) not reduced since 2026-12-27 |
| Prior scorecard | 2026-12-28 @ `c8142e88f3d39eed7d3a41f62d221409922746cf` |

## Phase 0 — scope

- **In scope:** `src/counter_risk/`, `config/`, `tests/`, operator docs; dimensions 1–3 + mandatory scorecard.
- **Out of scope:** `.github/` (Workflows sync), `design-system/`, `node_modules/`, dimensions 4–8 (forward unit graded 2026-12-24).
- **Verification:** live CLI/pytest on macOS; CF7 full Windows `RELEASE_CHECKLIST` not exercised (CF7 scored PARTIAL via frozen-path tests).

## Phase 1 — orient

- ~30k LOC under `src/counter_risk/`; 3423 tests match `not slow and not release` (3520 collected).
- Tip delta since 2026-12-28: `#1401` repo Cash offsetting detection fix plus consolidated doc refresh on main.
- CI: recent `main` gate runs mixed; targeted probes green locally.

## Phase 1.5 — scorecard

Canonical mirror: `artifacts/audits/Counter_Risk-2026-12-30-SCORECARD.md`.

- Primary journey: fixture-replay → full package + `manifest.json` (`unitdirs/.../run-out/`).
- Varying-input: concentration mixed-sign, limit denominator scope, report-date suite (unchanged probes).
- **Coverage debt:** reduced — CF7 re-scored **PARTIAL** after `pytest` frozen/release-bundle probes (26 passed); manual Windows operator checklist still outstanding inside PARTIAL, not `NOT EXERCISED`.

## Dimensions 1–3

| Dim | Result |
|-----|--------|
| D1 | One verified doc defect filed (`langsmith_fleet.md` operation list); parse-stage trace naming (`run.py:605-610` records `data-quality-summary` during parse/reconcile) retained as interior observability quirk already encoded in fleet tests. |
| D2 | No new duplication defect filed (`pipeline.py` shadow module absent; `10-pipeline.md` notes deletion). |
| D3 | `#1401` regression green; doc guards (`tests/docs/test_audit_log_historical.py`) 8/8 passed. `run.json` / `provider:` export remain documented gaps per `PRODUCT_CONTRACT.md`, not new runtime defects on tip. |

## Phase 3 — adversarial verification (disposition)

| key | claim | disposition |
|-----|-------|-------------|
| C1 | `langsmith_fleet.md` Records intro lists four operations but emitter writes five | **Filed #1404** |
| C2 | Parse block mislabels workflow trace stage as `data-quality-summary` (`run.py:605-610`) | Drop: fleet NDJSON contract and tests expect this stage name |
| C3 | `manifest_schema.py:381` JSON Schema `enum` includes Python `None` | Drop: in-house validator handles it; interior hygiene |
| C4 | `run.json` backplane envelope not emitted | Drop: documented intentional gap (`run-contract-v1.md`) |
| C5 | CF7 Windows bundle | **PARTIAL** on tip via frozen-sim tests; full checklist still Windows-only |
| C6 | Stale audit BLOCKER narratives | Drop: `tests/docs/test_audit_log_historical.py` guards tip; issues #1386–#1387 closed with fixes |

## Dedup / closed-issue checks

- No open agent-ready issues at audit start (trackers only). Filed #1404 after keyword dedup.
- #1386 / #1387 / #1382 / #1385: **CLOSED**; doc guard tests and targeted pytest reproduce fixes on tip — not closed-still-broken.

## Issue filing

| Issue | Title |
|-------|--------|
| [#1404](https://github.com/stranske/Counter_Risk/issues/1404) | langsmith_fleet.md Records list omits concentration-metrics operation |

Format guard: `agents:formatted` not yet observed on #1404 (~1 min after create); recheck `gh issue view 1404 --json labels` and `gh run list -R stranske/Counter_Risk` on accept.

## Storage

- Scorecard: `artifacts/audits/Counter_Risk-2026-12-30-SCORECARD.md`; canonical `Code/Audits/Counter_Risk/2026-12-30-SCORECARD.md`.
- Ledger: `AUDIT_LEDGER.md` entry 2026-12-30.
- Repo map: `artifacts/audits/Counter_Risk-2026-12-30-00-repo-map.md`.
- Intake log: appended `intake-2026-09-04.log` for #1404.

## Verdict

Product core path **works** on macOS maintainer CLI; **coverage debt cleared** (`not exercised` 1 → 0) by honest CF7 PARTIAL scoring. One filable documentation defect filed for fleet observability; no new runtime BLOCKER found on tip.