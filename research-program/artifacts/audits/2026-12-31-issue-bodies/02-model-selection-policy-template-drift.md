## Why

`.github/sync-manifest.yml:1032-1033` declares `config/model_selection_policy.json` without `source_tree: root` or `template_sync: exact`, whereas `.github/sync-manifest.yml:1027-1029` marks `config/model_registry.json` as `source_tree: root` with `template_sync: exact` and `.github/sync-manifest.yml:1042-1046` marks `docs/MODEL_SELECTION_POLICY.md` as `source_tree: root`. Consequently, `scripts/sync_manifest_compiler.py` resolves `config/model_selection_policy.json` to `templates/consumer-repo/config/model_selection_policy.json` instead of `config/model_selection_policy.json`.

This is a current distribution drift bug: `templates/consumer-repo/config/model_selection_policy.json:33-52` holds the pre-2026-10-18 unretired `approval_stage` (missing `status: "retired"`, `follow-up-required` category overrides, `stable_merge_pass`, `controlled_mutation`, `corpus_growth`, and updated `false_pass_rate_wilson_upper_bound: 0.1` / `false_fail_rate_wilson_upper_bound: 0.2` in `config/model_selection_policy.json:33-121`). Live consumer repositories (`stranske/Template` and `stranske/Manager-Mosaic`) currently contain that stale 80-line template JSON alongside the root-synced `docs/MODEL_SELECTION_POLICY.md:19-28` stating `approval_stage.status` is `retired`. Meanwhile `.github/workflows/health-74-template-drift.yml:5-14` checks `.github/workflows/*.yml` only, so this config drift is never flagged.

## Scope

In scope: `.github/sync-manifest.yml`, `templates/consumer-repo/config/model_selection_policy.json`, `config/model_selection_policy.json`, and `tests/scripts/test_sync_manifest_compiler.py`.

Out of scope: consumer repository PRs created later by Maint 68, `config/llm_slots.json` (`create_only`), and `scripts/consumer_sync/check_template_drift.py` workflow-only comparison rules.

## Non-Goals

- Do NOT alter `approval_stage.status` or numeric quality-gate thresholds inside `config/model_selection_policy.json`.
- Do NOT make `config/model_selection_policy.json` `create_only` in `.github/sync-manifest.yml`.
- Scaffold-only completion does NOT count: `tests/scripts/test_sync_manifest_compiler.py::test_model_policy_config_syncs_root_source_exact` must fail when `templates/consumer-repo/config/model_selection_policy.json` diverges from `config/model_selection_policy.json` or `.github/sync-manifest.yml` resolves to a stale copy, and pass when aligned.

## Tasks

- [ ] Mark `config/model_selection_policy.json` in `.github/sync-manifest.yml` with `source_tree: root` and `template_sync: exact` (matching `config/model_registry.json` at `.github/sync-manifest.yml:1027-1029`), and align `templates/consumer-repo/config/model_selection_policy.json` byte-for-byte with `config/model_selection_policy.json`.
- [ ] Add `test_model_policy_config_syncs_root_source_exact` in `tests/scripts/test_sync_manifest_compiler.py` asserting that compiling `.github/sync-manifest.yml` resolves `config/model_selection_policy.json` to `config/model_selection_policy.json` with identical SHA-256 bytes in `templates/consumer-repo/config/model_selection_policy.json`.

## Acceptance Criteria

- [ ] `python scripts/sync_manifest_compiler.py --manifest .github/sync-manifest.yml --output-json /tmp/plan.json` compiles with exit 0 and `resolved_source` equal to `config/model_selection_policy.json`.
- [ ] `python -m pytest tests/scripts/test_sync_manifest_compiler.py` passes all tests including `tests/scripts/test_sync_manifest_compiler.py::test_model_policy_config_syncs_root_source_exact`.
- [ ] Deliberate break and revert: temporarily remove `source_tree: root` / `template_sync: exact` from `config/model_selection_policy.json` in `.github/sync-manifest.yml` or alter `templates/consumer-repo/config/model_selection_policy.json`, verify `python -m pytest tests/scripts/test_sync_manifest_compiler.py::test_model_policy_config_syncs_root_source_exact` fails, then revert the break and verify it passes.

## Implementation Notes

Verified against `stranske/Workflows` commit `dff83611d069b8104d1c0a9c0c24eeab50e7c1dd`. Running `python scripts/sync_manifest_compiler.py --manifest .github/sync-manifest.yml --output-json /tmp/wf-plan-a.json` currently sets `resolved_source` to `templates/consumer-repo/config/model_selection_policy.json` (`sha256:0cbfc89fcccceb382c1792f73830ab38f5dafa99925bfd416423b11faa4a4834`), matching the stale copy verified on `stranske/Template` and `stranske/Manager-Mosaic`.
