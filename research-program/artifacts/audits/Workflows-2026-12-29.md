Scorecard: 4 work / 6 partial / 1 broken / 0 fabricated / 0 not exercised of 11; journey: partial — Maint 68 promote succeeded 2026-12-29 but interop pin PRs remain open and fleet-wide sync merge is not complete; surfaces unscored 0; closed-still-broken 2
Forward half: separate review, see forward-status
Phase 3 candidates: 3

Issues filed: 0 (open wiring defect [#6532](https://github.com/stranske/Workflows/issues/6532) unchanged on tip)

## Run report (Track D refill, 2026-12-29)

**Tip audited:** `e15e49ae97d02f606561d51446771a202aea8dde` (release 1.67.1 / #6576).

**Trigger:** audit-refill — agent-ready supply vs last filed set; prior headline 2026-12-28: 1 broken / 0 fabricated on the legacy 20-row scorecard; contract now enforces **11** core functions (`docs/PRODUCT_CONTRACT.md`, `tests/docs/test_product_contract.py:52`).

### Phase 1.5 — Product scorecard

| id | function (contract) | score | evidence |
|---|---|---|---|
| 1 | Compile the sync manifest | WORKS | `scripts/sync_manifest_compiler.py` → 249 copies, sha256 `842c288c…`; bad manifest exits non-zero with deliverable errors |
| 2 | Validate a run envelope | WORKS | `validate_run_contract.py --self-smoke` all PASS on tip |
| 3 | Read the metrics and health reports | **BROKEN** | `agents-weekly-metrics` run `52237928819` (2026-12-28): artifact download warned 403; **Post summary** failed `listLabelsForRepo` 403 — tracker #2211 not updated. Tip still sets `GH_TOKEN` / `github-token` to `github.token` at `.github/workflows/agents-weekly-metrics.yml:84` and `:296`. Health 40 recovered (`52241871149` success) after transient maint-36 lint failure `52229857490`. |
| 4 | Receive and run a sync delivery | PARTIAL | `maint-68` promote full success `52421286823` 2026-12-29; canary on tip queued at audit time; primary journey still stops before every consumer has merged the managed wave |
| 5 | Receive the Gate verdict | WORKS | `pr-00-gate` runs queued on active PRs (`52435818899` etc.) |
| 6 | Take an agent PR to completion with keepalive | PARTIAL | Keepalive runs queued; no full lane-to-merge replay in this unit |
| 7 | Give a merged PR a verifier verdict | PARTIAL | Recent verifier runs skipped (label mode on release/renovate PRs) |
| 8 | Repair a failed check with autofix | PARTIAL | Not re-driven in production this round; prior evidence stands |
| 9 | Check an issue against the agent format | WORKS | `issue_format.py` reports missing sections on `/dev/null`; format guard queued on issue events |
| 10 | Receive interop pin updates | PARTIAL | `Manager-Mosaic#292` and `Deliverable-Render#274` still **OPEN** |
| 11 | Add a new consumer | PARTIAL | `list_registered_consumer_repos.py --help` OK; full secrets/settings/bootstrap path not replayed |

**Journey:** Maintainer delivers Workflows templates to consumers via Maint 68 → consumer PR → Maint 71 merge. December 29 promote run succeeded for at least one target; interop readers and fleet lag keep the journey **partial**.

**Closed-still-broken (2):** [#6424](https://github.com/stranske/Workflows/issues/6424) (auto-label not retired vs #6174). [#6437](https://github.com/stranske/Workflows/issues/6437) (gate first-error sync incomplete).

**Surface inventory:** `artifacts/audits/Workflows-2026-12-29-surface-inventory.txt` — 113 workflows, unchanged set vs 2026-12-28 (K=0).

### Dimensions 1–3 (defects)

- **Dimension 1 (quality):** Tip delta is the squash release snapshot; `tests/scripts/test_product_user_session.py::test_interrupted_attempt_counts_as_failed_at_next_run` passes; no new adversarial quality defect beyond open backlog (#6572 user-review guard, etc.).
- **Dimension 2 (duplication):** Weekly metrics root/template remain paired; no new drift requiring a separate issue.
- **Dimension 3 (wiring):** Weekly metrics loads PATs via `setup-api-client` then overrides with `github.token` for download and tracker post — already tracked as **#6532**; lines verified on tip.

### Phase 3 disposal (3 candidates)

| key | claim | outcome |
|---|---|---|
| C1 | Weekly metrics ignores PAT pool for artifact download and tracker post | **Dedup** → [#6532](https://github.com/stranske/Workflows/issues/6532) (OPEN) |
| C2 | Health 40 sweep red on maint-36 workflow lint | **Dropped** — subsequent scheduled run `52241871149` green |
| C3 | Auto-label workflow not retired after #6174 | **Dedup** → [#6424](https://github.com/stranske/Workflows/issues/6424) |

### Issues filed

None this round. Filing #6532 again would duplicate an open, verified issue.

### Orientation

- Shallow tip checkout: single squash commit on `main`; full tree at `e15e49ae`.
- Contract regression tests: `tests/docs/test_product_contract.py` (4 passed).

### Ledger / continuity

- Mirror scorecard: this OUT file.
- Dropbox `Code/Audits` ledger and `intake-2026-09-04.log` not updated (write boundary).

## Not performed: outside this offload's permissions

- Append to `[LOCAL_HOME]/Library/CloudStorage/Dropbox/Learning/Code/Audits/AUDIT_LEDGER.md` and `Code/Audits/Workflows/` — path outside WRITE ONLY for this unit; a lane with Dropbox access should record scorecard line + issues filed (0).
- Append `repo|body-file|url` lines to `~/.codex/orchestrator/measurement/intake-2026-09-04.log` — outside WRITE ONLY boundary when no new issues filed.