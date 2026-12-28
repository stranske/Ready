Scorecard: 6 work / 12 partial / 1 broken / 0 fabricated / 1 not exercised of 20; journey: partial — Maint 68 canary deliveries green on 2026-12-28 but the primary journey still stops before every consumer has merged the managed template wave; surfaces unscored 0; closed-still-broken 2
Forward half: separate review, see forward-status
Phase 3 candidates: 6

Issues filed: 1 — https://github.com/stranske/Workflows/issues/6532

## Run report (Track D refill, 2026-12-28)

**Tip audited:** `364bfcf409dad1738a98ac42cf169e71e982b904` (merge of #6528 / product-session interrupted handling for #6526).

**Trigger:** audit-refill supply ≤25% of last filed set; prior scorecard 2026-12-27 recorded 1 broken / 0 fabricated (weekly metrics / token exhaustion).

### Phase 1.5 — Product scorecard

Re-scored all 20 core functions from `docs/PRODUCT_CONTRACT.md` plus the 2026-12-27 inventory; no new workflow or CLI surfaces since the last `surface-table.tsv` (K=0).

| Δ vs 2026-12-27 | id | score | evidence |
|---|---|---|---|
| unchanged | 1–2 | WORKS | Local: `sync_manifest_compiler.py` → 249 copies; `validate_run_contract.py --self-smoke` all PASS |
| unchanged | 3 | **BROKEN** | Production run `52237928819` (2026-12-28T06:15Z): job failed on **Post summary to tracking issue** with `403` on `issues.listLabelsForRepo`; tracker #2211 not updated |
| improved ops, journey unchanged | 4 | PARTIAL | Maint 68 canary runs success 2026-12-28T11:19Z and 12:41Z; Maint 71 merge job in progress 15:15Z — fleet-wide merge not complete |
| unchanged | 5–9, 11–19 | PARTIAL / WORKS | No contradictory production re-run in this unit; Dec 27 evidence stands |
| unchanged | 10 | PARTIAL | `gh pr view` 2026-12-28: Manager-Mosaic#292 and Deliverable-Render#274 still **OPEN** (pins correct per Dec 27) |
| fix on tip | 6 | PARTIAL→edge | `tests/scripts/test_product_user_session.py::test_interrupted_attempt_counts_as_failed_at_next_run` **passes** on tip (#6526 repair); production keepalive stats not re-counted this round |
| unchanged | 20 | NOT EXERCISED | No live lane loads portable operation fence |

**Journey:** Still stops at merged sync delivery in every consumer; December 28 canary/full deliveries ran, but Orchestrator/Counter_Risk/TMP trial repos and lag called out in the 2026-12-27 report were not all re-measured in this short refill.

**Closed-still-broken (2):** #6174 closed (retire auto-label) but `.github/workflows/agents-auto-label.yml` still present — open [#6424](https://github.com/stranske/Workflows/issues/6424). #6140 gate first-error — open [#6437](https://github.com/stranske/Workflows/issues/6437) (consumer sync incomplete).

### Dimensions 1–3 (defects only)

- **Dimension 1 (quality):** Tip delta is narrow; product-session interrupted tests green; no new filable hygiene defect adversarially verified beyond open backlog.
- **Dimension 2 (duplication):** `agents-weekly-metrics.yml` root/template still paired; no new drift requiring a separate issue this round.
- **Dimension 3 (wiring):** **Filed #6532** — `setup-api-client` loads PATs (`.github/workflows/agents-weekly-metrics.yml:44-63`) but **Download metrics artifacts** forces `GH_TOKEN: ${{ github.token }}` (`:84`) and **Post summary** uses `github-token: ${{ github.token }}` (`:296`), so repository-token exhaustion (#6482 context) prevents posting the weekly summary even when aggregation ran.

### Phase 3 disposal (6 candidates)

| key | claim | outcome |
|---|---|---|
| C1 | Weekly metrics ignores PAT pool for artifact download and tracker post | **Filed #6532** |
| C2 | `create-github-app-token@v3` `client-id` inputs invalid per local YAML linter | **Dropped** — fleet tests require `client-id` (`tests/workflows/test_gate_trigger_contract.py:211`); deliberate v3 contract |
| C3 | Auto-label not retired after #6174 | **Dedup** → #6424 |
| C4 | Gate first-error missing in consumers after #6140 | **Dedup** → #6437 |
| C5 | Weekly report window truncation | **Dedup** → #6442 |
| C6 | Product-session faults not filed by top-up | **Dedup** → #6502 |

### Issues filed

1. [#6532](https://github.com/stranske/Workflows/issues/6532) — [P2] Weekly metrics pins `github.token` for download and tracker post after loading PATs.

Format guard: awaited on issue open (`agents:formatted` not yet confirmed in this session).

### Orientation

- Python tests collected: 49198 (8.5s collect).
- Open `agents:formatted` pool remains large (~44 per refill table); this round adds one verified wiring defect tied to the broken scorecard row CF3.

### Ledger / continuity

- Dropbox `Code/Audits/Workflows/2026-12-28-SCORECARD.md` not written (Track D mirror is this OUT file).
- `AUDIT_LEDGER.md` append attempted below if writable.

## Not performed: outside this offload's permissions

None for issue filing or clone-local verification. Updating GitHub labels beyond create-issue, editing issues, or merging PRs was not required.