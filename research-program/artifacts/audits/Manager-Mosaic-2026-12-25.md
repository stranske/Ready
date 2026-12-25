Scorecard: 9 work / 0 partial / 0 broken / 0 fabricated / 0 not exercised of 9; journey: passes (contract library probes plus mosaic-import disagree plus mosaic-run PDF→HTML e2e on committed real memos); surfaces unscored 0; closed-still-broken 0.
Forward half: separate review, see forward-status

Issues filed: 0

Phase 3 candidates: 5

# Manager-Mosaic Track D audit — 2026-12-25 (unit `D-audit-Manager-Mosaic--2026-12-25T13-50-08Z`)

**Tip:** `0700b827ff5c530a8eb88b307680e61347402634`  
**Prior scorecard (same day, earlier unit):** `26d691f` — 8 work / 1 not exercised; tip is not an ancestor of current `main` (parallel merges landed between audit windows).

## Run report

Refill trigger (`artifacts/audit-refill.md`): coverage debt **1 not exercised** on CF-9 (`mosaic-run` full path) unchanged since 2026-11-24 despite morning scorecard on `26d691f`; tip advanced to `0700b82` via squash merge **#270** (issue **#262** same-date fee disagreements).

### Phase 0 scope

- **In scope:** `src/manager_mosaic`, `scripts/validate_run_contract.py`, CLIs `mosaic-import` / `mosaic-run`, tests and contracts.
- **Excluded:** Workflows-synced `.github/**` as interior; agent bootstrap stubs under `agents/*.md`.

### Phase 1 — orient

| Check | Result |
| --- | --- |
| Tests collected | 570 |
| Full suite (Python 3.13 venv + `runner-requirements.txt`) | 570 passed |
| `ruff check src tests` | passed |
| CI `ci.yml` @ `0700b82` | success |
| Open agent-shaped issues | #278, #258 (+ trackers #1, #17) |

### Phase 1.5 — scorecard

Core functions CF-1–CF-7 (contract) unchanged; CF-8 `mosaic-import` and CF-9 `mosaic-run` re-scored on tip.

| id | score | evidence |
| --- | --- | --- |
| CF-1–CF-7 | WORKS | Contract probe slice: 242 passed (`tests/test_model_validation.py` … `test_fact_key_registry.py`) |
| CF-8 | WORKS | `tests/test_import_runs.py::test_two_producers_give_one_group_and_one_discrepancy` + same-date conflict tests from #262/#270 |
| CF-9 | WORKS | With producer wheels installed: `tests/test_mosaic_run.py::test_two_real_memos_give_one_fund_page_with_links` (PDF extract → import → HTML, 1 discrepancy); `--scan` line test still passes |

**Coverage debt:** CF-9 **not exercised → exercised** this round (local venv in unit scratch, not bare 3.12 interpreter).

Closed-issue reproductions on tip:

| Issue | Result |
| --- | --- |
| #53 quarter alias | PASS (probe slice) |
| #96 payload before construction | PASS |
| #97 evidence document-identity | PASS |
| #98 canonical discrepancy IDs | PASS |
| #100 fact-key registry | PASS |
| #101 fact provenance | PASS |
| #266 differing units/currencies | PASS (`test_detect_numeric_discrepancies_does_not_compare_differing_units`) |
| #262 same-date fee disagreements | PASS (importer/run tests in #270) |

**Verified interior defect (not filed — open #278):** `resolve_as_of_for_document` on `tests/fixtures/upstream/doc-lineage-real-documents/source/bpea-ix-staff-memo.pdf` returns `('2024-12-31', 'document_text')` because `extract_printed_as_of` (`src/manager_mosaic/documents.py:183-222`) captures a mid-body “as of December 31, 2024” sentence; live `extract_folder` on the RI+NJ pair writes `memo-2025-02-26-bpea-ix.pdf` with `as_of=2024-12-31`. Issue **#278** already tracks verify/fix for this adversarial finding.

### Dimensions 1–3 (defect pass)

| Dimension | Outcome |
| --- | --- |
| **D1 Code quality** | No new verified logic defect on contracted entry points; #270 importer/run changes covered by expanded tests. |
| **D2 Duplication** | Fee/statement helpers shared between `importer` and `run` remain intentional parallel semantics, not drift. |
| **D3 Wiring / output** | Fact-key registry, unit-aware discrepancy grouping, and `as_of:` period labels (`periods.py`) match contract; **as-of from printed cover text on RI memo is wrong but deduped to #278**. |

**Phase 3 disposition (5 candidates, 0 filed):**

| Key | Claim | Disposition |
| --- | --- | --- |
| C1 | `extract_printed_as_of` accepts unlabeled mid-sentence date on RI staff memo | **DROP** — reproduces on tip; open **#278** |
| C2 | Importer ignores `supersedes_variable_id` before document-ID tie-break | **DROP** — open **#258** |
| C3 | Stale `contract-enforcement-audit.md` “confirmed bug” rows | **DROP** — historical catalog; hygiene tests enforce delivery text |
| C4 | `scan._read_doc_result` swallows corrupt JSON | **DROP** — intentional skip for per-doc artifacts (prior round) |
| C5 | Same-date fee tie-break hides disagreements | **DROP** — fixed in **#270** / closed **#262**; regression tests pass |

Open product backlog (#258, #278) plus trackers; filing duplicates would not increase agent-ready supply.

### Dedup / continuity

- No `REFUTED:` lines (no closed-issue claim falsified on tip).
- Morning unit scored `26d691f`; this unit re-baselines on `0700b82` after merge #270.

## Not performed: outside this offload's permissions

- Applying `agents:format` / `priority:*` labels to existing issues (e.g. **#258** lacks `agents:formatted`); would use `gh issue edit` / label workflows — offload forbids editing labels on GitHub.

## Verification

| Check | Command / source | Result |
| --- | --- | --- |
| Full pytest | `python3.13 -m pytest -q` in unit venv with `runner-requirements.txt` | 570 passed |
| CF-9 e2e | `pytest tests/test_mosaic_run.py::test_two_real_memos_give_one_fund_page_with_links` | passed |
| CF-6 CLI | `scripts/validate_run_contract.py` valid/invalid fixtures | exit 0 / 1 |
| CI | `gh run list -R stranske/Manager-Mosaic --workflow ci.yml -L 1` | success @ `0700b82` |

## Artifacts

- OUT (this file): `artifacts/audits/Manager-Mosaic-2026-12-25.md`
- Canonical scorecard: `Code/Audits/Manager-Mosaic/2026-12-25-SCORECARD.md` (headline updated @ `0700b82`)
- Surface inventory: `artifacts/audits/Manager-Mosaic-2026-12-25-surface-inventory.txt` (unchanged)
- Unit checkpoint: `artifacts/audits/D-audit-Manager-Mosaic--2026-12-25T13-50-08Z.CHECKPOINT.md`
- Shared checkpoint: `artifacts/audits/CHECKPOINT.md` (appended)

## Confidence

High on scorecard probes and CI-ground-truth test count; high that #278/#258 dedup is correct (re-read bodies and re-ran RI memo `as_of` probe). Medium confidence no additional filable defects remain without duplicating repo-review backlog — tip churn is large but concentrated in already-tracked extraction/import semantics.