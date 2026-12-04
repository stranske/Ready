# Verification Report — D4-verify-merged-2026-12-04T01

- **Window:** `mergedAt` from `2026-12-02T13:50:25Z` through `2026-12-04T01:50:25Z` (36h anchor from discovery), across 15 `SUPPORTED_REPOS` (excluding `stranske/Orchestrator`).
- **Inventory & pacing:** Attempt 1 discovered **20** oldest eligible candidates with issue references (see discovery table in unit `pr_batch_meta.json` / prior incomplete OUT). This run **verified all 20**. No secondary rate-limit events. **0** PRs remaining in that discovery batch.
- **Reproduction:** No linked issue in this batch carried a `Reproduction:` block.
- **Offload constraint:** The brief authorizes follow-up issues and issue comments for gaps; offload rules prohibit GitHub writes. **0 follow-ups filed**; gaps would be recorded below if any.

## Summary Table

| Repo | PR | Issue(s) | Verdict | Unmet criteria | Follow-up filed |
|---|---|---|---|---|---|
| `stranske/Workflows` | [#5635](https://github.com/stranske/Workflows/pull/5635) | — (local_request) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5637](https://github.com/stranske/Workflows/pull/5637) | Maint 84 / [#5616](https://github.com/stranske/Workflows/issues/5616) context | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5642](https://github.com/stranske/Workflows/pull/5642) | [#5352](https://github.com/stranske/Workflows/issues/5352), [#5555](https://github.com/stranske/Workflows/issues/5555) (delivery record) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5640](https://github.com/stranske/Workflows/pull/5640) | [#5639](https://github.com/stranske/Workflows/issues/5639) | **VERIFIED** | None | — |
| `stranske/Doc-Lineage` | [#232](https://github.com/stranske/Doc-Lineage/pull/232) | [#231](https://github.com/stranske/Doc-Lineage/issues/231) | **VERIFIED** | None | — |
| `stranske/Deliverable-Render` | [#189](https://github.com/stranske/Deliverable-Render/pull/189) | [#188](https://github.com/stranske/Deliverable-Render/issues/188) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5644](https://github.com/stranske/Workflows/pull/5644) | [#5639](https://github.com/stranske/Workflows/issues/5639) (doc follow-up) | **VERIFIED** | None | — |
| `stranske/Inv-Man-Intake` | [#1137](https://github.com/stranske/Inv-Man-Intake/pull/1137) | [#1136](https://github.com/stranske/Inv-Man-Intake/issues/1136) | **VERIFIED** | None | — |
| `stranske/Doc-Lineage` | [#234](https://github.com/stranske/Doc-Lineage/pull/234) | [#231](https://github.com/stranske/Doc-Lineage/issues/231) (closer repair) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5645](https://github.com/stranske/Workflows/pull/5645) | [#2728](https://github.com/stranske/Workflows/issues/2728) (archive pointer) | **VERIFIED** | None | — |
| `stranske/Manager-Mosaic` | [#201](https://github.com/stranske/Manager-Mosaic/pull/201) | [#200](https://github.com/stranske/Manager-Mosaic/issues/200) | **VERIFIED** | None | — |
| `stranske/Manager-Mosaic` | [#204](https://github.com/stranske/Manager-Mosaic/pull/204) | [#203](https://github.com/stranske/Manager-Mosaic/issues/203) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5653](https://github.com/stranske/Workflows/pull/5653) | DR [#187](https://github.com/stranske/Deliverable-Render/issues/187), TMP [#6288](https://github.com/stranske/Trend_Model_Project/issues/6288) (handoff) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5649](https://github.com/stranske/Workflows/pull/5649) | [#5648](https://github.com/stranske/Workflows/issues/5648) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5659](https://github.com/stranske/Workflows/pull/5659) | [#5658](https://github.com/stranske/Workflows/issues/5658) | **VERIFIED** | None | — |
| `stranske/Deliverable-Render` | [#191](https://github.com/stranske/Deliverable-Render/pull/191) | [#190](https://github.com/stranske/Deliverable-Render/issues/190) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5664](https://github.com/stranske/Workflows/pull/5664) | [#5663](https://github.com/stranske/Workflows/issues/5663) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5662](https://github.com/stranske/Workflows/pull/5662) | (local_request; enables [#5663](https://github.com/stranske/Workflows/issues/5663) fix) | **VERIFIED** | None | — |
| `stranske/Inv-Man-Intake` | [#1141](https://github.com/stranske/Inv-Man-Intake/pull/1141) | [#1140](https://github.com/stranske/Inv-Man-Intake/issues/1140) | **VERIFIED** | None | — |
| `stranske/Workflows` | [#5666](https://github.com/stranske/Workflows/pull/5666) | (local_request; catalog for [#5662](https://github.com/stranske/Workflows/pull/5662)) | **VERIFIED** | None | — |

**Run outcome:** 20 **VERIFIED**, 0 **PARTIAL**, 0 **NOT IMPLEMENTED**.

## Per-PR Notes (evidence from squash diff)

### Interop spine (fact-set / import / render)

1. **`Workflows#5640` (`29fdcf98`) → `#5639` — VERIFIED**  
   Squash diff adds `terms.json`, `fact-set-v1.schema.json`, typed fields on `tracked-variable-v1`, `validate_fact_sets` / `--fact-set`, sync manifest + renovate preset, docs, and `test_fact_set_validator_enforces_contract_and_dictionary` with exhaustive negative cases (string rate, unknown ontology, wrong unit, bare array, step gap, bad bindings, invalid dates/ids)—not vacuous. `test_tracked_variable_typed_fields_validate` and delivery tests present. Deliberate-break step not re-run locally; test body targets dictionary-membership removal.

2. **`Doc-Lineage#232` (`f3e331a3`) → `#231` — VERIFIED**  
   Adds `emit_reference_run`, CLI `reference-run`, wrapper script, fixture expectations, and `tests/emit/test_reference_run.py` covering fleet layout, two typed steps, per-fact evidence, byte-stable rerun, and `validate_run_contract` on `run.json`/`manifest.json`.

3. **`Inv-Man-Intake#1137` (`339f4e0d`) → `#1136` — VERIFIED**  
   Adds `fact_file.py`, pipeline wiring for `facts.json` + `source/` copy, fixture `version_date`, and `tests/emit/test_fact_file.py` with percent parsing, hash-aligned document identity, empty-fact warning path, and manifest listing.

4. **`Deliverable-Render#189` (`627f8f62`) → `#188` — VERIFIED**  
   Versioned `render-store/v1`, upstream `fact_ref`, `--document-root`, and `tests/store/test_external_render_store.py` asserting validation, dual page links in HTML, legacy refusal, unknown schema, and path traversal guards.

5. **`Manager-Mosaic#201` (`55c9a836`) → `#200` — VERIFIED**  
   Full `importer.py` (`load_fact_file`, `latest_statements`, `import_runs`, `main`), `pyproject.toml` `[project.scripts]` `mosaic-import`, README, and `tests/test_import_runs.py` including two-producer discrepancy, supersession, refusals, render-store layout, and byte-stable rerun. (Issue body task checkboxes on GitHub are stale; diff satisfies every AC task.)

6. **`Manager-Mosaic#204` (`5ede8608`) → `#203` — VERIFIED**  
   Committed upstream fixtures, `PINS.json`, `refresh_upstream_fixtures.py`, `interop/joins.json` (J1/J2), and `tests/test_join_reference_runs.py` with pin SHA checks and join declaration tests.

7. **`Deliverable-Render#191` (`112ed6f0`) → `#190` — VERIFIED**  
   Mosaic-output fixture tree, refresh script extension, `interop/joins.json` (J3), and `tests/store/test_join_mosaic_output.py` for validate + render links + schema-version refusal + pin alignment.

8. **`Workflows#5649` (`b8b1087f`) → `#5648` — VERIFIED**  
   Schema/doc `unit` + `statements` on mosaic-core, fixtures, `test_mosaic_fact_unit_and_discrepancy_statements`, and `test_mosaic_consumer_validates_unit_and_statements` with rejection cases.

### Repairs & operator docs

9. **`Doc-Lineage#234` (`10dd0d5d`) → `#231` repair — VERIFIED**  
   Reorders manifest construction so `run.json` is listed in `manifest.json` with kind `envelope`; extends `test_run_record_conforms` to assert manifest paths match on-disk files and SHA-256 metadata—closes the closer gap without stubbing.

10. **`Inv-Man-Intake#1141` (`84e776a4`) → `#1140` — VERIFIED**  
    Updates run module, CLI, runbook, and PRODUCT_CONTRACT; adds `test_runbook_named_artifact_inventory_matches_writer` parsing runbook tables and comparing to `NAMED_JSON_ARTIFACTS` + writer output (substantive gate, not presence-only).

11. **`Workflows#5644` (`00d1deb8`) → `#5639` doc — VERIFIED**  
    Docs-only: `tracked-variable-v1.md` Validation section documents both `test_tracked_variable_fixture_validates` and `test_fact_set_validator_enforces_contract_and_dictionary`.

### Workflows hygiene / CI / maps

12. **`Workflows#5637` (`d2234c47`) — VERIFIED**  
    STRUCTURE.md optional `agents/` bootstrap note; `test_structure_directory_index.py` excludes `agents` from exact table match and adds `test_optional_bootstrap_directory_names_both_owners`.

13. **`Workflows#5635` (`0d9a9340`) — VERIFIED**  
    Docs-only tracker/decisions updates per local_request PR body; no implementation issue claimed.

14. **`Workflows#5642` (`b20ae6b1`) — VERIFIED**  
    Docs-only recording of Maint 84 stub prune delivery for closed markers `#5352`/`#5555`; not a re-implementation of those old CI-failure issues.

15. **`Workflows#5645` (`290c3f7a`) — VERIFIED**  
    Moves completed `#2728` plan to archive, rewires `SELFTESTS.md` to live workflow links, tightens `test_workflow_selftest_consolidation.py` assertions on guide vs archive pointers.

16. **`Workflows#5653` (`c0f9caa7`) — VERIFIED**  
    Maint 90: `MAINT90_NODE_VERSION: "24"`, Node setup on assessment/regression jobs, and assessment prompt grammar for pytest name patterns—matches PR body handoff for consumer assessment failures (no vacuous test added; workflow contract change only).

17. **`Workflows#5659` (`7c83a561`) → `#5658` — VERIFIED**  
    Adds `tests/docs/test_tracked_variable_v1_doc.py` with broken-pattern vs WORKFLOWS_ROOT checks (substantive). Closes CI-failure issue via formatted test module; tracked PR `#5657` later merged separately with the same test theme.

18. **`Workflows#5662` (`a7915978`) — VERIFIED**  
    Gate `docs-guard` runs `test_tracked_variable_v1_doc.py`; `[pair.19]` allowlist records Workflows-only divergence (paired with `#5664`).

19. **`Workflows#5664` (`9b46a9a3`) → `#5663` — VERIFIED**  
    Allowlist-only repair: `main_sha256` + divergence narrative for guide guard; matches `#5663` AC (drift check commands cited in PR body; diff is the fingerprint/allowlist edit).

20. **`Workflows#5666` (`91324d26`) — VERIFIED**  
    `docs/ci/WORKFLOWS.md` docs-guard row names tracked-variable guide tests; docs-only catalog alignment after `#5662`.

## Confidence & limits

- **High** on interop PRs where named acceptance tests appear in the squash diff with multi-assertion negative cases.
- **Medium** on doc-only and CI-healing PRs: verdicts rely on diff ↔ issue/PR text alignment; pytest/CI were not re-executed locally in this offload.
- **Deliberate-break** transcripts in issue bodies were not re-run; presence of targeted tests that would fail on described breaks is treated as the gate.

## Changed artifacts

- `[LOCAL_HOME]/.codex/automations/research-program/artifacts/verification/D4-verify-merged-2026-12-04T01.md` (this file)
- `[LOCAL_HOME]/.codex/automations/research-program/artifacts/verification/D4-verify-merged-2026-12-04T01.CHECKPOINT.md` (appended ledger)