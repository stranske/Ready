Scorecard: 5 work / 13 partial / 1 broken / 0 fabricated / 1 not exercised of 20; journey: stops at "the newest fix (#6466) lands in every consumer" (absent in Template, trip-planner, Manager-Database, Counter_Risk; Counter_Risk#1402 open); surfaces unscored 0; closed-still-broken 0
Forward half: separate review, see forward-status
Phase 3 candidates: 7

Issues filed: 3
- [#6683](https://github.com/stranske/Workflows/issues/6683) — `[P2] user_review_report._classify_reply misclassifies false-positive rejections containing fix verbs as code changes` (`bug`, `priority:normal`; local `.github/scripts/issue_format.py` EXIT=0; format guard run `52673893814` `completed/success`, no `needs-human`)
- [#6684](https://github.com/stranske/Workflows/issues/6684) — `[P1] Health 85 CI Time Budget fails/times out 5 straight days leaving 10/18 repos unknown due to evicted cache and 5,303 uncached Gate job fetches` (`bug`, `priority:high`; local `.github/scripts/issue_format.py` EXIT=0; format guard run `52673894778` `completed/success`, no `needs-human`)
- [#6685](https://github.com/stranske/Workflows/issues/6685) — `[P2] Health 71 dead-schedule detector omits timed_out and timeout-cancelled runs, missing daily outages like Health 85` (`bug`, `priority:normal`; local `.github/scripts/issue_format.py` EXIT=0; format guard run `52673896934` `completed/success`, no `needs-human`)

---

## Audit Metadata

- **Repository:** `stranske/Workflows`
- **Audited tip:** `eebea5e2668ab6699b99f0c3d5e5c0e8740a8a63` (`chore(main): release 1.69.0 (#6658)`)
- **Date:** `2026-12-30` (UTC)
- **Scope:** Track D Attempt 2 — Phase 1.5 Product Scorecard (20 core functions + surface inventory reconciliation) and Phase 2 Dimensions 1–3 only (Dimensions 4–8 handled by `D5-forward-Workflows`).
- **Checkout verification:** `303,084` LOC in `scripts/`, `tools/`, `packages/`, `.github/scripts/`; `49,574` Python tests collected; `ruff check . --statistics` clean (`exit 0`); contract/naming/catalog gate `pytest tests/docs/test_product_contract.py tests/workflows/test_workflow_naming.py tests/docs/test_workflow_source_docs.py tests/docs/test_workflow_catalog_consumer_defaults.py -q` passed (`36 passed in 4.79s`); template sync/completeness/drift checks clean (`0` unallowlisted drift); working tree clean (`git status -s` empty).

---

## 20-Core-Function Product Scorecard (`2026-12-30`, tip `eebea5e26`)

| ID | Core Function | Verdict | Varying-Input / Production Evidence |
|---|---|---|---|
| CF1 | Compile sync manifest (`scripts/sync_manifest_compiler.py`) | WORKS | Isolated tree: real manifest `245 copy entries and 67 removals` (`sha256:887550c5ae7a...`); removing 1 workflow -> `244/67` (`sha256:7cc511c4601a...`); duplicate target `exit=1`; bogus top-level key `exit=1`. |
| CF2 | Validate run contract (`scripts/validate_run_contract.py`, `backplane-conformance.yml`) | WORKS | `--self-smoke --registry config/backplane_participants.json --repo stranske/Workflows` PASS; `pytest tests/scripts/test_validate_run_contract.py` (`112 passed`); `health-78-backplane-contract.yml` `52635247750` `completed/success` (Dec 29). |
| CF3 | Weekly metrics & health reports (`agents-weekly-metrics.yml`, `health-*`) | BROKEN | `health-85-ci-time-budget.yml` failed/cancelled 5 straight days (Dec 25–29), leaving 10/18 repos `unknown` (`p50=None`, `GitHub API error 403`) on `ci-time-budget`; `agents-weekly-metrics.yml` (`52237928819`, Dec 28) failed; `health-86-repeated-failure-alert.yml` failing Dec 30 (`#6527`); `health-71` (`52461125998` Dec 29) misses timeout-failed `health-85` (**filed `#6684`, `#6685`**). `health-40-sweep.yml` (`52465579273` Dec 29) succeeded. |
| CF4 | Consumer template delivery (`maint-68`, `maint-71`, `maint-82`) | PARTIAL | `maint-68` (`52663455683`) and `maint-71` (`52666363355`) succeeded Dec 30; 16/17 active consumers have 0 open `sync/workflows-delivery` PRs (`Counter_Risk#1402` open). New fix `#6466` (`publish-gate-blocker` in `templates/consumer-repo/.github/workflows/agents-81-gate-followups.yml:67`, landed `2026-12-30T01:06Z`) is absent in `Template`, `trip-planner`, `Manager-Database`, `Counter_Risk` pending next delivery; `#6453` (`PR #6581`) open. |
| CF5 | Pull request Gate verdict (`pr-00-gate.yml`, `reusable-10-ci-python.yml`) | PARTIAL | Running on open PRs; `#6426` closed Dec 29, while open `#6589` (`PR #6632`) fails Gate on branches lacking `scripts/check_unreadable_workflows.py`, and `#6418`/`#6465` remain open. |
| CF6 | Keepalive loop (`agents-keepalive-loop.yml`, `agents-81`) | PARTIAL | `agents-keepalive-loop.yml` `52671515722` `completed/success` (`2026-12-30T03:30Z`); `#6437`/`#6466` consumer propagation still pending. |
| CF7 | Verifier verdict (`agents-verifier.yml`) | PARTIAL | `agents-verifier.yml` `52667823607` `completed/success` (`2026-12-30T03:03Z`); `#6675` closed Dec 30, `#6665` (`PR #6673`) open. |
| CF8 | Autofix repair (`autofix.yml`, `agents-autofix-loop.yml`) | PARTIAL | `autofix.yml` `52673084806` `completed/success` (`2026-12-30T03:42Z`); open `#6476` (`PR #6593`, missing failure-context logs) and `#6477` (`PR #6596`, formatter contention). |
| CF9 | Issue format validator (`.github/scripts/issue_format.py`, `agents-issue-format-guard.yml`) | PARTIAL | Valid body `exit=0` vs `/dev/null` `exit=1` (`Missing required sections`); live guard `52672376932` `completed/success`; same false-positive wording/section-order caveats noted on Dec 27. |
| CF10 | Reader pin refresh (`maint-94-interop-refresh-pins.yml`) | WORKS | `maint-94-interop-refresh-pins.yml` `52257773647` `completed/success` (Dec 28); `Manager-Mosaic#292` and `Deliverable-Render#274` both open and `clean`, awaiting next scheduled Monday merge cycle. |
| CF11 | Consumer bootstrap (`list_registered_consumer_repos.py`, `maint-83`) | PARTIAL | `list_registered_consumer_repos.py` lists all 17 consumers cleanly; `maint-83-bootstrap-consumer.yml` `52240483926` `completed/success` (Dec 28); missing consumer secret caveats from Dec 27 remain. |
| CF12 | Issue intake (`agents-63-issue-intake.yml`) | WORKS | `agents-63-issue-intake.yml` `52666586324` `completed/success` (`2026-12-30T02:54Z`); continuously opens live `orch/issue-*` and `cursor/issue-*` PRs. |
| CF13 | Protected file guard (`agents-guard.yml`) | PARTIAL | Active on PRs (`52673142730`); `#6559` closed Dec 30 with follow-up `#6681` tracking same-head Guard validation. |
| CF14 | Weekly repo review (`repo_review_*.py`, `scripts/user_review_report.py`) | PARTIAL | Coordinator invokes `scripts/user_review_report.py`, where `_classify_reply` (`439-447`) checks `_FIX_REPLY_RE` before `_WRONG_REPLY_RE`, flipping false-positive/won't-fix rejections into `answered_with_code_change=True` (**filed `#6683`**). |
| CF15 | Dependency & tool updates (`maint-52`, `maint-82`, Renovate) | PARTIAL | `maint-52-sync-dev-versions` (`52523461577`), `maint-52-validate-workflows` (`52673043489`), `maint-82` (`52673076884`) succeeded Dec 29–30; open `#6573` (`PR #6621`) documents Renovate merge gap when Gate is held. |
| CF16 | False-doc detection/repair (`maint-48`, `maint-87`) | PARTIAL | `maint-87-docs-drift-fix-agent.yml` `52253990917` `completed/success` (Dec 28); `maint-48` monthly run `46597070068` (Dec 1). |
| CF17 | Bot comment handling (`agents-bot-comment-handler.yml`) | PARTIAL | `agents-bot-comment-handler.yml` `52673206020` `completed/success` (`2026-12-30T03:43Z`); fallback path from recent merge not yet fully proven across capped reviewers. |
| CF18 | Shared packages & recipes (`packages/`, `recipes/`, `maint-95`) | WORKS | Isolated Python 3.15 venv (`/tmp/wf-pkg-venv`): `pytest packages/app-baseline-kit packages/stranske_pdf_extract -q` (`54 passed`); `run_recipe.py --check` passed on all 3 recipes; live varying execution passed on `recipes/fee-path.json` (`discrepancies: 1`, `"Sources differ"`) and `recipes/returns-path.json`; `maint-95` (`52500161883` Dec 29) succeeded; `#6447` closed Dec 29 with `[golden]` extra in `packages/app-baseline-kit/pyproject.toml`. |
| CF19 | Releases (`maint-60-release.yml`, `maint-61-release-please.yml`) | PARTIAL | `maint-60` (`52670590360`) and `maint-61` (`52670430122`) released `v1.69.0` (`#6658`) on Dec 30; consumers still reference `@main` rather than version tags. |
| CF20 | Closer operation fence (`scripts/closer_*.py`) | NOT EXERCISED | Local closer/budget test run (`tests/scripts/test_closer*.py tests/scripts/test_ci_time_budget.py`: `239 passed in 18.05s`) passes; no live fleet automation invokes it in production. |

---

## Surface Inventory Reconciliation (`K = 0`)

Updated surface inventory written to `[LOCAL_HOME]/.codex/automations/research-program/artifacts/audits/Workflows-2026-12-30-surface-inventory.txt` (`389` active entries: `205` `pycli`, `184` `surface`, reconciled against `397` entries on `2026-12-27-surface-inventory.txt`):

- **Root workflows added (`+1`):** `.github/workflows/health-86-repeated-failure-alert.yml` -> **CF3** (`0` unscored).
- **Root & template workflows removed (`-2`):** `.github/workflows/agents-auto-label.yml` and `templates/consumer-repo/.github/workflows/agents-auto-label.yml` (`#6424` closed Dec 29).
- **`__main__` PyCLIs added (`+5`):** `scripts/check_unreadable_workflows.py` -> **CF5**, `scripts/consumer_sync/describe_sync_failure.py` -> **CF4**, `scripts/maint52_refresh_keepalive_gates.py` -> **CF6/CF15**, `scripts/maint52_wave_verify.py` -> **CF15**, `tools/test_failure_signature.py` -> **CF5/CF8**.
- **`__main__` PyCLIs removed (`-12`):** `.github/scripts/publish_branch_snapshot_pointer.py`, `.github/scripts/restore_branch_snapshots.py`, `scripts/consumer_sync/issue_4427_sync_core_observation.py`, `scripts/consumer_sync/publish_issue_4427_handoff_classification.py`, `scripts/issue_6053_refresh_keepalive_gates.py`, `scripts/issue_6054_refresh_keepalive_gates.py`, `scripts/issue_6056_refresh_keepalive_gates.py`, `scripts/issue_6067_refresh_keepalive_gates.py`, `scripts/langchain/progress_reviewer.py`, `scripts/sync_core_consumer_ruff_finding.py`, `scripts/sync_core_counter_risk_ruff_finding.py`, `scripts/sync_core_trip_planner_backplane_finding.py`.
- **Surfaces unscored (`K`):** `0`.

---

## Dimensions 1–3 Findings & Targeted Test Baseline

### Targeted Validation Runs Executed on Tip `eebea5e26`
- `ruff check . --statistics`: `exit 0` (`RUFF_OK`).
- `pytest tests/docs/test_product_contract.py tests/workflows/test_workflow_naming.py tests/docs/test_workflow_source_docs.py tests/docs/test_workflow_catalog_consumer_defaults.py -q`: `36 passed in 4.79s`.
- `validate_template_sync.py`, `validate_template_completeness.py`, `check_template_drift.py`: clean (`0` unallowlisted drift; 5 synced; 14 allowlisted).
- `pytest tests/scripts/test_user_review_report.py`: `27 passed`.
- `pytest tests/workflows/test_durable_tracker_liveness.py tests/scripts/test_product_user_session.py tests/scripts/test_push_agent_changes.py tests/scripts/test_check_consumer_sync_drift.py tests/scripts/test_check_unreadable_workflows.py`: `305 passed in 51.66s`.
- `pytest tests/scripts/test_aggregate_agent_metrics.py tests/scripts/test_ci_time_budget.py tests/workflows/test_ci_time_budget_workflow.py tests/scripts/consumer_sync/test_describe_sync_failure.py`: `139 passed in 3.91s`.
- `pytest -p no:cov tests/scripts/test_closer*.py tests/scripts/test_ci_time_budget.py`: `239 passed in 18.05s`.
- `pytest -p no:cov tests/scripts/test_ci_time_budget.py tests/workflows/test_ci_time_budget_workflow.py`: `59 passed in 1.74s`.
- `pytest -p no:cov tests/workflows/test_durable_tracker_liveness.py`: `50 passed in 0.47s`.

### Kept Verified Defects (Dimensions 1–3)
1. **C1 [Dim 1 + Dim 3, P2, CF14] — `scripts/user_review_report.py:47-80, 439-447, 488-496` → Filed [#6683](https://github.com/stranske/Workflows/issues/6683):**
   `_classify_reply` checks `_FIX_REPLY_RE.search(reply)` unconditionally before `_WRONG_REPLY_RE.search(reply)`, classifying explicit rejection replies mentioning fix verbs (`"False positive: intended behavior, nothing needs to be changed."`, `"Not a bug; already handled by the guard."`, `"Won't fix - nothing updated."`, `"Disagree, no change needed; existing test already addressed this."`) as `"fix"` / `answered_with_code_change=True`. Verified live via Python reproduction while preserving `test_fixed_reply_mentioning_invalid_is_a_code_change`.
2. **C2 [Dim 3, P1, CF3] — `.github/workflows/health-85-ci-time-budget.yml:20, 29-35, 59-64` & `scripts/ci_time_budget.py:113-120, 193-204, 639-670` → Filed [#6684](https://github.com/stranske/Workflows/issues/6684):**
   `health-85-ci-time-budget.yml` has failed or hit its 60-minute timeout across five consecutive scheduled runs (`51779045011` Dec 25 `cancelled`, `51942226469` Dec 26 `failure`, `52102752435` Dec 27 `cancelled`, `52287003774` Dec 28 `failure`, `52512452341` Dec 29 `cancelled`). Repository Actions cache usage sits at `12,282,625,512` bytes (`90` entries), evicting `ci-budget-jobs-v1-*` (`0` surviving caches). With cold cache, `measure()` fetches `/jobs` sequentially across `5,303` completed 7-day Gate runs across 17 active repos on shared `OWNER_PR_PAT || SERVICE_BOT_PAT`, hitting `403 API rate limit exceeded` and 60-minute timeouts; `ci-time-budget:docs/reports/ci-budget.json` shows `10/18` repos at `status="unknown", p50=None` and all `18` carrying `GitHub API error 403`.
3. **C3 [Dim 1 + Dim 3, P2, CF3] — `scripts/check_durable_tracker_liveness.py:764-809, 869-915` → Filed [#6685](https://github.com/stranske/Workflows/issues/6685):**
   `_fetch_failed_scheduled_runs` queries only `status=failure` and drops any run with `conclusion != "failure"`, missing `timed_out` runs and job-timeout `cancelled` runs (such as `health-85`'s Dec 25, 27, 29 60-minute cancellations). Omitting Dec 25/27/29 leaves only Dec 26 & Dec 28 `failure` runs (`48.0h` apart > `36.0h`), causing `_is_daily_schedule` to return `False` (`threshold_days=8`) and `_evaluate_dead_schedule` to return `None` during a 5-day daily outage.

---

## Phase 3 Adversarial Disposal (`N = 7`)

| Key | Dimension / Surface | Claim | Disposition | Reason |
|---|---|---|---|---|
| C1 | Dim 1+3 / `scripts/user_review_report.py:439-447` | False-positive rejections containing fix verbs misclassified as `"fix"` / `answered_with_code_change=True` | **KEEP → [#6683](https://github.com/stranske/Workflows/issues/6683)** | Live Python repro confirmed 4/4 false-positive cases; zero open/closed duplicate issues. |
| C2 | Dim 3 / `.github/workflows/health-85-ci-time-budget.yml`, `scripts/ci_time_budget.py` | Evicted `actions/cache` + 5,303 uncached sequential `/jobs` fetches cause 5-day 403/60m failure & 10/18 `unknown` repos | **KEEP → [#6684](https://github.com/stranske/Workflows/issues/6684)** | Verified via GitHub Actions runs, cache API (`12.28 GB`, `0` caches), 7d Gate run count (`5,303`), and `ci-budget.json`; zero duplicate issues/PRs. |
| C3 | Dim 1+3 / `scripts/check_durable_tracker_liveness.py:764-809` | `_fetch_failed_scheduled_runs` ignores `timed_out` and timeout-`cancelled` runs, hiding daily timeouts like `health-85` | **KEEP → [#6685](https://github.com/stranske/Workflows/issues/6685)** | Verified `_evaluate_dead_schedule` returns `None` on live `health-85` runs when Dec 25/27/29 timeouts are omitted; zero duplicate issues/PRs. |
| C4 | Dim 1 / `scripts/aggregate_agent_metrics.py:464-470` | `_safe_float` accepts `NaN`/`inf`/`bool` | **DROP** | Interior defensive edge-case hardening with no observed live production failure; deprioritized per playbook. |
| C5 | Env confound / `tests/.github/agents-verifier-context.test.js:7080,7097` | Local `maxBuffer: 128` test failure | **DROP** | Local `/opt/homebrew/bin/python3` emits 170-byte `__editable__.lms-0.1.0.pth` stderr warning; CI `github scripts tests` green (`52671623167`). |
| C6 | Scan false positive / `sparse-checkout` | Per-job sparse-checkout scan flagged 5 workflows | **DROP** | Inspected YAML paths (`package.json`, `../workflows/...`, leading `/`) are valid. |
| C7 | Dedup / `#6437`/`#6466`, `#6447`, `#6527`, `#6589`, `#6453` | Known open issues or recent merges not yet propagated to consumers | **DROP (dedup)** | `#6466` (`publish-gate-blocker`) landed on `main` `2026-12-30T01:06Z` (awaiting consumer sync); `#6447` closed with `[golden]` extra on `main`; `#6527` (`PR #6616`), `#6589` (`PR #6632`), `#6453` (`PR #6581`) already tracked with open PRs. |

---

## Filed Issues & Format Guard Verification

| Issue | URL | Labels | Local `.github/scripts/issue_format.py` | Remote `agents-issue-format-guard.yml` |
|---|---|---|---|---|
| `#6683` | https://github.com/stranske/Workflows/issues/6683 | `bug`, `priority:normal` | `EXIT=0` (0 advisories) | `52673893814` `completed/success` (no `needs-human`) |
| `#6684` | https://github.com/stranske/Workflows/issues/6684 | `bug`, `priority:high` | `EXIT=0` (0 advisories) | `52673894778` `completed/success` (no `needs-human`) |
| `#6685` | https://github.com/stranske/Workflows/issues/6685 | `bug`, `priority:normal` | `EXIT=0` (0 advisories) | `52673896934` `completed/success` (no `needs-human`) |

---

## Not performed: outside this offload's permissions

The following playbook steps modify paths outside this offload's write boundary (`[LOCAL_HOME]/.codex/automations/research-program/artifacts/audits/`, `artifacts/proposals/`, cwd, `./[LOCAL_WORKSPACE]/Workflows` working tree, `$TMPDIR`) or restricted GitHub mutation operations and were therefore not performed:

1. **Record completion and filed URLs in canonical ledger (`[LOCAL_HOME]/Library/CloudStorage/Dropbox/Learning/Code/Audits/AUDIT_LEDGER.md`):**
   A follow-up lane with `Code/Audits` write access should prepend/append a `2026-12-30` completion entry starting with `Scorecard: 5 work / 13 partial / 1 broken / 0 fabricated / 1 not exercised of 20; journey: stops at "the newest fix (#6466) lands in every consumer" (absent in Template, trip-planner, Manager-Database, Counter_Risk; Counter_Risk#1402 open); surfaces unscored 0; closed-still-broken 0` and listing issues `#6683`, `#6684`, `#6685`.
2. **Copy/archive canonical report, scorecard, and inventory under `[LOCAL_HOME]/Library/CloudStorage/Dropbox/Learning/Code/Audits/Workflows/`:**
   Specifically `2026-12-30-AUDIT_REPORT.md` (and `2026-12-30-surface-inventory.txt` from `[LOCAL_HOME]/.codex/automations/research-program/artifacts/audits/Workflows-2026-12-30-surface-inventory.txt`, plus `README.md` update if tracking rounds there).
3. **Append filed URLs to `~/.codex/orchestrator/measurement/intake-2026-09-04.log`:**
   Append the three `repo|body-file|url` lines (e.g., `stranske/Workflows|/tmp/wf-issue-1.md|https://github.com/stranske/Workflows/issues/6683`, and similarly for `#6684` and `#6685`) outside this offload's write boundary.
4. **Update shared research-program checkpoint `[LOCAL_HOME]/.codex/automations/research-program/artifacts/audits/CHECKPOINT.md`:**
   Only unit checkpoint `[LOCAL_HOME]/.codex/automations/research-program/artifacts/audits/D-audit-Workflows--2026-12-30T02-53-11Z.CHECKPOINT.md` was updated; recording into shared `CHECKPOINT.md` is deferred to the driver/owner lane.
5. **Perform GitHub label/comment/issue mutations outside `gh issue create`:**
   Do not edit labels, close issues, or comment on existing GitHub issues/PRs inside this offload.
