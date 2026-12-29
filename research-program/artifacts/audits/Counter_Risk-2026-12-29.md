Scorecard: 6 work / 1 partial / 0 broken / 0 fabricated / 1 not exercised of 8; journey: passes; surfaces unscored 0; closed-still-broken 0.
Forward half: separate review, see forward-status

**Issues filed:** 0 — open [#1387](https://github.com/stranske/Counter_Risk/issues/1387) covers stale frozen-crash narrative in `docs/audit/23-windows-readiness.md`; [#1396](https://github.com/stranske/Counter_Risk/issues/1396) closed on tip (10-pipeline doc guard now passes).

**Phase 3 candidates:** 6

## Run summary

| Item | Value |
|------|--------|
| Unit | `D-audit-Counter_Risk--2026-12-29T14-44-22Z` (attempt 3) |
| Tip audited | `main` @ `ae7a356e3a0a09d8306fdc3c0e97504419409339` |
| Trigger | audit-refill: coverage debt 1 (`not exercised` CF7) unchanged since 2026-12-27 |
| Prior scorecard | 2026-12-29 @ `981cc0ff192b75a9d504cdfea331aae5c2917fc6` (attempt 1 same calendar day) |

## Phase 0 — scope

- **In scope:** `src/counter_risk/`, `config/`, `tests/`, operator docs; dimensions 1–3 + mandatory scorecard.
- **Out of scope:** `.github/` (Workflows sync), `design-system/`, `node_modules/`, dimensions 4–8 (forward unit).
- **Verification:** live CLI/pytest on macOS; CF7 Windows bundle not exercised.

## Phase 1 — orient

- 3518 tests collected (`+1` since `981cc0f`).
- Tip commit: #1399 sync dev tool versions from Workflows; no application logic delta since prior audit today.

## Phase 1.5 — scorecard

Canonical mirror: `artifacts/audits/Counter_Risk-2026-12-29-SCORECARD.md`.

- Primary journey: fixture-replay → full package + `manifest.json` (`unitdirs/.../run-out/`).
- Varying-input: limit/utilization/concentration probes; `tests/test_dates.py` (55); fixture-replay with distinct `--report-date-override` run folders (manifest `as_of_date` stays config-authoritative under fixture-replay — expected).
- **Coverage debt:** CF7 remains `NOT EXERCISED` (unchanged; cannot drain off macOS).

## Dimensions 1–3

| Dim | Result |
|-----|--------|
| D1 | No new correctness defect; pipeline/compute/parser subsets green (`238` + `404` + `180` under `not slow` where applied). |
| D2 | No new duplication defect worth filing (shared `_safe_int` etc. remain interior consolidation). |
| D3 | Frozen bundle wiring verified via `tests/pipeline/test_frozen_runtime_config.py`; stale **narrative** in `23-windows-readiness.md` already tracked by open #1387 — not re-filed. |

## Phase 3 — adversarial verification (disposition)

| key | claim | disposition |
|-----|-------|-------------|
| C1 | `23-windows-readiness.md` frozen reconciliation crash / silent limits | Drop: open [#1387](https://github.com/stranske/Counter_Risk/issues/1387); code uses `resolve_runtime_path` when frozen (`reconciliation.py:140-155`, `run.py:3131-3137`) |
| C2 | `10-pipeline.md` resurrected BLOCKER bodies | Drop: fixed on tip; `test_pipeline_audit_doc_does_not_claim_superseded_blockers` passes; #1396 closed |
| C3 | Parse block mislabels workflow trace as `data-quality-summary` | Drop: intentional fleet contract — NDJSON tests expect that stage id (`tests/pipeline/test_run_pipeline.py:594-599`) |
| C4 | `max_severity` schema `enum` includes `None` | Drop: interior schema quirk; in-house validator handles it (`manifest_schema.py:381`) |
| C5 | CF7 frozen bundle operator path | NOT EXERCISED: platform boundary |
| C6 | Utilization band at 90% | Drop: [#1382](https://github.com/stranske/Counter_Risk/issues/1382) closed; `test_limit_utilization` green on tip |

## Dedup / closed-issue checks

- #1375, #1386, #1385, #1396: **CLOSED**; docs guard tests in `tests/docs/test_audit_log_historical.py` pass on tip — not closed-still-broken.
- #1382 (90% utilization): **CLOSED**; utilization suite passes — not closed-still-broken.
- #1272 (headless GUI errors): **CLOSED**; headless probe passes — not refuted.

## Issue filing

No new issues filed this unit. Filing duplicate of #1387 would add noise; no additional verified defect met AGENT_ISSUE_FORMAT bar on `ae7a356`.

## Not performed: outside this offload's permissions

- Append ledger row to `[LOCAL_HOME]/Library/CloudStorage/Dropbox/Learning/Code/Audits/AUDIT_LEDGER.md` and write canonical `Code/Audits/Counter_Risk/2026-12-29-SCORECARD.md` — WRITE ONLY boundary excludes Dropbox `Code/Audits`; mirror artifacts live under `artifacts/audits/` only.
- Append `repo|body-file|url` to `~/.codex/orchestrator/measurement/intake-2026-09-04.log` — path outside WRITE ONLY list; lane may append if needed (this unit filed 0 issues).

## Verdict

Product core path **works** on macOS maintainer CLI at `ae7a356`. **Coverage debt unchanged** at 1 (CF7 Windows verification). Dimensions 1–3 found no new filable defect on the tip; agent-ready backlog remains thin with #1387 as the actionable doc-fix item. Refill trigger will not clear until CF7 is exercised or an owner accepts a proxy scoring row.