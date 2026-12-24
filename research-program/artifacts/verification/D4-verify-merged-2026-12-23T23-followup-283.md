## Why (verified evidence)

Post-merge verification (D4-verify-merged-2026-12-23T23) read the squash diff for stranske/Doc-Lineage#283 (`gh pr diff 283 -R stranske/Doc-Lineage`). The diff adds tests under `tests/workflows/test_gate_summary_sync_pr_279.py` and `tests/workflows/test_sync_pr_279_live_gate.py` plus a `pyproject.toml` tweak but does not change production code for the failure named in #281 (`python ci / python 3.14` on sync PR #279, evidence run 51282052301).

Issue #281 requires fixing the failure at source, not only adding tests.

## Tasks

- [ ] Identify the production path that caused run 51282052301 job 158413591101 `python ci / python 3.14` to fail on sync PR #279 (transient file / xdist interaction cited in #281) and patch the owning source file or synced test/fixture policy.
- [ ] Extend or adjust `tests/workflows/test_gate_summary_sync_pr_279.py` so the named gate below exercises the same source path the workflow uses.

## Acceptance Criteria

- Named gate: `python ci / python 3.14` succeeds on the regenerated sync PR stranske/Doc-Lineage#279 (or its Maint 68 successor); record `gh run view <run-id> -R stranske/Doc-Lineage` showing that check green.
- Named test: `pytest tests/workflows/test_gate_summary_sync_pr_279.py -q` exits 0 on `main` after the source fix.
- Deliberate-break → revert: reintroduce the pre-fix behavior in the production source → confirm the named pytest module or the python 3.14 CI check fails → revert.

## Non-Goals

- Do NOT hand-edit generated sync PR #279; fix source and let Maint 68 regenerate.
- No scaffolding or TODO-only changes; every task is a concrete edit verified by the gate above.

_Surfaced by D4-verify-merged-2026-12-23T23; squash diff evidence on merged PR #283 for #281._