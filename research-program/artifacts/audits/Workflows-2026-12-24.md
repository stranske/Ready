# Audit — stranske/Workflows — 2026-12-24 — tip 33f9a61dc7c1c7a2ed1c24e4cd1641cfc555db74

Scorecard: 5 work / 8 partial / 0 broken / 0 fabricated / 0 not exercised of 13; journey: passes; surfaces unscored 0; closed-still-broken 1.

Issues filed: 1 — https://github.com/stranske/Workflows/issues/6121

Phase 3 candidates: 3

REFUTED: https://github.com/stranske/Workflows/issues/5722 — host `pr-00-gate.yml:740-744` runs `gate_detect_output_diff.py` against the committed baseline; closure delivered the wired check the issue requested.

## Run report

**Trigger:** Track D refill — scorecard debt 3 (1 not exercised + 2 unscored) unchanged since 2026-12-04 per `artifacts/audit-refill.md`.

**Tip:** `33f9a61d` (release 1.56.1). Large delta since 2026-12-04 audit tip `fc930681`; full 2026-12-23 production scorecard on `411f9748` is not in this shallow clone. This round **reduces coverage debt** and scans for post-12/23 defects on the current tip.

### Phase 1 — orient

- Tests: `pytest --collect-only` (full tree; background during orient).
- CI: `main` Gate runs active; issue format guard queued on recent issue events.
- Host Gate detect baseline: `pytest tests/scripts/test_gate_detect_output_diff.py::test_host_gate_detect_outputs_match_committed_baseline` → 1 passed.

### Phase 1.5 — scorecard (C1–C15 from `2026-12-23-product-contract.md`)

| Id | Result | This round probe | Notes |
|---|---|---|---|
| C1 sync compile | WORKS | `sync_manifest_compiler.py` → 258 entries | Matches Dec 23 |
| C2 backplane validator | WORKS | `pytest tests/scripts/test_validate_run_contract.py` → 102 passed | Varying invalid cases via test matrix |
| C4 metrics dashboard | WORKS | `pytest tests/metrics/test_metrics_dashboard.py` → 2 passed | |
| C6 sync delivery | PARTIAL | manifest tests 518 passed | Consumer Maint 94 copies still pre-#6059 on readers (see C14) |
| C7 Gate verdict | WORKS | `node --test detect-changes.test.js`; host detect baseline test green | |
| C8 keepalive | PARTIAL | (production; Dec 23) | No regression probe this round |
| C9 verifier | PARTIAL | (production; Dec 23) | |
| C10 autofix | WORKS | (production; Dec 23) | |
| C11 campaign queue | PARTIAL | (production; Dec 23) | |
| C12 health trackers | PARTIAL | (production; Dec 23) | |
| C13 issue format | PARTIAL | `pytest tests/scripts/test_issue_format.py` → 177 passed | |
| C14 interop pins | PARTIAL | Reader Maint 94 runs **failed** 2026-12-21 (`Manager-Mosaic`, `Deliverable-Render`) with `gh pr create --ready` help text; remote workflow still has `--ready` while template on tip does not | Sync lag after #6059 |
| C15 new consumer | PARTIAL | Ran #6032 reproduction: canary refuses non-canary; missing `sync_test_dependencies.py` / `resolve_mypy_pin.py` in template | #6032 still open |

**Package surfaces (formerly unscored):**

| Package | Result | Evidence |
|---|---|---|
| `app-baseline-kit` | WORKS | `pytest packages/app-baseline-kit/tests` → 19 passed; varying-input: `evaluate_direction`/`normalize_response` outputs differ across inputs |
| `stranske_pdf_extract` | PARTIAL | `pytest packages/stranske_pdf_extract/tests` → 32 passed, 1 skipped; `DESIGN.md` scaffold — zero fleet migration |

**Primary journey:** unchanged — template change → promotion → consumers (Dec 23 production evidence); local manifest + Gate classifier probes green.

**Closed-still-broken:** C14 — interop refresh PRs still fail in reader repos until Maint 68 delivers maint-94 workflow without invalid `gh --ready` flags ([#6023](https://github.com/stranske/Workflows/issues/6023) fixed on tip template 2026-12-23; consumers not yet aligned).

### Phase 2–3 — dimensions (tip scan)

Dec 23 filed 36+ issues ([#6019](https://github.com/stranske/Workflows/issues/6019)–[#6076](https://github.com/stranske/Workflows/issues/6076)). This round disposed **3** Phase 3 candidates:

| Key | Claim | Disposition |
|---|---|---|
| C1 | Consumer template Gate should run `gate_detect_output_diff` in CI | **Drop** — intentional divergence documented in `config/template-drift-allowlist.txt:143` (#5722/#6061) |
| C2 | `pr-verification-evidence-plan.md` still says host Gate omits detect baseline check | **File** [#6121](https://github.com/stranske/Workflows/issues/6121) |
| C3 | Maint 94 `--ready` still broken in Workflows source | **Drop** — fixed on tip; reader copies await sync (ops, not new code defect) |

No additional interior defects verified on tip beyond [#6121](https://github.com/stranske/Workflows/issues/6121).

### Delivery

- Filed [#6121](https://github.com/stranske/Workflows/issues/6121) (P3 doc drift).
- Canonical scorecard mirror intent: coverage debt **3 → 0** (`surfaces unscored 0`, `not exercised 0`; C15 scored PARTIAL via probe).

### Coverage debt verdict

| Metric | 2026-12-23 | 2026-12-24 |
|---|---|---|
| not exercised | 1 (C15) | 0 (C15 → PARTIAL probe) |
| surfaces unscored | 2 (packages) | 0 (packages scored) |
| **Debt total** | **3** | **0** |

## Not performed: outside this offload's permissions

- Dimensions 4–8 direction gate re-grade (`audit_gate.py`, new `DIRECTION.md` for 2026-12-24): Dec 23 second pass already produced `2026-12-23-DIRECTION.md` and UX review; not repeated in this refill unit.
- Live Maint 68 promotion or consumer workflow_dispatch (production mutation).