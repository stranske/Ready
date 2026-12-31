Scorecard: 5 work / 13 partial / 1 broken / 0 fabricated / 1 not exercised of 20; journey: stops at "the template change is merged in every consumer"; surfaces unscored 0; closed-still-broken 0.
Forward half: separate review, see forward-status

Phase 3 candidates: 2

Issues filed: https://github.com/stranske/Workflows/issues/6867 , https://github.com/stranske/Workflows/issues/6868

REFUTED: https://github.com/stranske/Workflows/issues/6174 — `agents-auto-label.yml` and matchers are removed from Workflows and the sync manifest; `tests/workflows/test_auto_label_retired.py` passes on tip `239f12428`.

## Run report (Track D, 2026-12-31)

**Tip:** `239f12428ae542ceb21f6ea02a0c9fba19cf2afd`  
**Trigger:** audit-refill (4 agent-ready open vs threshold 2; prior scorecard 1 broken).  
**Dimensions:** 1–3 and scorecard only (no D4–D8, no `audit_gate.py`).

### Phase 0–1 orient

- `pytest --collect-only`: 50010 tests.
- CI: tip run Maint 82 in progress at start.
- Template drift: `scripts/check_template_drift.py` → 0 unallowlisted drift (14 allowlisted pairs).
- Prior continuity: `Code/Audits/Workflows/2026-12-27-SCORECARD.md` and audit report.

### Phase 1.5 scorecard

- Re-ran manifest compiler and `validate_run_contract.py --self-smoke` on tip (WORKS).
- Weekly metrics: last production run `52237928819` (2026-12-28) failed posting to #2211 on installation rate limit; `#6532` merged 2026-12-29 after that run — function **3** stays **BROKEN** until a successful scheduled run proves the fix.
- Primary journey unchanged: fleet-wide consumer merge of template delivery not re-measured end-to-end this session (carried **PARTIAL**).
- Surface inventory: no new unscored surfaces vs 2026-12-27 (0).

### Dimensions 1–3 (summary)

| Area | Outcome |
|---|---|
| D1 code quality | No new BLOCKER beyond filed items; gate pending/enforce defect confirmed on tip |
| D2 duplication | Template drift script clean at 0 unallowlisted |
| D3 wiring | **Verifier does not consume Gate deliberate-break proof** (filed #6868); gate enforce vs pending mismatch (filed #6867) |

### Phase 3 adversarial verification

| key | disposition | note |
|---|---|---|
| C1 | **kept → #6868** | Gate runs `check_deliberate_break.py`; verifier JS/Python lack deliberate-break ingestion (ripgrep empty) |
| C2 | **kept → #6867** | `gate_summary.py` pending + `Enforce explicit Gate success` fails job; matches run `52982927654` / #6866 |

### Issues filed

1. [#6867](https://github.com/stranske/Workflows/issues/6867) — Gate enforce treats pending summarize as failure after cancel-in-progress.
2. [#6868](https://github.com/stranske/Workflows/issues/6868) — Verifier ignores Gate deliberate-break artifact/log proof.

Format guard: workflow run `52989138537` succeeded for #6868; `agents:formatted` not yet on issues at write time (re-check after guard completes).

### Dedup / not filed

- #6866 (ci-failure auto ticket) overlaps #6867; filed agent-ready #6867 with test gate.
- #6427 (Renovate queue), #6414 (merge push), #6423 (progress review) closed; not re-opened without tip reproduction.
- Edge-case NaN/hardening: deferred per playbook (below core-function gaps).

### Ledger / intake

- Scorecard: `Code/Audits/Workflows/2026-12-31-SCORECARD.md`
- Checkpoint: `artifacts/audits/D-audit-Workflows--2026-12-31T15-13-27Z.CHECKPOINT.md`
- Intake log append: attempted below

## Not performed: outside this offload's permissions

- GitHub issue label edits beyond `gh issue create` (e.g. manual `agents:formatted` if guard lags).
- Dimensions 4–8 and `audit_gate.py` grading (separate `D5-forward-Workflows` unit).