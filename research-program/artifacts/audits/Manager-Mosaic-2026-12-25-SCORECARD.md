# Scorecard — stranske/Manager-Mosaic — 2026-12-25 — tip 26d691fe99fa9e613de929069c96dbda405af399

Scorecard: 8 work / 0 partial / 0 broken / 0 fabricated / 1 not exercised of 9; journey: passes (contract library path plus mosaic-import disagree probe plus mosaic-run --scan); surfaces unscored 0; closed-still-broken 0.

## 1. Purpose and core functions

| id | core function | entry point | source |
| --- | --- | --- | --- |
| CF-1 | validate mosaic store | `validate_payload` / `Store.from_dict` | contract |
| CF-2 | derive gaps without status change | `derive_gaps` | contract |
| CF-3 | numeric discrepancy detection | `detect_numeric_discrepancies` | contract |
| CF-4 | thesis claim evaluation | `evaluate_claim` | contract |
| CF-5 | evidence object validation | `validate_evidence_object` | contract |
| CF-6 | offline run-contract validation | `scripts/validate_run_contract.py` | contract |
| CF-7 | opt-in fact-key registry | `validate_fact_keys` / `strict_fact_keys` | contract |
| CF-8 | join upstream run folders | `mosaic-import` | README + inventory (not yet in contract; #267 tracks mosaic-run doc) |
| CF-9 | manager PDF folder run | `mosaic-run` | README + inventory |

## 2. Live exercise results

| id | score | how exercised | varying-input check |
| --- | --- | --- | --- |
| CF-1 | WORKS | `test_payload_collects_structural_and_independent_semantic_defects` | structural tamper vs clean |
| CF-2 | WORKS | `test_derive_gaps_leaves_status_unchanged` | gap listed, status unchanged |
| CF-3 | WORKS | `test_detect_numeric_discrepancies_groups_equivalent_period_labels` | alias periods group |
| CF-4 | WORKS | `tests/test_thesis_monitoring.py` (supported/contradicted) | threshold verdict moves with fact value |
| CF-5 | WORKS | `test_document_identity_combined_defects_returns_all_three_violations` | combined vs clean |
| CF-6 | WORKS | CLI valid fixture exit 0 / invalid exit 1 | excerpt violation message |
| CF-7 | WORKS | `tests/test_fact_key_registry.py` strict paths | typo raises vs registered passes |
| CF-8 | WORKS | `test_two_producers_give_one_group_and_one_discrepancy` | disagreeing fee values emit one delta |
| CF-9 | NOT-EXERCISED | `mosaic-run --scan` via `test_committed_real_memo_fixtures_produce_expected_scan_line` | full PDF→HTML path needs `deliverable_render` + `doc_lineage` + `inv_man_intake` (pytest importorskip off-CI) |

## 3. Audit rounds on this repo

See `Code/Audits/Manager-Mosaic/README.md` and ledger entry 2026-11-24.

## 4. Core function × audit matrix

All contract rows WORKS on tip; closed remediation issues #53, #96, #97, #98, #100, #101, #266 reproductions pass.

## 5. Productivity verdict

Since 2026-11-24 the tip advanced with mosaic-import/mosaic-run/scan/run paths (#215, #218) and a large test expansion (486 passed vs 285). Open agent-ready backlog refilled via repo-review issues #262–#269 rather than silent defects on contracted library entry points.

## 6. Surface inventory and coverage

Scored 9 / 9. New since 2026-10-24: `mosaic-import`, `mosaic-run`, `manager_mosaic.importer.import_runs`, `manager_mosaic.run.main`, `manager_mosaic.scan.format_line`. Inventory: `research-program/artifacts/audits/Manager-Mosaic-2026-12-25-surface-inventory.txt`.

## 7. Environment notes

Audit interpreter Python 3.12 (repo requires 3.13+; CI is ground truth on 3.13/3.14). `mosaic-run` end-to-end probes skip locally without runner producer wheels; scan submodule exercised on committed real memo fixtures.