Scorecard: 2 work / 4 partial / 0 broken / 0 fabricated / 0 not exercised of 6; journey: passes (CLI `pa run` + Excel artifact + library sweep witness); surfaces unscored 0; closed-still-broken 0.
Forward half: separate review, see forward-status
Phase 3 candidates: 2

## Run report — Track D refill 2026-12-25

**Repository:** [stranske/Portable-Alpha-Extension-Model](https://github.com/stranske/Portable-Alpha-Extension-Model)  
**Audited tip:** `8b542f4d18ea7028326d9288587203cb398ddd45` (main, CI green 2026-12-25)  
**Trigger:** scorecard 2026-11-24 age > 30d (`artifacts/audit-refill.md`)

### Scope

App code (`pa_core/`, `dashboard/`, `tests/`, `docs/`, `config/`, `examples/`). Synced `.github/` automation treated as upstream unless repo-owned gate. Dimensions 1–3 + scorecard only (D4–D8 deferred per unit brief).

### Scorecard summary

| ID | Score | Evidence |
|----|-------|----------|
| F1 | WORKS | theta_extpa 0.2 vs 0.8 → terminal_AnnReturn 0.0381 vs 0.0443 |
| F2 | WORKS | `test_sweep_theta_endpoints_match_validated_controls` |
| F3 | PARTIAL | Excel via `pa run`; PNG not probed (Plotly 6.x / CI) |
| F4 | PARTIAL | Wizard apptest harness; local pyarrow/numpy env failure not treated as product defect |
| F5 | PARTIAL | Scenario Grid module tests |
| F6 | PARTIAL | Stress Lab flow tests stub presets (#2655) |

Surface inventory unchanged vs 2026-11-24 (15 surfaces). Artifact: `Portable-Alpha-Extension-Model-2026-12-25-surface-inventory.txt`, full scorecard: `Portable-Alpha-Extension-Model-2026-12-25-SCORECARD.md`.

### Phase 3 (adversarial verification)

| Key | Disposition | Claim |
|-----|-------------|-------|
| C1 | filed #2654 | README packaging claims Python 3.12 floor; `pyproject.toml` requires >=3.13 |
| C2 | filed #2655 | Stress Lab tests monkeypatch `apply_stress_preset`; F6 preset sensitivity unverified |

Closed issues re-checked: #2534 regime disclaimer fixed on tip (`pa_core/reporting/disclaimers.py:20-22`, README:87); #2428 `pa run --help` delegates to CLI flags.

### Issues filed (2)

1. https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2654 — README Python floor doc drift  
2. https://github.com/stranske/Portable-Alpha-Extension-Model/issues/2655 — Stress Lab preset test gap  

Format guard: `Agents Issue Format Guard` workflow completed success for #2655 on issue open (2026-12-25). #2654 intake triggered similarly.

### Dimensions 1–3 (concise)

- **D1:** Documentation hygiene — README/Python floor (#2654); no new P0 code defects beyond existing open backlog (#2641–#2645, #2638, #2619).
- **D2:** No new AST-level duplication worth filing; bootstrap PR churn only.
- **D3:** F6 wiring witness gap (#2655); core simulation paths (`run_single`, sweep) respond to inputs as probed.

### Open backlog context (not filed this round — dedup)

Recent agent-bootstrap issues already cover wizard alpha labeling (#2641), silent config keys (#2642), UserGuide sweep docs (#2643), packet diff (#2638), manifest prev-run (#2619), README convert (#2645).

### Continuity artifacts

- Checkpoint: `D-audit-Portable-Alpha-Extension-Model--2026-12-25T01-46-27Z.CHECKPOINT.md`
- Issue bodies: `Portable-Alpha-Extension-Model-2026-12-25-issue-*.md`

## Not performed: outside this offload's permissions

- **Dropbox `Code/Audits/` ledger and repo README update** — canonical path `[LOCAL_HOME]/Library/CloudStorage/Dropbox/Learning/Code/Audits/` is outside the unit WRITE ONLY boundary; scorecard mirror written under `artifacts/audits/` instead. A lane with Dropbox write should append an AUDIT_LEDGER row with the scorecard headline above and links to #2654/#2655.