## Why (verified evidence)

`scripts/gate_detect_output_diff.py` compares a candidate Gate workflow detect-job outputs against a baseline and prints invalid step-output references (`scripts/gate_detect_output_diff.py:63-109`). `docs/orchestrator/pr-verification-evidence-plan.md:48` documents that this checker is **not wired into Gate CI** as a required check. On tip `fc930681`, `pr-00-gate.yml` runs `check_gate_diff_quality.py` and `check_deliberate_break.py` in the test-quality job (`.github/workflows/pr-00-gate.yml:730-742`) but has **no step** invoking `gate_detect_output_diff.py` (search under `.github/workflows/` returns no matches). Invalid detect-output wiring can therefore merge until something else breaks.

## Tasks

- [ ] Commit a Workflows-host baseline fixture for detect-job outputs (extend or add beside `tests/fixtures/pr-00-gate-known-green-minimal.yml`) that captures the current `.github/workflows/pr-00-gate.yml` detect outputs including `app_baseline_kit_required`.
- [ ] Extend `scripts/gate_detect_output_diff.py:105-109` so CI can fail on unintended added/removed detect outputs versus that baseline, not only on `invalid_step_output_references`.
- [ ] Add a test-quality job step in `.github/workflows/pr-00-gate.yml` after `Check test quality and secret diff` (`:730-736`) that runs the CLI against `.github/workflows/pr-00-gate.yml` and the committed baseline on every Gate PR.
- [ ] Add or extend `tests/scripts/test_gate_detect_output_diff.py` to lock the strict baseline behavior and document the deliberate-break hook for the new Gate step.

## Acceptance Criteria

- Named test: `test_cli_exits_nonzero_and_reports_invalid_step_output_references` in `tests/scripts/test_gate_detect_output_diff.py` continues to pass, plus a new test asserting strict baseline failure when a detect output key is removed without updating the baseline fixture.
- Deliberate-break → revert: temporarily delete one detect output key from the committed baseline fixture → confirm the new Gate step or strict CLI test FAILS → revert the baseline deletion.

## Non-Goals

- Do NOT rewrite `detect-changes.js` routing logic or change required Gate status check names.
- Do NOT enforce the same baseline on consumer repositories in this change (host Workflows gate only).
- No scaffolding or TODO-only edits; every task must be covered by the named tests above.

_Surfaced by Track D audit 2026-12-04; verified by reading live tip paths and running `gate_detect_output_diff.py` locally._