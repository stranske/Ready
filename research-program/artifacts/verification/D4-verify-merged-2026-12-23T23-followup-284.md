## Why (verified evidence)

Post-merge verification (D4-verify-merged-2026-12-23T23) read the squash diff for stranske/Doc-Lineage#284 (`gh pr diff 284 -R stranske/Doc-Lineage`). The diff updates `tests/vocab/test_legal_clauses.py` with a `copytree` ignore filter for transient files and refreshes gate-summary tests, but does not record Workflows propagation of `gate_summary.py` or Gate success on sync PR #279 as required by #280 task 2.

stranske/Workflows#6014 merged the template fix for #6002 after #284; that fix is outside the #284 squash.

## Tasks

- [ ] After Maint 68 applies Workflows `gate_summary.py` to Doc-Lineage, capture `gh run view <run-id> -R stranske/Doc-Lineage` for sync PR #279 (or successor) showing `python ci / python 3.13`, `python ci / python 3.14`, and `summary` succeeding.
- [ ] Add or update `tests/workflows/test_gate_summary_sync_pr_272.py` only if needed so `test_gate_summary_delivery_seal_failure_when_seal_invalid[seal_job_failed]` guards the synced copy, not only the local pre-sync file.

## Acceptance Criteria

- Named test: `pytest tests/workflows/test_gate_summary_sync_pr_272.py::test_gate_summary_delivery_seal_failure_when_seal_invalid[seal_job_failed] -q` passes on `main` with the synced `/.github/scripts/gate_summary.py` from Workflows#6014.
- Named gate: `summary` and both python matrix jobs green on the live sync PR head; cite the run id in a comment on #280.
- Deliberate-break → revert: revert the Workflows seal-reason guard in `.github/scripts/gate_summary.py` locally → confirm the named test fails → restore.

## Non-Goals

- Do NOT redo the copytree fix already merged in #284.
- Do NOT edit generated sync PR bodies by hand.
- No scaffolding or TODO-only changes; every task is verified by the gates above.

_Surfaced by D4-verify-merged-2026-12-23T23; squash diff evidence on merged PR #284 for #280._