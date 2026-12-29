Scorecard: 6 work / 1 partial / 0 broken / 0 fabricated / 1 not exercised of 8; journey: passes; surfaces unscored 0; closed-still-broken 0.
Forward half: separate review, see forward-status

**Issues filed:** 1 — [#1396](https://github.com/stranske/Counter_Risk/issues/1396) (P2 stale `10-pipeline.md` BLOCKER body vs current fail-breach and pipeline wiring).

**Phase 3 candidates:** 7

## Run summary

| Item | Value |
|------|--------|
| Unit | `D-audit-Counter_Risk--2026-12-29T02-35-34Z` (attempt 1) |
| Tip audited | `main` @ `981cc0ff192b75a9d504cdfea331aae5c2917fc6` |
| Trigger | audit-refill: coverage debt 1 (`not exercised` CF7) unchanged since 2026-12-27 |
| Prior scorecard | 2026-12-28 @ `c8142e88f3d39eed7d3a41f62d221409922746cf` |

## Phase 0 — scope

- **In scope:** `src/counter_risk/`, `config/`, `tests/`, operator docs; dimensions 1–3 + mandatory scorecard.
- **Out of scope:** `.github/` (Workflows sync), `design-system/`, `node_modules/`, dimensions 4–8 (forward unit graded 2026-12-24).
- **Verification:** live CLI/pytest on macOS; CF7 Windows bundle not exercised.

## Phase 1 — orient

- 3517 tests collected (`+4` since 2026-12-28 count).
- Tip commit: workflow template sync (#1393); application delta since prior audit is `limits.py` utilization-band rounding plus audit-doc/test hardening already on `c8142e88`.

## Phase 1.5 — scorecard

Canonical mirror: `artifacts/audits/Counter_Risk-2026-12-29-SCORECARD.md`.

- Primary journey: fixture-replay → full package + `manifest.json` (`unitdirs/.../run-out/`).
- Varying-input: limit percent/denominator and utilization-band probes; report-date suite; fixture-replay with distinct `--report-date-override` values.
- **Coverage debt:** CF7 remains `NOT EXERCISED` (unchanged; cannot drain off macOS).

## Dimensions 1–3

| Dim | Result |
|-----|--------|
| D1 | No new runtime defect; `test_limit_utilization` and manifest data-quality suites green. |
| D2 | No new duplication defect (`pipeline.py` shadow module still absent). |
| D3 | One **documentation** defect filed: `docs/audit/10-pipeline.md` contradicts `data_quality.py:295-312` and current `reconcile_series_coverage` wiring (#1396). Open [#1387](https://github.com/stranske/Counter_Risk/issues/1387) still tracks stale `23-windows-readiness.md` summary. |

## Phase 3 — adversarial verification (disposition)

| key | claim | disposition |
|-----|-------|-------------|
| C1 | `10-pipeline.md` BLOCKER fail-breach never RED | **Filed #1396** |
| C2 | `23-windows-readiness.md` frozen crash narrative | Drop: open [#1387](https://github.com/stranske/Counter_Risk/issues/1387) |
| C3 | `AUDIT_REPORT.md` exec summary stale | Drop: [#1386](https://github.com/stranske/Counter_Risk/issues/1386) closed on tip |
| C4 | Utilization band wrong at exactly 90% | Drop: [#1382](https://github.com/stranske/Counter_Risk/issues/1382) closed; rounding fix on tip |
| C5 | Dead `pipeline.py` module | INSUFFICIENT_EVIDENCE: file absent; doc-only via #1396 |
| C6 | NaN WAL via exposure_maturity_schedule | INSUFFICIENT_EVIDENCE: no live `_coerce_float` path on tip |
| C7 | CF7 frozen bundle path | NOT EXERCISED: platform boundary |

## Dedup / closed-issue checks

- #1375 (wiring doc): **CLOSED**; `test_functionality_wiring_audit_doc_does_not_claim_superseded_blockers` passes.
- #1380 (change attribution): `tests/test_change_attribution_report.py` 120 passed — not closed-still-broken.
- #1272 (headless GUI errors): **CLOSED**; headless probe passes — not refuted.

## Issue filing

| Issue | Title |
|-------|--------|
| [#1396](https://github.com/stranske/Counter_Risk/issues/1396) | 10-pipeline.md body still claims superseded BLOCKER pipeline defects |

Format guard: no `Agents Issue Format` workflow run visible within 15s of open; recheck `gh run list -R stranske/Counter_Risk` on accept.

## Not performed: outside this offload's permissions

- Append ledger row to `[LOCAL_HOME]/Library/CloudStorage/Dropbox/Learning/Code/Audits/AUDIT_LEDGER.md` and write canonical `Code/Audits/Counter_Risk/2026-12-29-SCORECARD.md` — WRITE ONLY boundary excludes Dropbox `Code/Audits`; mirror artifacts live under `artifacts/audits/` only.
- Append `repo|body-file|url` to `~/.codex/orchestrator/measurement/intake-2026-09-04.log` — path outside WRITE ONLY list; lane may append: `stranske/Counter_Risk|issue-10-pipeline-stale.md|https://github.com/stranske/Counter_Risk/issues/1396`.

## Verdict

Product core path **works** on macOS maintainer CLI; **coverage debt unchanged** at 1 (`CF7` Windows verification). Refill filed one verified dimension-audit doc defect; no new runtime BLOCKER on tip. Next measurable drain for refill trigger: exercise CF7 on Windows or add an accepted cross-platform proxy that scores the row without claiming full operator release.