Scorecard: 9 work / 0 partial / 0 broken / 0 fabricated / 0 not exercised of 9; journey: passes; surfaces unscored 0; closed-still-broken 0.

Issues filed: [#1812](https://github.com/stranske/Travel-Plan-Permission/issues/1812), [#1813](https://github.com/stranske/Travel-Plan-Permission/issues/1813). Agents Issue Format Guard: success on runs `47564416919` (#1812), `47564420141` (#1813).

## Run summary

Track D refill triggered by stale scorecard age (2026-11-04 > 30d) and low open agent-ready backlog. Tip `75f28df57b0a73bde17afd4a9df43e4d2cbab9f7` (+1 commit since 2026-11-04 anchor `24693f7`): Workflows sync and #1804 postgres gate closer repair.

Attempts 1–2 of this unit stopped at environment/storage boundaries; attempt 3 completed with Python 3.13.13 venv in the unitdir and canonical Dropbox ledger writes enabled.

### Product scorecard

Re-exercised PP1–PP9 via `tests/python/test_product_contract.py` (86 tests) plus named HTTP gates. **PP6** is **WORKS** (was PARTIAL on 2026-11-04): authenticated `GET`/`POST /portal/draft/{draft_id}/edit` correction path from #1793. Primary journey passes end-to-end in probes. Varying-input: `fill-spreadsheet` on two fixtures produces distinct workbook hashes.

Surface inventory: 31 OpenAPI rows; only additive delta vs 2026-11-04 is draft edit routes (mapped to PP6, K=0).

Full `tests/python`: 1663 passed (198s). UX unmeasured (TestClient only).

### Dimensions (abbreviated)

| Dim | outcome |
|---|---|
| 1 Quality | No new P0/P1 logic defect verified |
| 2 Duplication | Not expanded; no filable hotspot |
| 3 Wiring | Security doc/permission guards pass; legacy paths in planned section only |
| 4 UX | Unmeasured |
| 5–7 Field / opportunities / tools | Not expanded; core healthy |
| 8 Automations / hygiene | Root shell-redirect junk files still tracked → #1812 |

### Dedup / refutation

- #1727, #1728, #1669: re-probed on tip; fixes hold — no `REFUTED:` lines.
- #1812 / #1813 distinct from prior doc issues (#1720–#1721, closed #1727/#1728).

### Artifacts

- Scorecard: `artifacts/audits/Travel-Plan-Permission-2026-12-05-SCORECARD.md`
- Surface inventory: `artifacts/audits/Travel-Plan-Permission-2026-12-05-surface-inventory.txt`
- Issue bodies: unitdir `2026-12-05-issue-bodies/`
- Checkpoint: `artifacts/audits/D-audit-Travel-Plan-Permission--2026-12-05T19-34-56Z.CHECKPOINT.md`
- Canonical mirror: `Code/Audits/Travel-Plan-Permission/2026-12-05-SCORECARD.md`