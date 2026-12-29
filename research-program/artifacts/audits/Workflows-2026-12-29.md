Scorecard: 4 work / 7 partial / 0 broken / 0 fabricated / 0 not exercised of 11; journey: partial — Maint 68 canary on tip `57e0bc904` succeeded 2026-12-29 and interop pin PRs remain open; surfaces unscored 0; closed-still-broken 1
Forward half: separate review, see forward-status
Phase 3 candidates: 5

Issues filed: 0 (live defects covered by open issues [#6437](https://github.com/stranske/Workflows/issues/6437), [#6589](https://github.com/stranske/Workflows/issues/6589); weekly-metrics wiring fixed on tip via [#6610](https://github.com/stranske/Workflows/pull/6610) / closed [#6532](https://github.com/stranske/Workflows/issues/6532))

## Run report (Track D refill, attempt 2 — unit `D-audit-Workflows--2026-12-29T14-44-20Z`)

**Tip audited:** `57e0bc904c832cebf8ce768274ce42004be519fc` (release squash: health-68 sync-coverage lease [#6364](https://github.com/stranske/Workflows/pull/6364) plus fleet template/CI bundle).

**Trigger:** audit-refill — prior headline (same day, `e15e49ae`): 1 broken / 0 fabricated on CF3 weekly metrics.

### Phase 1.5 — Product scorecard

| id | function (contract) | score | evidence |
|---|---|---|---|
| 1 | Compile the sync manifest | WORKS | `python scripts/sync_manifest_compiler.py --manifest .github/sync-manifest.yml` → 246 copies, sha256 `4caf9b97…`; `/dev/null` manifest → non-zero with validation error |
| 2 | Validate a run envelope | WORKS | `validate_run_contract.py --self-smoke --registry config/backplane_participants.json --repo stranske/Workflows` all PASS |
| 3 | Read the metrics and health reports | **PARTIAL** | `health-40-sweep` success `52465579273` (2026-12-29). Last `agents-weekly-metrics` run `52237928819` (2026-12-28) still **failure** on tracker post; tip wires download/post through `env.ACTIONS_BOT_PAT \|\| env.SERVICE_BOT_PAT \|\| github.token` (`.github/workflows/agents-weekly-metrics.yml:84`, `:296`) per closed [#6532](https://github.com/stranske/Workflows/issues/6532) / [#6610](https://github.com/stranske/Workflows/pull/6610) — production not re-run before this unit |
| 4 | Receive and run a sync delivery | PARTIAL | `maint-68` canary success `52421286823` on tip SHA; fleet-wide merged wave not complete |
| 5 | Receive the Gate verdict | WORKS | Recent `pr-00-gate` runs success (e.g. 2026-12-29T17:34Z) |
| 6 | Take an agent PR to completion with keepalive | PARTIAL | Keepalive runs active; no full lane-to-merge replay |
| 7 | Give a merged PR a verifier verdict | PARTIAL | Recent verifier runs skipped (label mode) |
| 8 | Repair a failed check with autofix | PARTIAL | Not re-driven in production this round |
| 9 | Check an issue against the agent format | WORKS | `issue_format.py /dev/null` reports missing sections |
| 10 | Receive interop pin updates | PARTIAL | [Manager-Mosaic#292](https://github.com/stranske/Manager-Mosaic/pull/292), [Deliverable-Render#274](https://github.com/stranske/Deliverable-Render/pull/274) still **OPEN** |
| 11 | Add a new consumer | PARTIAL | `list_registered_consumer_repos.py` lists fleet; bootstrap/secrets path not replayed |

**Journey:** Maintainer → Maint 68 delivery → consumer PR → Maint 71 merge. December 29 canary on current tip succeeded; interop readers and consumer lag keep journey **partial**.

**Closed-still-broken (1):** [#6437](https://github.com/stranske/Workflows/issues/6437) (gate first-error repair reached 1/16 consumers). **Cleared since prior pass:** [#6424](https://github.com/stranske/Workflows/issues/6424) closed 2026-12-29; `agents-auto-label.yml` absent on tip.

**Surface inventory:** `artifacts/audits/Workflows-2026-12-29T14-44-20Z-surface-inventory.txt` — 112 workflow files. vs morning inventory at `e15e49ae`: retired `agents-auto-label.yml` and `codeql.yml`; additional health/maint/reusable workflows are **interior** (CF3/CF5 plumbing), scored K=0.

### Dimensions 1–3 (defects)

- **Dimension 1 (quality):** `tests/scripts/test_check_consumer_sync_drift.py` (190 passed), `tests/workflows/test_health_68_liveness.py` (31 passed, 1 live probe skipped), product-session interrupted test green; no new adversarial quality defect beyond open P1 backlog ([#6589](https://github.com/stranske/Workflows/issues/6589), etc.).
- **Dimension 2 (duplication):** Weekly metrics root/template PAT intent documented in `config/template-drift-allowlist.txt` (#6532); `test_weekly_metrics_aggregate_script_is_synced_to_consumers` passes.
- **Dimension 3 (wiring):** Weekly metrics PAT fallback verified on tip; health-68 now uses `fetch-depth: 0` and lease from oldest undelivered change (`health-68-consumer-sync-drift.yml:70-72`, `check_consumer_sync_drift.py`). No new wiring defect beyond [#6437](https://github.com/stranske/Workflows/issues/6437).

### Phase 3 disposal (5 candidates)

| key | claim | outcome |
|---|---|---|
| C1 | Weekly metrics ignores PAT pool for artifact download/tracker post | **Dropped (fixed)** — tip lines 84/296; [#6532](https://github.com/stranske/Workflows/issues/6532) closed via [#6610](https://github.com/stranske/Workflows/pull/6610) |
| C2 | Auto-label workflow still present after #6174 | **Dropped (fixed)** — `agents-auto-label.yml` removed; [#6424](https://github.com/stranske/Workflows/issues/6424) closed |
| C3 | Gate first-error not delivered to consumers | **Dedup** → [#6437](https://github.com/stranske/Workflows/issues/6437) (OPEN) |
| C4 | Gate fails branches missing unreadable-workflow checker from merge base | **Dedup** → [#6589](https://github.com/stranske/Workflows/issues/6589) (OPEN) |
| C5 | Health 68 drift runs conclude `skipped` on Maint 71 continuations | **Dropped** — matches authored `if` + `test_health_68_liveness.py`; measuring runs use fleet concurrency group |

### Issues filed

None. Re-filing [#6532](https://github.com/stranske/Workflows/issues/6532) would duplicate a closed fix; consumer gate backlog tracked in [#6437](https://github.com/stranske/Workflows/issues/6437) / [#6589](https://github.com/stranske/Workflows/issues/6589).

### Orientation

- Shallow tip checkout: single squash commit on `main`.
- `tests/docs/test_product_contract.py`: 4 passed (11 core functions).
- CI read: weekly metrics last failure unchanged; health-40 green on 2026-12-29.

### Ledger / continuity

- Mirror scorecard: this OUT file.
- Unit checkpoint: `artifacts/audits/D-audit-Workflows--2026-12-29T14-44-20Z.CHECKPOINT.md`.

## Not performed: outside this offload's permissions

- Append to `[LOCAL_HOME]/Library/CloudStorage/Dropbox/Learning/Code/Audits/AUDIT_LEDGER.md` and `Code/Audits/Workflows/` — path outside WRITE ONLY; a lane with Dropbox access should record scorecard line + 0 issues filed.
- Append `repo|body-file|url` to `~/.codex/orchestrator/measurement/intake-2026-09-04.log` — not required when no new issues filed and path outside WRITE ONLY.