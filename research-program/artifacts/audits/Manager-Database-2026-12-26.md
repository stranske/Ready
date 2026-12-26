Scorecard: 7 work / 1 partial / 0 broken / 0 fabricated / 0 not exercised of 8; journey: passes; surfaces unscored 0; closed-still-broken 0.
Forward half: separate review, see forward-status

**Tip:** `baa63502b3e06f6812a84e3601b92b2405cdb3a5` (`Cursor bootstrap for #2063 (#2066)`). **Issues filed:** 0. **Phase 3 candidates:** 6.

## Run summary

Track D refill audit (dimensions 1–3 + scorecard). Canonical scorecard: `Code/Audits/Manager-Database/2026-12-26-SCORECARD.md`. Unit: `D-audit-Manager-Database--2026-12-26T01-53-35Z`.

### Phase 1 — orient

- OpenAPI inventory: 45 paths (`api.chat` app); +1 vs 2026-11-25 (`GET /api/alerts/delivery-outcomes/count`, covered by MDB-8 probes).
- Open agent-ready implementation issues: 1 substantive (`#2056`); trackers `#1164`, `#927`; follow-up `#2050`.
- CI: recent workflows success on `main` (Schema Idempotence, Agents gates).

### Phase 1.5 — scorecard

Re-exercised MDB-1–MDB-8 via targeted pytest batches (manager API, diffs, search, chat/nl_query, upload, alerts journey, WASM demo, EDGAR/daily diff). **MDB-3 → PARTIAL:** nightly EDGAR discovery still defaults to `13F-HR` only (`adapters/edgar.py:24`), `list_new_filings` emits no `form`/report period (`adapters/edgar.py:367-373`), and `_upsert_filing_legacy` does not persist `period_end` (`etl/edgar_flow.py:194-254`) — matches open [#2056](https://github.com/stranske/Manager-Database/issues/2056). Fixture-driven diff/amendment tests pass; the gap is the live scheduled ingest contract, not query APIs.

Primary journey (register → ingest → search → research → dashboard) passes on isolated SQLite/API probes.

### Dimensions 1–3 (defect pass)

| Dimension | Notes |
|---|---|
| D1 Code quality | Tip change hardens `NLQueryChain` manager SQL scoping (nested subquery rejection, parenthesized WHERE). No new correctness defect verified beyond [#2056](https://github.com/stranske/Manager-Database/issues/2056). |
| D2 Duplication | No new consolidation candidate rose above interior priority. |
| D3 Wiring | `api/chat.py` passes normalized `manager_ids` into `nl_query`/`rag_search`; holdings filters fail closed on unresolved manager. Scheduled EDGAR → diff wiring gap is [#2056](https://github.com/stranske/Manager-Database/issues/2056). |

### Phase 3 — adversarial disposal (6 candidates)

| key | claim | disposition |
|---|---|---|
| C1 | Nightly EDGAR omits amendments/period → daily diffs skip managers | **Dedup** open [#2056](https://github.com/stranske/Manager-Database/issues/2056); drives MDB-3 PARTIAL score |
| C2 | `DELETE /managers` leaves orphans | **Drop** — closed #1696; `tests/test_manager_api.py::test_delete_manager_cascades_related_records` passes |
| C3 | Evidence object schema drift | **Drop** — `chains/evidence.py` now carries `schema_version`, `evidence_id`, `fact_ref`; tests validate schema |
| C4 | `scripts/seed_managers.py` Postgres-only | **Drop** — uses `connect_db()` on tip |
| C5 | Local `test_ui_auth` failures | **INSUFFICIENT_EVIDENCE** — PyArrow missing in audit env; CI green |
| C6 | `#1786` bitemporal still broken | **Drop** — replay tests pass on tip |

### Closed-issue reproductions

- `#1786`: `tests/test_bitemporal_holdings.py -k "original_replay or reverse_order"` — 2 passed.

### Delivery

No new AGENT_ISSUE_FORMAT issues filed (sole headline partial already tracked as `#2056`). Open implementation backlog for agents remains `#2056`.

## Not performed: outside this offload's permissions

None.