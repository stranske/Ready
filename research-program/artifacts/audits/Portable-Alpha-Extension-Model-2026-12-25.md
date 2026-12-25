Scorecard: 2 work / 4 partial / 0 broken / 0 fabricated / 0 not exercised of 6; journey: passes via `run_single` theta and `alpha_shares` sweep probes; stops at first-run `pa run --packet` (no PPTX, exit 0; open #2638); surfaces unscored 0; closed-still-broken 0
Forward half: separate review, see forward-status
Phase 3 candidates: 2

Issues filed: 2 (#2664, #2665)

## Run report — Track D refill 2026-12-25

**Unit:** `D-audit-Portable-Alpha-Extension-Model--2026-12-25T13-50-11Z`  
**Repository:** [stranske/Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model)  
**Audited tip:** `529746399730e4c52bbdc1c1cb7b57c843c7ab79` (`main`; CI workflow success on this SHA 2026-12-25)  
**Trigger:** scorecard 2026-11-24 age > 30d (`artifacts/audit-refill.md`)

### Phase 0–1 (orient)

- pytest collect 2473/2477 (4 deselected `live_llm`).
- Python product LOC ~229k (whole-tree `*.py` incl. tests/tools).
- Prior scorecard 2026-11-24 at `690cefd3`; tip advanced through bootstrap/doc fixes (#2654, #2655 closed).

### Phase 1.5 (scorecard)

- F1/F2 live probes on `examples/scenarios/my_first_scenario.yml` and `active_extension_diminishing_returns.yml` with varying inputs (see `Portable-Alpha-Extension-Model-2026-12-25-SCORECARD.md`).
- Golden tutorials: 11/11 pass.
- F6 preset sensitivity: `tests/test_stress_lab.py::test_stress_lab_preset_changes_displayed_metrics` passes (addresses closed #2655).
- Surface inventory: `Portable-Alpha-Extension-Model-2026-12-25-surface-inventory.txt` (unchanged user surfaces).

### Phases 2–3 (dimensions 1–3 + verification)

| Key | Disposition | Summary |
|-----|-------------|---------|
| C1 | filed #2664 | Stress Lab / Scenario Grid index upload uses first numeric column, not `Monthly_TR` |
| C2 | filed #2665 | Stress Lab constraint sidebar ignores session `sleeve_max_*` from wizard |

**Dedup:** Open backlog already tracks wizard mode/alpha (#2641), packet first-run (#2638), manifest prev-run (#2619), README convert (#2645). Not re-filed.

**Closed-issue checks:** #2534 regime disclaimer fixed (`pa_core/reporting/disclaimers.py:20-22`); #2654 README Python 3.13 floor fixed; #2655 preset test landed.

**Re-verified open defects on tip:** #2641 reproduction (`get_default_config(CAPITAL)` → `AnalysisMode.RETURNS`); #2638 first-run `--packet` ambiguous-array diff, exit 0; #2645 `python pa_core/pa.py convert` still fails relative import.

### Issues filed

1. https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2664 — dashboard index CSV column selection (F5/F6 upload path)
2. https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2665 — Stress Lab constraint limits vs session config

Intake log: appended two `repo|body-file|url` lines to `~/.codex/orchestrator/measurement/intake-2026-09-04.log`.

### Agent-ready backlog

Open issues (excl. trackers): #2664, #2665, #2662, #2645, #2641, #2638, #2619 — recent filings expand agent-ready supply after refill trigger (5 open at queue time per `audit-refill.md`).

### Artifacts

- Scorecard: `artifacts/audits/Portable-Alpha-Extension-Model-2026-12-25-SCORECARD.md`
- Issue bodies: `artifacts/audits/Portable-Alpha-Extension-Model-2026-12-25-issue-*.md`
- Checkpoint: `artifacts/audits/D-audit-Portable-Alpha-Extension-Model--2026-12-25T13-50-11Z.CHECKPOINT.md`

## Not performed: outside this offload's permissions

- **Dropbox `Code/Audits/` ledger mirror:** Brief asks for `AUDIT_LEDGER.md` and `Code/Audits/Portable-Alpha-Extension-Model/` updates; write boundary for this unit allows only `artifacts/audits/` (OUT, checkpoint, unit artifacts). A lane with Dropbox write access should append:  
  `Scorecard: 2 work / 4 partial / 0 broken / 0 fabricated / 0 not exercised of 6; … — tip 5297463; filed #2664 #2665; unit D-audit-Portable-Alpha-Extension-Model--2026-12-25T13-50-11Z.`