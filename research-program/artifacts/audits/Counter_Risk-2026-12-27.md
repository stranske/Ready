Scorecard: 6 work / 1 partial / 0 broken / 0 fabricated / 1 not exercised of 8; journey: passes; surfaces unscored 0; closed-still-broken 0.
Forward half: separate review, see forward-status

**Issues filed:** 0 (no new verified defects after dedup against fifteen issues closed 2026-12-20–26).

**Phase 3 candidates:** 7

## Run summary

| Item | Value |
|------|--------|
| Unit | `D-audit-Counter_Risk--2026-12-27T02-08-52Z` (attempt 2) |
| Tip audited | `main` @ `90eb13bd9aa466684fa2194131498b9b5fbf58f7` |
| Trigger | audit-refill: scorecard 2026-11-26 >30d old; agent-ready open count 0 vs last set 1 |
| Prior scorecard | 2026-11-26 @ `83a89871776c5fa7ea4977f87f338445b3331a3d` |

## Phase 0 — scope

- **In scope:** `src/counter_risk/`, `config/`, `tests/`, operator docs; dimensions 1–3 + mandatory scorecard.
- **Out of scope:** `.github/` (Workflows sync), `design-system/`, `node_modules/`, dimensions 4–8 (forward unit).
- **Exclusions:** stranske/Orchestrator moratorium N/A.

## Phase 1 — orient

- 3506 tests collected; 3388 passed on `-m "not slow and not release"` (7 local env failures noted above).
- Tip commit: *Prevent historical workbooks from overwriting another variant’s run artifact* (#1347).

## Phase 1.5 — scorecard

See mirror: `artifacts/audits/Counter_Risk-2026-12-27-SCORECARD.md`.

- Primary journey: fixture-replay run produced full MOSERS/historical/PPTX package under `/tmp/cr-audit-20261227`.
- Varying-input: HHI moves between concentrated and even synthetic portfolios; limit `percent_of_total` batch green.

## Dimensions 1–3 (abbreviated)

| Area | Result |
|------|--------|
| D1 code quality | No new correctness defect verified on tip; euro-format and change_attribution fixes held under targeted tests. |
| D2 duplication | Known coercer/parser overlap documented in-repo; no new consolidation defect isolated this round. |
| D3 wiring/output | Config→pipeline→manifest/fleet path matches dossier; `run.json` still absent by documented contract (not a latent break). Collision guard for historical outputs present at `src/counter_risk/outputs/historical_workbook.py:46-80`. |

## Phase 3 — adversarial disposal

| key | claim | disposition |
|-----|--------|-------------|
| C1 | `run.json` missing breaks backplane contract | **Drop** — `docs/contracts/run-contract-v1.md:16-17` documents no emitter yet; conformance gate skips by design. |
| C2 | `OutputContext.warnings` unused duplicate channel | **Drop** — true at `src/counter_risk/outputs/base.py:22` but warnings flow via shared `list[str]` to manifest; interior maintainer confusion only (#25 deferred 2026 audit). |
| C3 | Local `test_validate_bundle_fails_when_gh_is_missing` failure | **Drop** — env/path confound; not reproduced as product regression on CI-green `main`. |
| C4 | #1370 change_attribution still wrong | **Drop** — reproduction on tip matches expected CPRS-CH notionals (not closed-still-broken). |
| C5 | #1353 euro cells silent | **Drop** — `test_fcm_totals_warn_on_euro_number_format` passes. |
| C6 | #1274 stale audit bullets | **Drop** — `docs/audit/REMAINING_WORK.md` post-banner rows updated; issue closed 2026-12-26. |
| C7 | PyInstaller frozen path resolution | **Drop** — NOT EXERCISED (CF7); cannot verify off macOS. |

## Filing

No new `gh issue create` — all candidates deduped or insufficient for AGENT_ISSUE_FORMAT on tip.

## Deliverables

- OUT (this file)
- Scorecard mirror: `artifacts/audits/Counter_Risk-2026-12-27-SCORECARD.md`
- Checkpoint: `artifacts/audits/D-audit-Counter_Risk--2026-12-27T02-08-52Z.CHECKPOINT.md`

## Not performed: outside this offload's permissions

- Update `~/Library/CloudStorage/Dropbox/Learning/Code/Audits/AUDIT_LEDGER.md` and `Code/Audits/Counter_Risk/` canonical artifacts — write boundary allows only `artifacts/audits/` mirror paths.
- Append `repo|body-file|url` lines to `~/.codex/orchestrator/measurement/intake-2026-09-04.log` — path outside write boundary (no issues filed this round regardless).