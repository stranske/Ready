Scorecard: 9 work / 0 partial / 0 broken / 0 fabricated / 0 not exercised of 9; journey: passes; surfaces unscored 0; closed-still-broken 0
Forward half: separate review, see forward-status
Phase 3 candidates: 8

Issues filed: 2 — https://github.com/stranske/Fine-Art-Archive/issues/962, https://github.com/stranske/Fine-Art-Archive/issues/963

## Run report — Track D refill, tip `39ac4461003bc625987af8befb437ca45d32a0fb`

**Trigger:** scorecard **2026-11-25** was 31d old; open agent-ready issues **0/1** filed set (`artifacts/audit-refill.md`).

**Delta since 2026-11-25:** one application commit (`#961`) delivering **C9** preference comparisons (three OpenAPI routes). `docs/PRODUCT_CONTRACT.md` now lists **C1–C9** (was C1–C5 in the prior headline). OpenAPI inventory **52** paths (+3). **#903** (phantom `scripts/` names in guides) fixed and closed.

**Phase 1 — orient:** 2750 tests collected; CI keepalive/PR-health green on `main`. Repo map unchanged (library under `src/fine_art_archive/`, ~74 `scripts/`, synced `.github/` excluded from defect scope).

**Phase 1.5 — scorecard:** Rebuilt `manifest.csv` for `staging_sidecars` (`FAA_WORKS_DIR`); exercised C1–C9 via focused pytest batch (**231 passed**, 99s). Primary journey passes on isolated data. Three new routes scored under **C9**; `surfaces unscored 0`.

**Phases 2–3 (dimensions 1–3 only):** Interior sweep (wiring, docs, OpenAPI export, closed-issue dedup). Adversarial verification disposed **8** candidates (see below). No `closed-still-broken`. No `REFUTED:` lines (no open-issue claim disproved on tip).

### Verified findings filed

| Issue | Summary |
|---|---|
| [#962](https://github.com/stranske/Fine-Art-Archive/issues/962) | `[P2]` **Duplicate OpenAPI `operationId`** for GET and POST on `/works/{work_path:path}` (`main.py:3305-3312`) — both export as `reject_invalid_nested_work_path_works__work_path__post`. |
| [#963](https://github.com/stranske/Fine-Art-Archive/issues/963) | `[P3]` **`docs/NEXT_PHASE_PLAN.md:47`** cites missing `companion_app_design.md`. |

Issue bodies on disk: `unitdirs/D-audit-Fine-Art-Archive--2026-12-26T01-53-37Z/issue-*.md`. Intake log appended. Ledger: `Code/Audits/AUDIT_LEDGER.md` + `Fine-Art-Archive/2026-12-26-SCORECARD.md`.

**Format guard:** Agents Issue Intake succeeded for #962 (runs `51888747255`, `51888747806`) and #963 (runs `51888750833`, `51888752043`).

### Phase 3 disposition (8 candidates)

| Key | Claim | Disposition |
|---|---|---|
| C1 | OpenAPI duplicate `operationId` on nested `/works` guard | **Filed #962** |
| C2 | `companion_app_design.md` missing while referenced | **Filed #963** |
| C3 | Phantom acquisition scripts in AGENTS/CLAUDE | **Drop** — fixed #903 |
| C4 | `ratings_summary` ignores quality/fit axes | **Drop** — `store.py:817-841` includes quality/fit distributions |
| C5 | `source_quality` module inert in acquisition | **Drop** — `acquisition_flow.py:235-236` loads YAML |
| C6 | `tests/fixtures/backplane/` absent | **Drop** — fixtures present; `test_validate_run_contract_self_smoke.py` passes |
| C7 | `healthz.archive_works` ignores `FAA_WORKS_DIR` | **Drop** — intentional split (`ART_WORKS_ROOT` canonical masters vs sidecar tree) |
| C8 | `field_provenance.prior_value` unset on misresolved QID clear | **Drop** — documented `unverifiable` path (`misresolved_work_qid.py:185-196`), not a regression |

### Confidence

- **High** on scorecard headline (C1–C9 probes green on isolated fixture; inventory diff accounted for).
- **High** on #962 (reproduced via `app.openapi()` duplicate-id set).
- **High** on #963 (path citation + missing file).
- **Medium** that no additional P1/P2 defects remain — full 2750-test + coverage gate run not executed this round; dimensions 4–8 not graded here.

## Not performed: outside this offload's permissions

- GitHub issue labels/comments beyond `gh issue create` + priority labels (no `agents:auto-pilot` dispatch).
- `Code/Audits` mirror beyond Dropbox paths allowed by owner workspace (ledger/scorecard/inventory written under `~/Library/CloudStorage/Dropbox/Learning/Code/Audits/`).
- `audit_gate.py` / dimensions 4–8 (`D5-forward-Fine-Art-Archive`).