Scorecard: 2 work / 4 partial / 0 broken / 0 fabricated / 0 not exercised of 6; journey: passes via golden runs, sweep/theta witness tests, and library probes; stops at live `--packet` when Kaleido/Chromium unavailable (exit 1, no PPTX); surfaces unscored 0; closed-still-broken 0
Forward half: separate review, see forward-status
Phase 3 candidates: 2

Issues filed: 0

## Run report — Track D refill 2026-12-26

**Unit:** `D-audit-Portable-Alpha-Extension-Model--2026-12-26T01-53-34Z`  
**Repository:** [stranske/Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model)  
**Audited tip:** `81ed385de347eeb77525739782adb9c805bc4002` (`main`; CI success on this SHA 2026-12-25)  
**Trigger:** scorecard 2026-11-24 age > 30d (`artifacts/audit-refill.md`); interim round 2026-12-25 filed #2664–#2665 on prior tip `5297463`

### Phase 0–1 (orient)

- pytest collect 2505/2509 (4 deselected `live_llm`).
- Tip delta since 2026-12-25: merge commit #2651 closes #2638 and bundles wizard/stress-lab/convert regression tests (~1207 LOC test+fix).
- Surface inventory unchanged (`Portable-Alpha-Extension-Model-2026-12-26-surface-inventory.txt`).
- Golden tutorials: 11/11 pass.

### Phase 1.5 (scorecard)

- Core matrix and evidence: `Portable-Alpha-Extension-Model-2026-12-26-SCORECARD.md`.
- Live F3: isolated `--packet` run prints Kaleido failure and exits **1** (not the pre-#2638 silent success).
- Adversarial #2664 repro: Stress Lab `_read_index_csv` returns `[5, 6]` vs wizard `load_index_returns` `[0.01, -0.02]` on `Date,Other,Monthly_TR` CSV.

### Phases 2–3 (dimensions 1–3 + verification)

| Key | Disposition | Summary |
|-----|-------------|---------|
| C1 | kept (open #2664) | `dashboard/pages/5_Scenario_Grid.py:294-300`, `dashboard/pages/6_Stress_Lab.py:38-46` first numeric column, not `Monthly_TR` |
| C2 | kept (open #2619) | `pa_core/cli.py:1051-1058` loads prior Summary via `cli_args.output` only |

No additional verified defects on tip beyond open backlog. Dimension 1–3 pass did not surface new filable wiring/quality issues outside synced `.github` infra (excluded per scope).

**Dedup:** Did not re-file #2664, #2619, #2662 (adversarial process tracker).

**Closed-issue checks:** #2638, #2641, #2645, #2665, #2534 re-verified on tip (see scorecard table).

### Issues filed

None this round (supply already expanded 2026-12-25; remaining agent-ready: #2664, #2619, #2662).

### Artifacts

- Scorecard: `artifacts/audits/Portable-Alpha-Extension-Model-2026-12-26-SCORECARD.md`
- Surface inventory: `artifacts/audits/Portable-Alpha-Extension-Model-2026-12-26-surface-inventory.txt`
- Checkpoint: `artifacts/audits/D-audit-Portable-Alpha-Extension-Model--2026-12-26T01-53-34Z.CHECKPOINT.md`

## Not performed: outside this offload's permissions

- **Dropbox `Code/Audits/` ledger mirror:** Append scorecard line + tip `81ed385` + “issues filed 0” to `AUDIT_LEDGER.md` and `Code/Audits/Portable-Alpha-Extension-Model/` (write boundary allows `artifacts/audits/` only).
- **`~/.codex/orchestrator/measurement/intake-2026-09-04.log`:** No new issues filed; intake append skipped.