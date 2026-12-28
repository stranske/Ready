Scorecard: 4 work / 13 partial / 2 broken / 0 fabricated / 1 not exercised of 20; journey: stops at "interop pin refresh succeeds in reader repositories" (Maint 94 fix delivered 27 Dec; no successful reader run logged yet); surfaces unscored 0; closed-still-broken 2.

Forward half: separate review, see forward-status

Issues filed this unit: 0 (32 issues filed 2026-12-27 remain the active backlog: [#6413](https://github.com/stranske/Workflows/issues/6413)–[#6458](https://github.com/stranske/Workflows/issues/6458))

Phase 3 candidates: 3

## Run report

**Trigger:** Track D refill — `artifacts/audit-refill.md` queued Workflows for scorecard **2 broken / 0 fabricated** (2026-12-27 canonical scorecard).

**Tip:** `afd4f7ab8e10a8062570652ce1afc4389db33493` — `fix(health-71): align sync stale threshold with Maint 68 cadence (#6410)` (2026-12-27). Delta vs 2026-12-27 owner-directed audit tip `2b1e7c3a`: **one commit** (health-71 default `max_age_hours` 108 + `tests/workflows/test_maint_68_cadence.py` lockstep with Maint 68 schedule math).

**Judgment:** Running a full duplicate of the 2026-12-27 dimension sweep would mostly re-file the same 32 issues. This refill **re-probes the scorecard**, **verifies the tip delta**, and **dedups against open issues**. No new adversarially verified defect on `afd4f7ab` that lacks an open tracker.

### Phase 0 — scope

- **In scope:** `.github/`, `scripts/`, `packages/`, `templates/`, `tests/`, fleet CI/orchestration surfaces per dossier.
- **Out of scope:** Dimensions 4–8 (forward unit `D5-forward-Workflows`); mutating GitHub (merge/label/comment); consumer-repo code edits.

### Phase 1 — orient

| Check | Result |
|---|---|
| `pytest --collect-only` | 49218 tests collected |
| `scripts/sync_manifest_compiler.py --manifest .github/sync-manifest.yml` | 250 copy + 63 removal entries |
| `pytest tests/scripts/test_validate_run_contract.py` | 112 passed |
| `pytest tests/scripts/test_gate_detect_output_diff.py::test_host_gate_detect_outputs_match_committed_baseline` | 1 passed |
| `pytest tests/workflows/test_maint_68_cadence.py` | 4 passed (includes health-71 / #6410) |
| `node --test .github/scripts/__tests__/weekly-metrics-artifacts.test.js` | pass |

### Phase 1.5 — scorecard (20 core functions, contract from `Code/Audits/Workflows/2026-12-27-SCORECARD.md`)

| Id | Score | This unit | Notes |
|---|---|---|---|
| 1 manifest | WORKS | local compile | unchanged |
| 2 run envelope | WORKS | pytest matrix | unchanged |
| 3 weekly metrics | **BROKEN** | code + prior production reports | Artifact scan cap `DEFAULT_MAX_SCAN_PAGES` × `DEFAULT_PER_PAGE` = 5×100 in `.github/scripts/weekly_metrics_artifacts.js:7-8`; mis-reports short weeks. Tracked [#6442](https://github.com/stranske/Workflows/issues/6442). |
| 4 template delivery | PARTIAL | gh production (27 Dec wave) | Improved since 27 Dec 20:50 UTC merges; still partial per arrival ledger in prior round |
| 5 Gate | PARTIAL | prior production evidence | [#6425](https://github.com/stranske/Workflows/issues/6425), [#6426](https://github.com/stranske/Workflows/issues/6426), [#6448](https://github.com/stranske/Workflows/issues/6448) |
| 6–8, 9–20 | PARTIAL / WORKS / NOT EXERCISED | inherit 27 Dec probes where not re-run | see canonical `2026-12-27-SCORECARD.md` §2 |

**Broken (headline):**

1. **C3** — weekly agent metrics still BROKEN on tip; [#6442](https://github.com/stranske/Workflows/issues/6442) open.
2. **C10** — Maint 94 pin refresh: template on tip has no `--ready` (`maint-94-interop-refresh-pins.yml` grep clean). Reader repos **Deliverable-Render** and **Manager-Mosaic** last scheduled runs **failed** 2026-12-21 (`unknown flag: --ready`). Fix reached consumers 2026-12-27 ~20:50 UTC per prior audit; **no post-fix success run** in gh history at audit time — next schedule **2026-12-28 08:30 UTC**.

**closed-still-broken 2:** [#6174](https://github.com/stranske/Workflows/issues/6174) (label suggester; repair [#6424](https://github.com/stranske/Workflows/issues/6424)); [#6140](https://github.com/stranske/Workflows/issues/6140) (gate blocker comment delivery; repair [#6437](https://github.com/stranske/Workflows/issues/6437)).

### Phase 2 — dimensions 1–3 (tip scan)

| Dimension | Outcome |
|---|---|
| **1 Code quality** | No new BLOCKER on tip beyond filed set. #6410 change is default constant + tests only (`.github/workflows/health-71-sync-health-check.yml:26-27`, `tests/workflows/test_maint_68_cadence.py`). |
| **2 Duplication** | Not re-mined; 27 Dec consolidation findings filed or report-only. |
| **3 Wiring / correctness** | #6410 wires Health 71 stale threshold to Maint 68 cadence — verified by `test_maint_68_cadence.py`. Prior wiring defects (gate summary doc-only shortcut `.github/scripts/gate_summary.py:383-402`, keepalive scope line refs `.github/scripts/keepalive_loop.js:2247-2251` vs task matcher `:7154-7165`) already have issues [#6425](https://github.com/stranske/Workflows/issues/6425), [#6413](https://github.com/stranske/Workflows/issues/6413). |

### Phase 3 — candidates (N=3)

| Key | Claim | Disposition |
|---|---|---|
| P1 | Health 71 false-stale during 96h Maint 68 gap | **Drop (fixed)** — #6410 on tip; tests green |
| P2 | Weekly report covers only newest ~500 artifacts | **Keep (filed)** — [#6442](https://github.com/stranske/Workflows/issues/6442); do not duplicate |
| P3 | Maint 94 `--ready` in reader workflows | **Drop as new code defect** — fixed on tip; consumer copies lag resolved 27 Dec; track success via [#6098](https://github.com/stranske/Workflows/issues/6098) / Monday run |

### Delivery

- **Issues filed:** none (0).
- **Coverage debt vs 2026-12-24 refill:** `surfaces unscored` remains 0; `not exercised` remains 1 (CF20 portable fence). **Broken count unchanged at 2** until [#6442](https://github.com/stranske/Workflows/issues/6442) merges and Maint 94 succeeds in readers.

### Confidence

- **High** that tip delta introduces no filable defect beyond #6410 (tests + code read).
- **High** that duplicating 27 Dec filings would violate dedup.
- **Medium** on C10 flipping to PARTIAL/WORKS after 2026-12-28 08:30 UTC runs — would change next round headline; not re-scored live here.

## Not performed: outside this offload's permissions

- **Update `Code/Audits/AUDIT_LEDGER.md` / `Code/Audits/Workflows/`** under Dropbox — WRITE ONLY boundary for this unit excludes that tree; ledger entry should be appended by the driver from this OUT.
- **Append `~/.codex/orchestrator/measurement/intake-2026-09-04.log`** — same boundary; no new issues to log.
- **Dimensions 4–8 / `audit_gate.py`** — forward half per owner rule 2026-12-23.
- **Live `workflow_dispatch` on Maint 68 / consumer promotion** — production mutation forbidden.