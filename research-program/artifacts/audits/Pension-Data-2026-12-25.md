Scorecard: 3 work / 0 partial / 0 broken / 0 fabricated / 0 not exercised of 3; journey: passes; surfaces unscored 0; closed-still-broken 0
Forward half: separate review, see forward-status

Issues filed this round: 0

Phase 3 candidates: 7

## Run report — Track D refill — 2026-12-25

**Tip:** `984a6e1a15aea856413568261364f6628ff9159c` (main). **Trigger:** agent-ready supply ≤25% and scorecard age >30d (`audit-refill.md`: 5 open formatted/implementation issues vs last round filed 0; prior scorecard 2026-11-24).

**Git note:** `29aaa8a` (2026-11-24 scorecard SHA) is not an ancestor of current `main`; the live tip is one merge commit (`984a6e1` — Cursor bootstrap for closed #1153) carrying API metric-history path routing, slash plan-ID tests, and related parser/serving fixes.

### Phase 0–1 orientation
- `pytest --collect-only`: 2825 tests; full `pytest -q`: **2768 passed**, 55 skipped, **3 failed** locally (`test_installed_console_script_matches_*`, `test_installed_entry_point_help_exits_zero`, `test_non_editable_wheel_loads_packaged_schemas`) — all require an editable install or `pip wheel` subprocess; **CI `ci.yml` success** on `984a6e1`.
- Open implementation issues: #1160, #1159, #1154, #1150, #1141 (+ durable trackers #542, #343).
- Surface inventory unchanged vs 2026-11-24 (`Pension-Data-2026-12-25-surface-inventory.txt`).

### Phase 1.5 product scorecard
Core functions from `docs/PRODUCT_CONTRACT.md` (F1–F3). Evidence: `Pension-Data-2026-12-25-scorecard-evidence.txt`.

| id | score | varying-input / probe |
|---|---|---|
| F1 | WORKS | Live `one-pdf-pilot` on synthetic vs CalPERS excerpt: `0.784` vs `0.768` funded_ratio |
| F2 | WORKS | `test_metric_history_serves_two_plans_under_one_artifact_root` |
| F3 | WORKS | `test_build_workspace_bundle.py` suite (33 tests) |

Primary journey (PDF pilot → artifact-backed analytics → workspace bundle): **passes**. Interior OpenAPI routes (`POST /api/nl/query`, findings explain/compare) remain unwired (501/503); not contract core functions.

### Phase 2 — dimensions 1–3 (abbreviated)
- **D1 (quality):** No new correctness defect beyond items already on the open backlog (#1154 pypdf pin, #1150 unit scale). NaN confidence path uses `bounded_confidence_or_none` and blocks publish (`src/pension_data/quality/confidence.py:47-50`).
- **D2 (duplication):** No new consolidation candidate rose to filable severity in this pass.
- **D3 (wiring/output):** Artifact-backed API still fail-closed without `PENSION_DATA_QUERY_ARTIFACT_ROOT` (tests in `tests/api/test_app_serving.py`). Confirmed **live regression** for adversarial panel claim in #1159: double-spaced prose sentence yields FY2024 `funded_ratio` **0.77** instead of **0.81** (`pdf_pipeline.py` table-split path); tracked on open #1159, not re-filed. Euro/pound stripping → `usd` tracked on #1160.

### Phase 3 adversarial verification (7 candidates)
| key | disposition | note |
|---|---|---|
| C1 | dup open #1159 | Prose PDF repro on tip: `0.77` for FY2024 |
| C2 | dup open #1160 | €/£ non-printable strip before `detect_currency` |
| C3 | drop fixed | NaN confidence auto-accept (historical fleet class) |
| C4 | drop fixed | #914 fixture-only API — artifact root path verified |
| C5 | drop env | Installed-console PATH failures without `pip install -e .` |
| C6 | drop env | `test_non_editable_wheel_loads_packaged_schemas` local wheel build |
| C7 | dup open #1141 | Foundation identity mismatch without `mismatch_reason` |

Closed-issue reproduction sample: #1031 workspace containment — acceptance tests pass on tip; #1153 slash plan IDs — route tests pass. No `REFUTED` lines (no closed issue reproduction failed while asserting the defect still exists on tip).

### Filing
No candidate met prove-before-file as a **new** non-duplicate AGENT_ISSUE_FORMAT defect; the highest-severity live gap (C1) is already open as #1159. Intake log not appended (zero URLs).

### Confidence
**High** on scorecard (live F1 + named F2/F3 gates). **High** that zero new filings is correct given five open priority issues covering the tip’s known defect surface; **medium** that no additional interior P2 escaped a single-sitting D1–D3 pass.

## Not performed: outside this offload's permissions

- **Update** `[LOCAL_HOME]/Library/CloudStorage/Dropbox/Learning/Code/Audits/AUDIT_LEDGER.md` and `Code/Audits/Pension-Data/<date>-*.md` — write boundary allows only `artifacts/audits/` mirror, not the Dropbox audit root (`audit-storage.md` canonical paths).
- **Append** `~/.codex/orchestrator/measurement/intake-2026-09-04.log` — no issues filed this round (nothing to log).