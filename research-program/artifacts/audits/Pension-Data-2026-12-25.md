Scorecard: 3 work / 0 partial / 0 broken / 0 fabricated / 0 not exercised of 3; journey: passes; surfaces unscored 0; closed-still-broken 0.
Forward half: separate review, see forward-status

Issues filed this round: 0.

Phase 3 candidates: 4

REFUTED: https://github.com/stranske/Pension-Data/issues/1164 — narrative currency regression tests pass on tip `868e734` after #1165 merge (`tests/normalize/test_numeric_parsing.py`, `tests/extract/funded/test_funded_actuarial_metrics.py` euro narrative cases).

## Run report — Track D refill — 2026-12-25

**Tip:** `868e7346433eec2035ca2dcede0c1b3ea0889d79` (main, `Gemini bootstrap for #1164 (#1165)`). **Trigger:** scorecard age >30d and agent-ready supply ≤25% (`audit-refill.md`: 4 open formatted issues excluding durable trackers; last round filed 0).

### Phase 0–1 orientation
- Scope: application code per dossier; exclude vendored `.github` automation bodies except CI signal.
- `pytest --collect-only`: **2837** tests (vs 2621 at 2026-11-24).
- Tip delta since 2026-11-24 scorecard (`29aaa8a`): single commit `868e734` with large application/test delta (currency parsing, interop CLI, orchestration tests, web service-worker tests, evidence-object emission).
- Open `priority:*` issues: #1159, #1154, #1150, #1141 (+ #1159 adversarial verification). Durable trackers #542, #343 excluded.

### Phase 1.5 product scorecard
Core functions from `docs/PRODUCT_CONTRACT.md` (F1–F3). Evidence: `Pension-Data-2026-12-25-scorecard-evidence.txt`.

| id | score | varying-input |
|---|---|---|
| F1 | WORKS | SYN-PLAN-A **0.784** vs CA-PERS-B **0.768** `funded_ratio` via `uv run one-pdf-pilot` with `--effective-date 2024-06-30` |
| F2 | WORKS | `test_metric_history_serves_two_plans_under_one_artifact_root` + related API/web batch (34 passed) |
| F3 | WORKS | `tests/web/test_build_workspace_bundle.py` in same batch |

Primary journey (PDF pilot → artifact-backed analytics → workspace bundle): **passes**.

**Surface inventory:** `Pension-Data-2026-12-25-surface-inventory.txt`. OpenAPI **7 paths unchanged** vs 2026-11-24. **New CLI** `python -m pension_data.interop.resolve_report` scored as **interior WORKS** (`tests/interop/test_resolve_report.py`, 6 passed). Interior LLM POST routes remain gated (501).

### Phase 2 dimensions 1–3
See unit artifact `unitdirs/D-audit-Pension-Data--2026-12-25T13-50-13Z/2026-12-25-01-dimensions-1-3.md`. No adversarially verified novel code defect beyond the open backlog.

### Phase 3 adversarial verification (4 candidates)
| key | claim | disposition |
|---|---|---|
| C1 | F1 probe in PRODUCT_CONTRACT omits required `effective_date` | **Dropped** — runtime requires field (`one_pdf_pilot.py:170-176`); operator runbook documents it; not a product broken state |
| C2 | Double-spaced prose stores wrong-year funded ratio (#1156 panel) | **Dedup** — open verification #1159; minimal PDF did not complete full pilot (missing actuarial metrics); left to #1159 |
| C3 | Narrative currency overrides USD metrics (#1163/#1164) | **Dropped fixed** — REFUTED line above |
| C4 | New interop CLI unscored | **Scored interior WORKS** — see scorecard evidence |

Closed-issue reproduction samples: #960 parser validation — `test_negative_aal_blocks_publication` passes; #914 API fixtures — F2 artifact test passes; #1164 — REFUTED.

### Filing
No candidate met prove-before-file with a non-duplicate, AGENT_ISSUE_FORMAT-ready defect on this tip given the active P1 backlog.

### Confidence
**High** on scorecard (live F1 + named F2/F3 tests, CI green on tip). **High** that zero new filings is correct this round; tip churn landed fixes for #1164/#960-class issues while #1159/#1154/#1150/#1141 remain open.

## Not performed: outside this offload's permissions

- **Update** `[LOCAL_HOME]/Library/CloudStorage/Dropbox/Learning/Code/Audits/AUDIT_LEDGER.md` and `Code/Audits/Pension-Data/2026-12-25-SCORECARD.md` — write boundary allows only `artifacts/audits/` under the research program, not the Dropbox `Code/Audits` tree. Mirror scorecard headline and evidence paths above; ledger row should cite this OUT path and tip `868e734`.
- **Append** `~/.codex/orchestrator/measurement/intake-2026-09-04.log` — no issues filed (zero `repo|body-file|url` rows).