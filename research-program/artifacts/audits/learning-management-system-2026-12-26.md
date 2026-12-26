Scorecard: 5 work / 2 partial / 0 broken / 0 fabricated / 0 not exercised of 7; journey: passes; surfaces unscored 0; closed-still-broken 0
Forward half: separate review, see forward-status
Phase 3 candidates: 15

Issues filed: 4 — [#946](https://github.com/stranske/learning-management-system/issues/946), [#947](https://github.com/stranske/learning-management-system/issues/947), [#948](https://github.com/stranske/learning-management-system/issues/948), [#949](https://github.com/stranske/learning-management-system/issues/949)

## Run report (Track D refill 2026-12-26)

**Repo:** stranske/learning-management-system @ `6ba14905ec03d18dae91a720562fe48044163928` (+1 Workflows template commit since 2026-11-25 `c13f039`). **Trigger:** scorecard age >30d; agent-ready supply low (3 durable trackers only).

### Phase 0–1 (orient)
- 145 OpenAPI paths (+1 vs Nov 144); 3198 pytest `-m 'not slow' --no-cov` passed; `ci.yml` green on tip.
- Excluded `.github` Workflows sync and `design-system/` from defect search.

### Phase 1.5 (scorecard)
- CF3–CF7 **WORKS** (named pytest probes + varying-input checks).
- CF1 **PARTIAL** — author objects tested; full publish journey not driven E2E.
- CF2 **PARTIAL** — canonical activity flow works; legacy `/learn` still serves draft prompts (#947).
- Re-verified closed #859, #860, #789–#791 on tip.

### Dimensions 1–3 (abbreviated)
- **D1/D3:** Four wiring/UX defects adversarially verified (see Phase 3).
- **D2:** Noted duplicated Learn vs activity attempt handlers (`api.py` vs `attempts.py`); filed issues target behavior divergence, not a standalone consolidation ticket.

### Phase 3 (15 candidates → 4 filed)
| key | disposition |
|---|---|
| C1 daily_item_cap vs review cap | **filed #946** |
| C2 /learn draft prompts | **filed #947** |
| C3 feedback Next review wrong item | **filed #948** |
| C4 UTC due date on feedback | dropped — P2 copy parity; no user-blocking flow |
| C5 partial 0.7 vs 0.6 | dropped — needs product decision on single mapping |
| C6 invalid self-grade silent | **filed #949** |
| C7–C15 | dropped — env edge, duplication-only, disabled review controls (documented), local-dev list endpoints, hint scoping — insufficient confidence or non-actionable this round |

### Filing
- Bodies: `Code/Audits/learning-management-system/2026-12-26-issue-bodies/`.
- Labels: `priority:high` on #946–#948, `priority:normal` on #949.
- **Format guard:** Agents Issue Intake **success** on all four; Format Guard runs showed **success** on #949 intake path; re-check `agents:formatted` on issues if optimizer queued.

### Artifacts
- Scorecard: `Code/Audits/learning-management-system/2026-12-26-SCORECARD.md`
- Surface inventory: `Code/Audits/learning-management-system/2026-12-26-surface-inventory.txt`
- Ledger entry prepended in `Code/Audits/AUDIT_LEDGER.md`
- Intake log: `~/.codex/orchestrator/measurement/intake-2026-09-04.log`

### UX
- TestClient-only; no browser panel this round (line recorded in scorecard file).