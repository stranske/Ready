Scorecard: 7 work / 3 partial / 0 broken / 0 fabricated / 0 not exercised of 10; journey: passes; surfaces unscored 0; closed-still-broken 0
Forward half: separate review, see forward-status
Phase 3 candidates: 0

Issues filed: 0

# Doc-Lineage audit — 2026-12-26

Audited `stranske/Doc-Lineage` at `79dd66ab020b6400eec660e1c4fa8c42483f1db3`.

## Trigger

Track D demand-driven refill (`artifacts/audit-refill.md`): scorecard dated 2026-11-25 is 31d old (>30); agent-ready open implementation issues at 0% of last filed set.

## Outcome

Tip advanced from `8ec540ad537043b51c39c7ec8b554c1d6b676730` (2026-11-25 audit) with sync/bootstrap commit `79dd66a` (CI green). Mechanical surface inventory gained three CLI commands since the 2026-11-25 inventory file (`classify-sections`, `lookup-classified-sections`, `reference-run`); all three were exercised or covered by targeted pytest this round. No new filable defects after dimensions 1–3 and adversarial verification.

| Core function | Result | Evidence | Varying-input check |
| --- | --- | --- | --- |
| CF-1 Ingest offline PDF to manifested run | WORKS | `doc-lineage ingest tests/fixtures/synthetic_lpa.pdf` → 2 segments; CalPERS fixture → 1 segment | SHA-256 `b7099318…` vs CalPERS digest differs; segment counts track PDFs |
| CF-2 OCR recovery for textless pages | PARTIAL | `default_ocr_backend()` → `None` on host | CI `ocr-smoke.yml` owns real-backend path (#186); local host not exercised |
| CF-3 Persisted PDF section pairing + replay | WORKS | `pair-sections` synthetic vs CalPERS → `cmp_946f2dde…`; `lookup-section-pairing` replays | Self-pair vs cross-pair yields different decision counts |
| CF-4 Classified section comparison | WORKS | `pytest tests/blackline/test_classified_section_comparison.py` → 32 passed | Tests cover tier/class changes across paired ingests |
| CF-5 DOCX comparison + tracked-changes export | WORKS | `pytest tests/export/test_docx_redline_golden.py` → 13 passed | Golden suite varies revised text bytes |
| CF-6 Legal-fee extract + fact-key map | PARTIAL | `extract-variables` with `fund:alpha_iv` vs `fund:beta_v` changes `entity_ref` | Contract-limited management-fee grammar per `docs/contracts/tracked-variable-v1.md#extraction-coverage` |
| CF-7 EDGAR EX-10 harvest | WORKS | `harvest-edgar --fixture tests/fixtures/harvest/edgar_ex10_filing.json` → 2 exhibits | Fixture-backed offline path |
| CF-8 Confirmed supersession edges | PARTIAL | `pytest tests/lineage/` → 75 passed | Library-only; evidence presence varies edges in tests |
| CF-9 Page-attributed PDF text extract | WORKS | `extract()` synthetic → 2 spans / 718 chars; CalPERS → 0 spans (no text layer) | Span count tracks text-layer presence |
| CF-10 Fleet-layout reference run | WORKS | `reference-run` synthetic LPA → 2 facts in `facts.json` | `--as-of 2024-06-30` vs `2025-01-01` changes fact `as_of` |

Primary journeys (all pass):

1. Ingest → `extract-variables` → `export-fact-key-map` (entity-ref varying-input confirmed)
2. Ingest pair → `pair-sections` → `lookup-section-pairing`
3. `reference-run` on synthetic LPA → fleet-layout `run.json` / `facts.json`
4. DOCX pair → comparison record → native redline (pytest golden + CLI wiring)

Surface inventory diff vs 2026-11-25 file: **+3 CLI** (`classify-sections`, `lookup-classified-sections`, `reference-run`), **+1 library** (`vocab legal_clauses`). All newly listed surfaces scored this round; **surfaces unscored 0** for the next diff.

## Verification and deduplication

- **Tests:** Python 3.13 venv, `pytest tests -q` → **956 passed, 22 skipped** (~250s). CI `ci.yml` success on tip (`51842186221`).
- **Lint:** `ruff check src tests` → 0 violations.
- **Closed-issue re-probe:** #182, #185, #193 acceptance tests pass. #95 (`test_malformed_content_hashes_rejected`) passes — not closed-still-broken. #290 competing-fee guard covered by `test_competing_staff_fee_bullet_emits_no_facts_and_unresolved_warning`.
- **Open backlog:** Only #1 (Dependency Dashboard) and #19 (metrics tracker) — not implementation defects. No duplicate filable defects.

## Dimension notes (1–3 only)

| Dim | Finding |
| --- | --- |
| 1 Code quality | Ruff clean; pytest green on tip; no new logic hotspots in `src/doc_lineage/` on delta |
| 2 Duplication | Large `.github`/tools sync in `79dd66a` is template-owned; app packages unchanged structurally on delta |
| 3 Wiring | Config→CLI→library paths traced for scored surfaces; varying-input probes move outputs as expected |

## Phase 3

No candidate defects survived verification on tip (0 disposed). Considered and dropped: re-opened #95/#290 reproduction paths (green on tip); workflow/sync-only churn excluded per Phase-0 boundary.

## Risks and limits

- High confidence on offline ingest, pairing, classification (test-backed), DOCX blackline, harvest, reference-run on synthetic LPA, and extraction grammar for documented subset.
- CF-2 / CF-6 / CF-8 remain **PARTIAL** by contract (OCR host, extraction grammar, library-only supersession), not regressions.
- Clone is depth-1 at tip; continuity relies on `Code/Audits` ledger and prior audit artifacts, not full git history in the offload checkout.
- No `docs/PRODUCT_CONTRACT.md`; README status table continues to anchor core-function IDs (adoption issue not filed — README already encodes the contract with hygiene gates in `test_repo_hygiene.py`).

## Delivery

- Issues filed: **0**
- Artifacts: `artifacts/audits/Doc-Lineage-2026-12-26-surface-inventory.txt`, `Code/Audits/Doc-Lineage/2026-12-26-SCORECARD.md`, `2026-12-26-audit-run.md`
- Checkpoint: `artifacts/audits/D-audit-Doc-Lineage--2026-12-26T01-53-38Z.CHECKPOINT.md`