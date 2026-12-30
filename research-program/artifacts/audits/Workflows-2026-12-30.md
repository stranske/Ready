Scorecard: 5 work / 13 partial / 1 broken / 0 fabricated / 1 not exercised of 20; journey: stops at "the newest template fix (#6466 publish-gate-blocker) lands in every consumer" (absent in Template, trip-planner, Manager-Database, Counter_Risk awaiting next Maint 68 delivery); surfaces unscored 0; closed-still-broken 1
Forward half: separate review, see forward-status
Phase 3 candidates: 7

Issues filed: 1
- [#6738](https://github.com/stranske/Workflows/issues/6738) — `[P1] Health 85 CI Time Budget still times out at 60 min after #6684/#6709, discarding all run_summaries` (`bug`, `priority:high`; closed-still-broken `#6684` PR `#6690`/`#6700`, `#6709` PR `#6712`; local `.github/scripts/issue_format.py` `EXIT=0`, `0` advisories; remote guard runs `52778383933` `cancelled` by same-second `opened`+`labeled` concurrency contention / `52778383685` & `52778383312` `skipped`, no `needs-human` label)

---

## Audit Metadata

- **Repository:** `stranske/Workflows`
- **Audited tip:** `63c45e96abd08a037f32d81350e50817495202f9` (`chore(main): release 1.70.6 (#6731)`)
- **Date:** `2026-12-30` (UTC; unit `D-audit-Workflows--2026-12-30T15-04-06Z`, superseding earlier `2026-12-30T03:50Z` pass on `eebea5e26`)
- **Scope:** Track D refill — Phase 1.5 Product Scorecard (20 core functions + surface inventory reconciliation) and Phase 2 Dimensions 1–3 only (Dimensions 4–8 handled by `D5-forward-Workflows`).
- **Checkout verification:** `git status -s` clean; `ruff check . --statistics` clean (`exit 0`); contract/naming/catalog gate `pytest -p no:cov tests/docs/test_product_contract.py tests/workflows/test_workflow_naming.py tests/docs/test_workflow_source_docs.py tests/docs/test_workflow_catalog_consumer_defaults.py -q` passed (`36 passed in 9.19s`); `validate_template_completeness.py` & `check_template_drift.py` clean (`5` in sync, `14` allowlisted drift, `0` unallowlisted drift; `validate_template_sync.py` flagged only an untracked `.pyc` under `templates/consumer-repo/scripts/__pycache__/check_docs_drift.cpython-312.pyc`).

---

## 20-Core-Function Product Scorecard (`2026-12-30`, tip `63c45e96a`)

| ID | Core Function | Verdict | Varying-Input / Production Evidence |
|---|---|---|---|
| CF1 | Compile sync manifest (`scripts/sync_manifest_compiler.py`) | WORKS | Real manifest compiled `247` entries and `67` removals (`sha256:ae56b03ef`); isolated copy removing `list-llm-models.yml` changed plan digest (`sha256:244d787af`); duplicate target `exit=1` (`duplicate effective target '.github/workflows/pr-00-gate.yml'`); bogus top-level key `exit=1` (`unsupported top-level sections ['bogus_key']`). |
| CF2 | Validate run contract (`scripts/validate_run_contract.py`, `health-78`) | WORKS | Isolated venv (`/tmp/wf-pkg-venv`): `--self-smoke --registry config/backplane_participants.json --repo stranske/Workflows` passed all 14 Draft202012 schemas and 6 conform/reject fixtures; `health-78-backplane-contract.yml` `52635247750` `completed/success`. |
| CF3 | Weekly metrics & health reports (`agents-weekly-metrics.yml`, `health-*`) | BROKEN | `health-85-ci-time-budget.yml` run `52742075292` (Dec 30 `11:38:18Z`..`12:39:02Z`, AFTER `#6690` & `#6712` merged) STILL `cancelled` at `timeout-minutes: 60`, leaving `0` surviving `ci-budget-jobs` caches (`10.59 GB` active caches) and `ci-time-budget:docs/reports/ci-budget.json` frozen at `2026-12-28T11:41:10+00:00` (`summaries=0`, `10/18` repos `status="unknown"` / `p50=None`) — **closed as fixed, still broken (`#6684`/`#6709`), filed `#6738`**. `agents-weekly-metrics.yml` Dec 28 (`52237928819`) failed on `github.token` 403 prior to Dec 29 `#6532`/`#6610` fix (next scheduled run Monday). `health-40-sweep.yml` (`52695776226`), `health-71` (`52691411692`), and `health-86` (`52727229555`) succeeded Dec 30; `#6685` verified fixed on `63c45e96a`. |
| CF4 | Consumer template delivery (`maint-68`, `maint-71`, `maint-82`) | PARTIAL | `0` open `sync/workflows-delivery` PRs across all 17 registered consumers; `maint-68` (`52663455683`), `maint-71` (`52726851009`), `maint-82` (`52776000436`), and `health-68` (`52703922746` Dec 30 `07:33Z`) succeeded. However, `#6466` (`publish-gate-blocker` in `templates/consumer-repo/.github/workflows/agents-81-gate-followups.yml`) is still absent in `Template`, `trip-planner`, `Manager-Database`, and `Counter_Risk` pending the next Maint 68 delivery, and `#6453` (`PR #6581`) remains open. |
| CF5 | Pull request Gate verdict (`pr-00-gate.yml`, `reusable-10-ci-python.yml`) | PARTIAL | `pr-00-gate.yml` `52773608008` `completed/success` (`14:48Z`); `#6465` closed (`#6691`). Open `#6589` (`PR #6632`) and open `#6729` (`PR #6733`, Gate failure on `cursor/issue-6719` PR `#6722`) remain open. |
| CF6 | Keepalive loop (`agents-keepalive-loop.yml`, `agents-81`) | PARTIAL | `agents-keepalive-loop.yml` `52773376586` `completed/success` (`14:46Z`); `node --test .github/scripts/__tests__/keepalive-loop.test.js` (`358 passed, 0 failed`). Open `#6735` documents `autoReconcileTasks` un-repaired in Workflows vs `Orchestrator#2250`, and consumer `#6437`/`#6466` sync is pending. |
| CF7 | Verifier verdict (`agents-verifier.yml`) | PARTIAL | `agents-verifier.yml` `52770567066` `completed/success` (`14:30Z`); `#6715` fixed (`PR #6717`). `tools/check_model_pins.py` reports `1 stale of 77 pins` (`claude-sonnet-5-5 -> claude-sonnet-5-6` in `config/model_registry.json:selections[1].model_id`), pending Maint 89 corpus trial (`#6662`, `#2905`). |
| CF8 | Autofix repair (`autofix.yml`, `agents-autofix-loop.yml`) | PARTIAL | `autofix.yml` `52776951387` `completed/success` (`15:06Z`); `#6708` fixed (`PR #6711`). Open `#6477` and post-merge evidence `#6696` remain. |
| CF9 | Issue format validator (`.github/scripts/issue_format.py`, `agents-issue-format-guard.yml`) | PARTIAL | Valid body `exit=0` (`0` advisories on `#6738` draft) vs `/dev/null` `exit=1`; variant ordering/subjective-word checks passed `exit=0`. On `#6738` creation, `agents-issue-format-guard.yml` `52778383933` was `cancelled` by concurrency contention alongside skipped `labeled` runs `52778383685`/`52778383312`. |
| CF10 | Reader pin refresh (`maint-94-interop-refresh-pins.yml`) | WORKS | `maint-94-interop-refresh-pins.yml` `52257773647` `completed/success`; `Manager-Mosaic#292` and `Deliverable-Render#274` both open and `CLEAN` awaiting scheduled Monday merge. |
| CF11 | Consumer bootstrap (`list_registered_consumer_repos.py`, `maint-83`) | PARTIAL | `list_registered_consumer_repos.py` outputs all 17 registered consumers; `maint-83-bootstrap-consumer.yml` `52240483926` `completed/success`; missing consumer secret caveats from Dec 27 remain. |
| CF12 | Issue intake (`agents-63-issue-intake.yml`) | WORKS | `agents-63-issue-intake.yml` `52773434071` `completed/success` (`14:47Z`), opening live PRs (`#6733`, `#6737`). |
| CF13 | Protected file guard (`agents-guard.yml`) | PARTIAL | `agents-guard.yml` `52776727818` `completed/success` (`15:05Z`); `#6681` post-delivery evidence remains open. |
| CF14 | Weekly repo review (`repo_review_*.py`, `scripts/user_review_report.py`) | PARTIAL | `#6683` (`PR #6689`) verified fixed on `63c45e96a`: `_classify_reply` returns `'wrong'` for 4/4 false-positive rejection replies and `'fix'` for `'Fixed the bug in foo.py'`; next weekly review post-fix not yet run. |
| CF15 | Dependency & tool updates (`maint-52`, `maint-82`, Renovate) | PARTIAL | `maint-52-validate-workflows.yml` (`52776842278`) and `maint-82` (`52776000436`) succeeded Dec 30; open `#6573` (`PR #6621`) documents Renovate merge gap when Gate is held. |
| CF16 | False-doc detection/repair (`maint-48`, `maint-87`) | PARTIAL | `maint-87-docs-drift-fix-agent.yml` `52253990917` `completed/success` (Dec 28); consumer repair step pending arrival/weekly run. |
| CF17 | Bot comment handling (`agents-bot-comment-handler.yml`) | PARTIAL | `agents-bot-comment-handler.yml` `52776711373` `completed/success` (`15:05Z`); capped-reviewer fallback awaiting live observation. |
| CF18 | Shared packages & recipes (`packages/`, `recipes/`, `maint-95`) | WORKS | Isolated venv `/tmp/wf-pkg-venv`: `pytest -q packages/app-baseline-kit packages/stranske_pdf_extract` (`54 passed in 0.74s`); `run_recipe.py --check` passed on all 3 recipes; live `run_recipe.py recipes/fee-path.json` passed (`status: passed` against `stranske/Doc-Lineage`), and varied broken recipe id failed (`rc=2`); `maint-95` `52729957415` `completed/success`. |
| CF19 | Releases (`maint-60-release.yml`, `maint-61-release-please.yml`) | PARTIAL | `maint-60` (`52770986552`) and `maint-61` (`52776842236`) succeeded releasing `v1.70.6` (`#6731`); consumers still reference `@main`. |
| CF20 | Closer operation fence (`scripts/closer_*.py`) | NOT EXERCISED | `pytest -p no:cov tests/scripts/test_closer*.py -q` (`182 passed in 18.32s`) and `closer_core_package.py --help` pass locally; no live fleet caller invokes it in production. |

---

## Surface Inventory Reconciliation (`K = 0`)

Updated `[LOCAL_HOME]/.codex/automations/research-program/artifacts/audits/Workflows-2026-12-30-surface-inventory.txt` (`395` entries: `211` `pycli`, `184` `surface`) reconciled against the prior `2026-12-30T03:50Z` baseline (`389` entries):
- **`__main__` PyCLIs added (`+6`):**
  - `scripts/check_gate_changed_tests_shallow.py` -> **CF5** (wired in `.github/workflows/pr-00-gate.yml:763`)
  - `scripts/verifier/classify_collector_required_channels.py` -> **CF7** (wired in `.github/workflows/reusable-agents-verifier.yml:481` and `.github/scripts/agents_verifier_context.js:213`)
  - `tools/apply_verifier_corpus_registry_promotion.py` -> **CF7**
  - `tools/dispatch_verifier_corpus_trial.py` -> **CF7**
  - `tools/verifier_corpus_fetch_run.py` -> **CF7**
  - `tools/verifier_corpus_trial_status.py` -> **CF7**
- **Workflows added/removed:** `0` since `2026-12-30T03:50Z` (`184` root/template/action/script/package surfaces).
- **Surfaces unscored (`K`):** `0`.

---

## Dimensions 1–3 Findings & Targeted Validation Baseline

### Targeted Validation Runs Executed on Tip `63c45e96a`
- `ruff check . --statistics`: `exit 0`.
- `pytest -p no:cov tests/docs/test_product_contract.py tests/workflows/test_workflow_naming.py tests/docs/test_workflow_source_docs.py tests/docs/test_workflow_catalog_consumer_defaults.py -q`: `36 passed in 9.19s`.
- `pytest -p no:cov tests/scripts/test_ci_time_budget.py tests/workflows/test_ci_time_budget_workflow.py tests/scripts/test_user_review_report.py tests/workflows/test_durable_tracker_liveness.py -q`: `160 passed in 3.22s`.
- `pytest -p no:cov tests/scripts/test_check_gate_changed_tests_shallow.py tests/scripts/test_classify_collector_required_channels.py tests/tools/test_apply_verifier_corpus_registry_promotion.py tests/tools/test_dispatch_verifier_corpus_trial.py tests/tools/test_verifier_corpus_fetch_run.py tests/tools/test_verifier_corpus_trial_status.py tests/tools/test_check_model_pins.py -q`: `119 passed in 10.89s`.
- `pytest -p no:cov tests/workflows/test_health_46_codex_auth_alert.py tests/workflows/test_health_68_liveness.py tests/scripts/test_check_consumer_sync_drift.py tests/workflows/test_pr46_promotion_marker.py -q`: `265 passed, 2 skipped in 14.11s` (`test_health_68_liveness.py:269` skipped w/o `GH_TOKEN`; `test_pr46_promotion_marker.py:143` skipped on shallow clone commit).
- `pytest -p no:cov tests/scripts/test_aggregate_agent_metrics.py tests/scripts/test_user_review_report.py tests/workflows/test_durable_tracker_liveness.py -q`: `161 passed in 1.49s`.
- `pytest -p no:cov tests/scripts/test_closer*.py -q`: `182 passed in 18.32s`.
- `node --test .github/scripts/__tests__/keepalive-loop.test.js`: `358 passed, 0 failed`.
- `node --test .github/scripts/__tests__/weekly-metrics*.test.js`: `57 passed, 0 failed`.

### Kept Verified Defects (Dimensions 1–3)
1. **C1 [Dim 3, P1, CF3, Closed-Still-Broken `#6684`/`#6709`] — `.github/workflows/health-85-ci-time-budget.yml:20, 43-48` & `scripts/ci_time_budget.py:579-646, 1027-1053` → Filed [#6738](https://github.com/stranske/Workflows/issues/6738):**
   After `#6684` (`PR #6690`, `06:18:40Z`, closer repair `PR #6700`, `13:50:06Z` quote-style-only) and `#6709` (`PR #6712`, `10:16:08Z`) closed, scheduled run `52742075292` (`2026-12-30T11:38:18Z`..`12:39:02Z`) STILL cancelled at `timeout-minutes: 60`. With `0` surviving `ci-budget-jobs` caches (`10.59 GB` active caches) and `0` `run_summaries` in `ci-time-budget:docs/reports/ci-budget.json`, `run()` iterates sequentially across all 18 repos before calling `publish()` once at `scripts/ci_time_budget.py:1053`, and `measure()` (`579-646`) fetches `/jobs` sequentially with no wall-clock backfill budget or concurrency. Whenever quota > `CHECKPOINT_QUOTA_RESERVE` (250), sequential HTTP calls exceed 60 minutes, killing step 6 before `publish()`, discarding 100% of `run_summaries`, leaving `ci-time-budget:docs/reports/ci-budget.json` frozen at `2026-12-28T11:41:10+00:00` (`10/18` repos `unknown`, `summaries=0`), writing `0` bytes to `ci-time-budget.txt`, and skipping `health85_followup`.

---

## Phase 3 Adversarial Disposal (`N = 7`)

| Key | Dimension / Surface | Claim | Disposition | Reason |
|---|---|---|---|---|
| C1 | Dim 3 / `.github/workflows/health-85-ci-time-budget.yml`, `scripts/ci_time_budget.py:579-646, 1027-1053` | Closed `#6684`/`#6709` still broken: `52742075292` timed out at 60m before `publish()`, losing all `run_summaries` | **KEEP → [#6738](https://github.com/stranske/Workflows/issues/6738)** | Confirmed on live run `52742075292`, `ci-time-budget` branch JSON (`measured_at=2026-12-28`, `summaries=0`, `10/18` `unknown`), cache API (`0` caches), and `#6700` quote-only diff; zero open duplicate issues/PRs. |
| C2 | Dim 1+3 / `scripts/check_unreadable_workflows.py:48` | `pulls/{pr}/files?per_page=100` uses non-paginating `_get_json` | **DROP** | GitHub sorts `/pulls/{pr}/files` lexicographically so `.github/workflows/` appears first unless >100 `.github/` files precede a workflow; no live failure observed. |
| C3 | Dim 3 / `tools/verifier_corpus_fetch_run.py:311-315` | `--via-api` leaves `--repo` empty if `GITHUB_REPOSITORY` is unset | **DROP** | Runbook (`tools/dispatch_verifier_corpus_trial.py:404`) explicitly restricts that invocation to `# Actions / CI without gh login` where `GITHUB_REPOSITORY` is set. |
| C4 | Dim 2 / `config/alerting-thresholds.json`, `docs/agent-automation.md:217` | `alerting-thresholds.json` has 0 code refs (`scripts/metrics_alerting.py` absent) | **DROP** | Low-value dead-config/doc cleanup with no production break. |
| C5 | Env confound / `templates/consumer-repo/scripts/__pycache__` | Local `validate_template_sync.py` flagged untracked `check_docs_drift.cpython-312.pyc` | **DROP** | Local `.pyc` cache file only; `git status -s` clean and remote CI template checks green. |
| C6 | Dedup / Open issues | `#6729` (Gate PR `#6722`/`#6733`), `#6735` (`autoReconcileTasks`), `#6589`, `#6573`, `#6453`, `#6662`/`#2905` (`claude-sonnet-5-6` corpus trial) | **DROP (dedup)** | All already tracked by open issues/PRs on `stranske/Workflows`. |
| C7 | Closed-reverified / `#6683`, `#6685`, `#6532` | Closed `2026-12-29`/`2026-12-30` issues re-tested on `63c45e96a` | **DROP (verified fixed)** | `#6683` (`_classify_reply` 4/4 -> `'wrong'`), `#6685` (`_evaluate_dead_schedule` 5/5 daily failures -> dead), and `#6532` (`PR #6610` PAT fallback in `agents-weekly-metrics.yml`) verified fixed on tip. |

---

## Not performed: outside this offload's permissions

The following playbook steps modify paths outside this offload's write boundary (`[LOCAL_HOME]/.codex/automations/research-program/artifacts/audits/`, `artifacts/proposals/`, cwd, `./[LOCAL_WORKSPACE]/Workflows` working tree, `$TMPDIR`) or restricted GitHub mutation operations and were therefore not performed:

1. **Record completion and filed URL in canonical ledger (`[LOCAL_HOME]/Library/CloudStorage/Dropbox/Learning/Code/Audits/AUDIT_LEDGER.md`):**
   A follow-up lane with `Code/Audits` write access should add a `2026-12-30` completion entry starting with `Scorecard: 5 work / 13 partial / 1 broken / 0 fabricated / 1 not exercised of 20; journey: stops at "the newest template fix (#6466 publish-gate-blocker) lands in every consumer" (absent in Template, trip-planner, Manager-Database, Counter_Risk awaiting next Maint 68 delivery); surfaces unscored 0; closed-still-broken 1` and citing `#6738`.
2. **Write canonical scorecard, report, and inventory under `[LOCAL_HOME]/Library/CloudStorage/Dropbox/Learning/Code/Audits/Workflows/`:**
   Update `2026-12-30-SCORECARD.md`, `2026-12-30-AUDIT_REPORT.md`, `2026-12-30-surface-inventory.txt` (from `[LOCAL_HOME]/.codex/automations/research-program/artifacts/audits/Workflows-2026-12-30-surface-inventory.txt`), and `README.md`.
3. **Append filed URL to `~/.codex/orchestrator/measurement/intake-2026-09-04.log`:**
   Append `stranske/Workflows|/tmp/wf-issue-health85-timeout.md|https://github.com/stranske/Workflows/issues/6738`.
4. **Update shared research-program checkpoint (`[LOCAL_HOME]/.codex/automations/research-program/artifacts/audits/CHECKPOINT.md`):**
   Only unit checkpoint `[LOCAL_HOME]/.codex/automations/research-program/artifacts/audits/D-audit-Workflows--2026-12-30T15-04-06Z.CHECKPOINT.md` was written; shared `CHECKPOINT.md` update is left to the driver lane.
5. **Perform GitHub label/comment/issue mutations outside `gh issue create`:**
   Did not edit labels, close issues, or comment on existing GitHub issues/PRs.
