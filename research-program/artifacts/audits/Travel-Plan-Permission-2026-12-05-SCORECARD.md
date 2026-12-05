# Scorecard — stranske/Travel-Plan-Permission — 2026-12-05 — tip 75f28df57b0a73bde17afd4a9df43e4d2cbab9f7

Scorecard: 9 work / 0 partial / 0 broken / 0 fabricated / 0 not exercised of 9; journey: passes; surfaces unscored 0; closed-still-broken 0.
UX gate: unmeasured — TestClient and pytest probes only; no browser panel this run.

## Delta from 2026-11-04

- **PP6** upgraded from PARTIAL to **WORKS** after #1793 authenticated draft correction routes (`GET`/`POST /portal/draft/{draft_id}/edit`); new OpenAPI surface scored via PP6.
- Tip moved +1 commit (`75f28df` Workflows sync / #1804 closer repair); no core regressions in probes.
- Interior doc/hygiene gaps filed as #1812 (root shell artifacts) and #1813 (stale PRODUCT_CONTRACT header).

## 1. Live exercise results (PP1–PP9)

| id | score | gate |
|---|---|---|
| PP1 | WORKS | `test_submission_status_and_evaluation_routes_round_trip` |
| PP2 | WORKS | portal draft/submit tests in `test_http_service.py` |
| PP3 | WORKS | `test_exception_decision_is_terminal` |
| PP4 | WORKS | `test_exception_listing_escalates_and_persists` |
| PP5 | WORKS | `test_manager_review_decision_updates_status_and_history` |
| PP6 | WORKS | `test_manager_review_resubmit_refreshes_trip_plan` + `draft_correction*` suite |
| PP7 | WORKS | portal artifact download tests |
| PP8 | WORKS | `test_snapshot_route_returns_planner_contract` |
| PP9 | WORKS | expense portal export + linkage block tests |

## 2. Varying-input probes

- **fill-spreadsheet CLI:** `sample_trip_plan_minimal.json` vs `washington_dc_business_trip.json` → distinct output hashes (`9139ceb…` vs `a5ee82e…`).
- **Policy evaluation:** compliant vs blocking proposals diverge in round-trip test (unchanged from prior round).

## 3. Interior surfaces (unchanged scoring)

| surface | score | note |
|---|---|---|
| `/readyz` | PARTIAL | 503 without full planner auth env (expected) |
| ERP GL write-back | PARTIAL | export-only per `docs/accounting-integration.md` |
| `run-contract/v1` emitter | NOT EXERCISED | no `run.json` in `src/` |
| security-model legacy table | WORKS (doc) | planned section + guards pass |

## 4. Closed-issue re-probes

- #1669 overwrite guard: still passes.
- #1727 / #1728: fixes hold (`test_security_model_doc_lists_only_registered_api_routes`, `test_issues_txt_orchestration_ci_tasks_match_workflow`).
- #1804 postgres gate: closed 2026-12-05; no closed-still-broken signal in scorecard probes.

## 5. Test gate

`tests/python`: **1663 passed**, 5 skipped, 3 xfailed (198s) on Python 3.13.13 venv in unitdir. Baseline golden tests not collected locally (fixture path); CI authoritative.