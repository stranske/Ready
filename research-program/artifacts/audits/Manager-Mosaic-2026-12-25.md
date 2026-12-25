Scorecard: 8 work / 0 partial / 0 broken / 0 fabricated / 1 not exercised of 9; journey: passes (contract library path plus mosaic-import disagree probe plus mosaic-run --scan); surfaces unscored 0; closed-still-broken 0.
Forward half: separate review, see forward-status

Issues filed: 0

Phase 3 candidates: 4

# Manager-Mosaic Track D audit — 2026-12-25

**Tip:** `26d691fe99fa9e613de929069c96dbda405af399`  
**Unit:** `D-audit-Manager-Mosaic--2026-12-25T01-46-24Z`  
**Prior scorecard:** 2026-11-24 @ `6eb1c5e` (7 CF rows; 0 filed)

## Run report

Refill trigger (`artifacts/audit-refill.md`): scorecard age 31d and open agent-ready supply low; tip moved `6eb1c5e` → `26d691f` (+~201 commits). Product growth is mostly `mosaic-import`, `mosaic-run`, `scan`, `run`, `importer`, and expanded pytest coverage; CI `ci.yml` success on tip.

### Phase 0 scope

- **In scope:** `src/manager_mosaic`, `scripts/validate_run_contract.py`, CLIs `mosaic-import` / `mosaic-run`, tests and contracts.
- **Excluded:** Workflows-synced `.github/**` as interior (re-scored YAML parse only).

### Phase 1.5 — scorecard

Contract CF-1–CF-7 re-probed on tip (named tests + CF-6 CLI). Added inventory-only CF-8 (`mosaic-import`) and CF-9 (`mosaic-run`): import disagree probe **WORKS**; full `mosaic-run` PDF→render **NOT-EXERCISED** locally without runner producer installs (scan subcommand **WORKS** on committed fixtures). Surfaces unscored cleared by scoring the two new inventory rows.

Closed-issue reproduction on tip:

| Issue | Result |
| --- | --- |
| #53 quarter alias | PASS |
| #96 payload before construction | PASS |
| #97 evidence document-identity | PASS |
| #98 canonical discrepancy IDs | PASS |
| #100 fact-key registry | PASS |
| #101 fact provenance | PASS |
| #266 differing units/currencies | PASS (`test_detect_numeric_discrepancies_does_not_compare_differing_units`) |

### Dimensions 1–3 (defect pass)

| Dimension | Outcome |
| --- | --- |
| **D1 Code quality** | No new verified logic defect on product entry points; `ruff check src tests` clean; 486 passed / 20 skipped full suite. |
| **D2 Duplication** | Shared fee/statement logic between `importer` and `scan` is intentional cross-command reuse, not drift. |
| **D3 Wiring / output** | `extraction_thresholds.yaml` packaged and referenced from `document_worker.py:20`; fact-key registry and unit-aware discrepancy grouping match contract and #266 fix. |

**Phase 3 disposition (4 candidates, 0 filed):**

| Key | Claim | Disposition |
| --- | --- | --- |
| C1 | Stale `contract-enforcement-audit.md` confirmed-bug rows | DROP — historical snapshot by design; `tests/test_repo_hygiene.py` requires pending delivery text |
| C2 | `scan._read_doc_result` hides JSON errors | DROP — intentional skip for corrupt per-doc artifacts |
| C3 | `evaluate_claim` ignores `as_of:` period labels | DROP — already open #263 |
| C4 | Same-date fee tie-break hides disagreements | DROP — already open #262 / #258 |

Open product backlog (#262–#269, #258, etc.) is agent-ready; filing duplicates would not add supply.

### Dedup / continuity

- Open trackers: #1, #17 only among non-product items.
- No `REFUTED:` lines (no closed-issue claim falsified on tip).

## Verification

| Check | Result |
| --- | --- |
| `pytest -q --no-cov` | 486 passed, 20 skipped |
| Contract probe slice | 198 passed |
| `ruff check src tests` | passed |
| `gh run list` ci.yml @ 26d691f | success |
| Issues filed | 0 |

## Artifacts

- OUT: `artifacts/audits/Manager-Mosaic-2026-12-25.md`
- Scorecard (canonical headline): `Code/Audits/Manager-Mosaic/2026-12-25-SCORECARD.md`
- Surface inventory: `artifacts/audits/Manager-Mosaic-2026-12-25-surface-inventory.txt`
- Checkpoint: `artifacts/audits/D-audit-Manager-Mosaic--2026-12-25T01-46-24Z.CHECKPOINT.md`

## Confidence

**High** that contracted library core functions work on `26d691f` and closed remediations remain fixed. **High** that zero new filings is correct given open #262–#269. **Medium** on latent `mosaic-run` full-path defects — would change mind with a reproducible failure on CI producer-installed e2e or after scoring CF-9 on a runner-equipped host.