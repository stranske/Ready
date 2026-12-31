Scorecard: 4 work / 15 partial / 0 broken / 0 fabricated / 1 not exercised of 20; journey: partial — consumer sync PRs drained (0 open across 17 consumers), Maint 94 pin PRs (Manager-Mosaic#292, Deliverable-Render#274) remain open awaiting Monday auto-merge, and #6466 (f94df23f) awaits Thursday 05:00 UTC Maint 68 delivery; surfaces unscored 0; closed-still-broken 0
Forward half: separate review, see forward-status
Phase 3 candidates: 6

Issues filed: 3 — https://github.com/stranske/Workflows/issues/6767, https://github.com/stranske/Workflows/issues/6768, https://github.com/stranske/Workflows/issues/6769

## Run report (Track D refill, 2026-12-31)

**Unit:** `D-audit-Workflows--2026-12-31T03-07-10Z`
**Tip audited:** `dff83611d069b8104d1c0a9c0c24eeab50e7c1dd` (`main`, shallow clone)
**Trigger:** `artifacts/audit-refill.md` queued `stranske/Workflows` against the 2026-12-27 canonical scorecard (`1 broken / 0 fabricated`, `1` not exercised).

### Phase 1 — Orientation

- **Toolchain & cleanliness:** `ruff check .` passed (`All checks passed!` on ruff 0.17.6); `pytest --collect-only -q` collected 49,913 Python tests in 45.54s; working tree clean (`git status --short` empty).
- **Inventory counts:** 112 `.github/workflows/*.yml` (+`health-86-repeated-failure-alert.yml`, -`agents-auto-label.yml` since 2026-12-27), 29 `templates/consumer-repo/.github/workflows/*.yml`, 17 `.github/actions/*`, 217 `scripts/**/*.py`, 96 `.github/scripts/*.js`, 2 `packages/*` (`app-baseline-kit`, `stranske_pdf_extract`).
- **Backlog state:** All 54 issues filed in the 2026-12-27 audit (#6413–#6560) are now **CLOSED** on GitHub. Open agent-ready / backlog issues checked (`#6573`, `#6745`, `#6762`, `#6764`, `#6662`, `#6663`, etc.) for deduplication.
- **Targeted tests:**
  - `tests/docs/test_product_contract.py`, `tests/workflows/test_workflow_naming.py`, `tests/docs/test_workflow_source_docs.py`, `tests/docs/test_workflow_catalog_consumer_defaults.py` → 36 passed.
  - `tests/workflows/test_repeated_failure_alert_issue.py`, `tests/workflows/test_repeated_failure_alert_workflow.py`, `tests/workflows/test_workflow_agents_consolidation.py`, `tests/scripts/test_sync_manifest_compiler.py` → 112 passed.
  - `tests/scripts/test_check_unreadable_workflows.py`, `tests/workflows/test_gate_trigger_contract.py` → 67 passed.
  - `tests/scripts/test_detect_product_edits.py`, `tests/scripts/test_ci_time_budget.py`, `tests/workflows/test_durable_tracker_liveness.py` → 175 passed.
  - `node --test .github/scripts/__tests__/weekly-metrics-artifacts.test.js` → 54 passed; `node --test .github/scripts/__tests__/repeated-failure-alert.test.js` → 10 passed.
  - Local environment note: system Python lacks `rfc3339-validator`/`rfc3986-validator` (`test_validate_run_contract.py`: 117 passed, 124 failed with `RuntimeError: JSON Schema format checker(s) unavailable: date-time`) and `pytest-regressions` (`packages/app-baseline-kit/tests`: 51 passed, 3 fixture setup errors); CI `health-78-backplane-contract.yml` and `pr-00-gate.yml` install these deps and pass on `main`.

### Phase 1.5 — Product Scorecard (20 core functions + surface inventory)

Surface inventory saved at `artifacts/audits/Workflows-2026-12-31-surface-inventory.txt` (`surfaces unscored 0`). New workflow `health-86-repeated-failure-alert.yml` mapped to CF3 (metrics/health alerting). Retired `agents-auto-label.yml` removed (#6424).

| ID | Core Function | Score | Evidence (live probe / production) |
|---|---|---|---|
| 1 | Compile sync manifest (`sync_manifest_compiler.py`) | **WORKS** | Local: `--manifest .github/sync-manifest.yml` → 247 copies, 67 removals, `sha256:962bd3eb...`; `--manifest /dev/null` → exit 1 (`manifest version must be 1`); 54/54 compiler tests pass |
| 2 | Validate run envelope (`validate_run_contract.py`, `health-78`) | **PARTIAL** | CI `health-78` green (`52875426499`, `2026-12-31T01:03Z`). However `tracked-variable/v1` (`--tracked-variables` & consumer ingest) omits calendar-date checks and accepts `"2024-02-30"` / `"2026-04-31"` (exit 0; filed `#6769`) |
| 3 | Read metrics & health reports (`agents-weekly-metrics.yml`, `health-40-sweep.yml`, `health-86`) | **PARTIAL** | **BROKEN → PARTIAL**: `#6442` & `#6532` (`#6610`) fixed 7-day artifact sampling, tracker body update, and PAT fallback on Dec 29 (`weekly-metrics-artifacts.test.js` 54/54 pass; `aggregate_agent_metrics.py` varies output on varied NDJSON inputs; `health-40-sweep` green Dec 29–30 `52695776226`). Awaits Monday `2027-01-04` production run; new `health-86` (`repeated_failure_alert.js`) misroutes Python `Maint 52` failures to Node tests (`#6767`) |
| 4 | Receive & run sync delivery (`maint-68`, `maint-71`, `maint-82`, `health-68`) | **PARTIAL** | 0 open sync PRs across all 17 consumers; `maint-68` (`52663455683`) & `maint-71` (`52726851009`) green Dec 30; `health-68` green after transient Dec 30 `06:25Z` drift alert (`52694457174`). Post-`#6466` (`f94df23f`) `agents-81` template awaits Thu 05:00 UTC wave; `sync-manifest.yml` ships stale `model_selection_policy.json` (`#6768`) |
| 5 | Receive Gate verdict (`pr-00-gate.yml`, `health-44`, `health-85`) | **PARTIAL** | `pr-00-gate` (`52888433443`) & `health-44` (`52891221579`) green; `health-85` cancelled at `2026-12-30T11:38Z` (`52742075292`) before `#6742` merged (`16:04Z`), awaits next scheduled run; open `#6745` tracks deliberate-break edge cases |
| 6 | Keepalive loop (`agents-keepalive-loop.yml`, `agents-keepalive-sweep.yml`) | **PARTIAL** | `agents-keepalive-sweep` (`52886596579`) & `agents-keepalive-loop` (`52889476459`) green on Dec 31; post-`#6554`/`#6555`/`#6556`/`#6475` fleet budget rate not re-measured |
| 7 | Verifier verdict (`agents-verifier.yml`, `reusable-agents-verifier.yml`) | **PARTIAL** | Label-triggered runs green (`52877120685`, `52875539553`); post-`#6673` fleet-wide refusal/truncation rate not re-measured |
| 8 | Autofix repair (`autofix.yml`, `agents-autofix-loop.yml`) | **PARTIAL** | `agents-autofix-loop` (`52889476479`) & `autofix` (`52891222237`) green; post-`#6476`/`#6477`/`#6557` commit rate not re-measured |
| 9 | Check issue against agent format (`issue_format.py`, `agents-issue-format-guard.yml`) | **WORKS** | Local: `/dev/null` → exit 1 (`Missing required sections`); valid body → exit 0; `agents-issue-format-guard` green on `#6767`–`#6769` |
| 10 | Receive interop pin updates (`maint-94-interop-refresh-pins.yml`) | **PARTIAL** | `maint-94` (`52257773647`, Dec 28) succeeded; `Manager-Mosaic#292` and `Deliverable-Render#274` are OPEN and `CLEAN`, awaiting Monday `2027-01-04` auto-merge |
| 11 | Add a new consumer (`maint-83-bootstrap-consumer.yml`, `list_registered_consumer_repos.py`) | **PARTIAL** | `list_registered_consumer_repos.py` outputs all 17 consumers; `maint-83` (`52240483926`, Dec 28) green; new repo onboarding not re-executed |
| 12 | Label issue → agent PR (`agents-63-issue-intake.yml`) | **WORKS** | `agents-63` green (`52877739572`); `agents-auto-label.yml` retired (`#6424`); recent issues `#6745`, `#6754`, `#6756`, `#6762` produced PRs `#6747`, `#6755`, `#6757`, `#6765` |
| 13 | Protected file guard (`agents-guard.yml`, `agents-guard-fork-status.yml`) | **PARTIAL** | `agents-guard` (`52891228684`) & fork publisher (`52891381018`) green; `#6559` closed Dec 30; structural bypass gaps noted Dec 27 not re-tested |
| 14 | Weekly repo review (`repo_review_coordinator.py`, `product_user_session.py`) | **WORKS** | Active issue stream (`#6662`–`#6764`); `#6436`, `#6501`–`#6504`, `#6526` closed |
| 15 | Dependency & tool updates (`maint-52`, Renovate, `pr-46`) | **PARTIAL** | `maint-52` (`52719492804`) & `pr-46` (`52889476423`) green; open `#6573` (`PR #6621` open) on held Renovate PRs |
| 16 | Docs drift repair (`maint-48`, `maint-87`) | **PARTIAL** | `maint-87` (`52253990917`, Dec 28) green; `test_workflow_source_docs.py` & `test_workflow_catalog_consumer_defaults.py` 36/36 pass; post-fix consumer filing not re-observed |
| 17 | Bot comment handler (`agents-bot-comment-handler.yml`) | **PARTIAL** | Latest runs (`52891221921`, `52889476371`) green; consumer fallback behavior not re-measured |
| 18 | Shared packages & recipes (`app-baseline-kit`, `stranske_pdf_extract`, `maint-95`) | **PARTIAL** | `maint-95` (`52729957415`, Dec 30) green; `stranske_pdf_extract` tests pass (`51 passed` with `baseline_kit` unit tests; 3 regression fixture errors locally without `pytest-regressions`); `stranske_pdf_extract` still scaffolded |
| 19 | Releases (`maint-60`, `maint-61`) | **PARTIAL** | `maint-60` (`52879566215`, `1.70.11`) & `maint-61` (`52891153008`, PR `#6766`) green; consumers still pin `@main`/commits |
| 20 | Portable operation fence (`scripts/closer_*.py`) | **NOT EXERCISED** | Scripts present on tip; no live workflow or production caller loads them |

**Closed-issue re-checks:** `#6424` verified fixed (`agents-auto-label.yml` deleted); `#6437` verified fixed on `main` via `#6466` (`templates/consumer-repo/.github/workflows/agents-81-gate-followups.yml` awaits Thu 05:00 UTC `maint-68` delivery, not closed-still-broken in source); `#6442` & `#6532` verified fixed on `main` (await Monday run); `#6560` fixed 6 format schemas while `tracked-variable/v1` calendar-date gap remains (`#6769`).

### Phase 2 & Phase 3 — Dimensions 1–3 & Adversarial Verification

Disposed **6** candidate findings against `dff83611d069b8104d1c0a9c0c24eeab50e7c1dd`:

| Key | Dimension | Claim | Outcome | Evidence |
|---|---|---|---|---|
| **C1** | D3 (Wiring) | `health-86` (`repeated_failure_alert.js:14-19,100-112`) directs `Maint 52 Sync Dev Versions` (Python `scripts/sync_dev_dependencies.py`) failures to `.github/scripts/__tests__/` and `node --test` instead of `tests/scripts/` and `pytest` | **Filed `#6767` (P2)** | `.github/workflows/maint-52-sync-dev-versions.yml:82,313-333` runs Python only; `composeIssueBody` hardcodes JS test gate |
| **C2** | D2/D3 (Drift) | `.github/sync-manifest.yml:1032` omits `source_tree: root` / `template_sync: exact` on `config/model_selection_policy.json`, distributing stale pre-2026-10-18 `templates/consumer-repo/config/model_selection_policy.json` contradicting root-synced `docs/MODEL_SELECTION_POLICY.md` | **Filed `#6768` (P2)** | Live `sync_manifest_compiler.py` resolves `templates/consumer-repo/config/model_selection_policy.json`; `stranske/Template` & `stranske/Manager-Mosaic` hold stale 80-line copy (`has_retired=False`) |
| **C3** | D3 (Contract) | `tracked-variable/v1` omits `"format": "date"` in `tracked-variable-v1.schema.json:103-112` and `_validate_iso_calendar_date_field` in `validate_run_contract.py:381-401,1079-1080`, accepting `"2024-02-30"` / `"2026-04-31"` despite `docs/contracts/tracked-variable-v1.md:82-83` | **Filed `#6769` (P3)** | Live `--tracked-variables` exited `0` (`conform to schema`) for `"as_of": "2024-02-30"` & `"period_end": "2026-04-31"` |
| C4 | D1/D2 | `config/alerting-thresholds.json` (`2025-01-01`) has zero code/test references (`docs/agent-automation.md:217` only) | **Dropped** | Inert legacy config from closed `#977`; no active broken flow |
| C5 | Closed re-check | Consumer repos (`Template`, `trip-planner`, `Manager-Mosaic`, `Pension-Data`) still hold 200,720-byte `agents-81-gate-followups.yml` after `#6437` closed | **Dropped** | `#6466` (`f94df23f`) merged after Dec 30 `maint-68` (`c6f564c2`); fixed in `main`, awaiting scheduled Thu 05:00 UTC wave |
| C6 | Closed re-check | `agents-weekly-metrics.yml` last run `52237928819` failed (`2026-12-28`) and `#2211` still shows old body | **Dropped** | `#6442` & `#6532` (`#6610`) merged Dec 29 after last Monday run; fixed in `main`, awaiting Monday `2027-01-04` run |

### Format Guard Verification

All three filed issues passed `.github/scripts/issue_format.py` locally with zero advisories before creation, and passed GitHub `Agents Issue Format Guard` on open:
- https://github.com/stranske/Workflows/issues/6767 (`priority:normal`) — run `52892541655` (`success`)
- https://github.com/stranske/Workflows/issues/6768 (`priority:normal`) — run `52892545205` (`success`)
- https://github.com/stranske/Workflows/issues/6769 (`priority:low`) — run `52892549488` (`success`)

## Not performed: outside this offload's permissions

- Update `[LOCAL_HOME]/Library/CloudStorage/Dropbox/Learning/Code/Audits/AUDIT_LEDGER.md` and `[LOCAL_HOME]/Library/CloudStorage/Dropbox/Learning/Code/Audits/Workflows/` (`2026-12-31-SCORECARD.md` / `README.md`) — path is outside the WRITE ONLY boundary. A lane with Dropbox access should record the scorecard headline above, the 3 filed issues (#6767–#6769), and copy `artifacts/audits/Workflows-2026-12-31-SCORECARD.md`.
- Append filed URLs to `~/.codex/orchestrator/measurement/intake-2026-09-04.log` — path is outside the WRITE ONLY boundary. Exact lines for a lane to append:
  - `stranske/Workflows|artifacts/audits/2026-12-31-issue-bodies/01-health86-maint52-test-target.md|https://github.com/stranske/Workflows/issues/6767`
  - `stranske/Workflows|artifacts/audits/2026-12-31-issue-bodies/02-model-selection-policy-template-drift.md|https://github.com/stranske/Workflows/issues/6768`
  - `stranske/Workflows|artifacts/audits/2026-12-31-issue-bodies/03-tracked-variable-calendar-dates.md|https://github.com/stranske/Workflows/issues/6769`
- Dimensions 4 to 8 (`audit_gate.py`, `DIRECTION.md`) — separated into `D5-forward-Workflows` per Track D instructions (`Forward half: separate review, see forward-status`).
