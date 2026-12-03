# D4 verify merged — 2026-12-03T01

**Window:** merged since `2026-12-01T14:00:21Z` (36h) · **Fleet:** `SUPPORTED_REPOS` minus `Orchestrator` · **Cap:** 9/20 (all eligible PRs with linked issues verified; window exhausted) · **Offload:** read-only `gh`; no follow-up issues filed (orchestrator offload rule).

**Scope filter:** skipped ~57 merges with no closing/tracked issue (`chore: sync workflow templates`, `deps: sync`, Renovate, template-sync) and local-request Workflows ops PRs (e.g. #5632, #5652) that do not reference a numbered implementation issue.

**Method:** squash diff (`gh pr diff`), acceptance criteria from `gh issue view`; no issue in this batch carried a `Reproduction:` block (re-run not required).

| Repo | PR | Issue | Verdict | Unmet criteria | Follow-up filed |
|------|-----|-------|---------|----------------|-----------------|
| Manager-Database | [#1988](https://github.com/stranske/Manager-Database/pull/1988) | [#1987](https://github.com/stranske/Manager-Database/issues/1987) | VERIFIED | Disposable Postgres parity pytest not re-run here; deliberate-break only documented in PR body, not in squash diff | no (offload) |
| Workflows | [#5635](https://github.com/stranske/Workflows/pull/5635) | [#4784](https://github.com/stranske/Workflows/issues/4784) | VERIFIED | Durable tracker update only — no product gate | no (offload) |
| Workflows | [#5640](https://github.com/stranske/Workflows/pull/5640) | [#5639](https://github.com/stranske/Workflows/issues/5639) | VERIFIED | `pytest` gates not executed locally; deliberate-break transcript in PR body only | no (offload) |
| Doc-Lineage | [#232](https://github.com/stranske/Doc-Lineage/pull/232) | [#231](https://github.com/stranske/Doc-Lineage/issues/231) | PARTIAL | At merge, `emit_reference_run` registered artifacts before serializing `run.json` and `test_run_record_conforms` did not assert manifest path/hash inventory for the run envelope (repaired in #234) | no (offload) |
| Deliverable-Render | [#189](https://github.com/stranske/Deliverable-Render/pull/189) | [#188](https://github.com/stranske/Deliverable-Render/issues/188) | VERIFIED | Five named store tests present in diff; pytest/AppTest not run locally | no (offload) |
| Inv-Man-Intake | [#1137](https://github.com/stranske/Inv-Man-Intake/pull/1137) | [#1136](https://github.com/stranske/Inv-Man-Intake/issues/1136) | VERIFIED | `fact_file.py`, manifest wiring, and named `tests/emit/test_fact_file.py` gates in diff | no (offload) |
| Doc-Lineage | [#234](https://github.com/stranske/Doc-Lineage/pull/234) | [#231](https://github.com/stranske/Doc-Lineage/issues/231) | VERIFIED | Registers `run.json` in `manifest.json` with envelope kind; extends `test_run_record_conforms` for full bundle inventory | no (offload) |
| Manager-Mosaic | [#201](https://github.com/stranske/Manager-Mosaic/pull/201) | [#200](https://github.com/stranske/Manager-Mosaic/issues/200) | VERIFIED | `mosaic-import` CLI, importer, render-store output, and acceptance-named tests in diff | no (offload) |
| Manager-Mosaic | [#204](https://github.com/stranske/Manager-Mosaic/pull/204) | [#203](https://github.com/stranske/Manager-Mosaic/issues/203) | VERIFIED | Upstream pinned fixtures, `tests/test_join_reference_runs.py`, `interop/joins.json`; refresh script in diff | no (offload) |

## Notes

- **Belt ledger rule:** No ledger-only merges in this batch (bootstrap agent markdown on MDB #1988 is ancillary; primary diff is migration `028` + `schema.sql` + parity tests).
- **Window coverage:** Only nine non-chore merges in the 36h window closed or explicitly tracked an implementation issue. Remaining merges were sync/deps chores or documentation/ops PRs without issue numbers — correctly skipped, not a failed run.
- **Doc-Lineage chain:** #232 delivered the reference-run feature and fleet `facts.json`; #234 is the closer repair for manifest/run envelope registration on #231. Treat #232 as PARTIAL at its merge commit, #234 as VERIFIED for the repair slice.
- **Confidence:** High on fleet fact-join chain (Workflows #5640, Doc-Lineage #232/#234, Inv-Man-Intake #1137, Deliverable-Render #189, Manager-Mosaic #201/#204) where production modules and named negative tests appear in squash diffs; medium on Manager-Database #1988 Postgres-only gates and on deliberate-break evidence living only in PR narratives.
- **Rate limit:** No secondary rate limit encountered.

**Next run:** fresh 36h window; ledger in `D4-verify-merged-2026-12-03T01.CHECKPOINT.md` is complete for this window.