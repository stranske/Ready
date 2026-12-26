Scorecard: 8 work / 0 partial / 0 broken / 0 fabricated / 0 not exercised of 8; journey: passes; surfaces unscored 0; closed-still-broken 0.
Forward half: separate review, see forward-status
Phase 3 candidates: 1

Issues filed: 0 (no verified new defects on tip `4110d39`; agent-ready open backlog unchanged aside from trackers #1/#10 and paused items).

## Run summary

| Field | Value |
| --- | --- |
| Repo | stranske/Deliverable-Render |
| Tip | `4110d39d4938875d747677284e481e4c017602e9` (`main`) |
| Prior scorecard | 2026-11-25 @ `4b8cf9758580ca85b9ff3cc37a614dc1c7e848a6` (31d stale → refill) |
| Auditor | Track D unit `D-audit-Deliverable-Render--2026-12-26T01-53-31Z` |
| CI | Latest `CI` success on push `51801217659` (2026-12-25) |

## Phase 1 — Orient

- App LOC: ~3664 Python lines under `src/`; ~10552 under `tests/`.
- `ruff check src tests`: clean.
- `pytest --collect-only`: 661 tests (up from 426 at prior scorecard).
- Local `pytest --no-cov`: 660 passed, 1 xfailed (Workflows sync deliberate-break harness), ~98s.
- Open agent-formatted defect queue: only #257 (adversarial follow-up on merged #256), plus trackers #1/#10 and dependency PR tracker #221.

## Phase 1.5 — Product scorecard

Re-exercised CF1–CF7 on communication-synthesis fixtures with varying-input HTML diff (mention text tracks store edits). Primary journey validate → HTML hub + PPTX + DOCX completes without error.

**CF8 (new since 2026-11-25):** metrics interoperability path via `python -m deliverable_render.cli.render_metrics` on pinned `trend-metrics-real-documents` fixtures; stderr reports missing PDFs under `/frtib` (expected) while HTML contains 31.03% / 13.41% / 5.70% statistics with page links. Join contract tests `test_committed_store_renders_a_link_to_each_source_page` (J3) and `test_real_document_metrics_link_every_return_page` (M1R) pass.

Closed-issue reproductions on core paths: #155 console PATH (fixed — stale `PATH` integration test passes); #238 byte-hash refusal (`test_source_file_with_other_bytes_is_refused` passes).

## Dimensions 1–3 (abbreviated)

| Dim | Outcome |
| --- | --- |
| 1 Quality | Ruff clean; full suite green except known xfail; no new logic defects in `src/deliverable_render/` |
| 2 Duplication | No actionable root-vs-template or AST-hotspot drift vs prior round |
| 3 Wiring | Validator→renderer seams aligned; metric_facts hash gate and unit canonicalization enforced; `scripts/check_docs_drift.py` reports 0 drift |

## Phase 3 — Adversarial verification

| key | claim | disposition |
| --- | --- | --- |
| C1 | `render-metrics` should be registered in `pyproject.toml` `[project.scripts]` like the other four CLIs | **DROP** — #222 delivered `render_metrics.py` with tests calling `main()` directly; no README/console contract promises fifth script; module entry is exercised and join-tested; filing would be polish not a broken core function |

## Dedup / refutation

- No open issue claims refuted on live tip.
- No `REFUTED:` lines required.

## Issues filed

None this round.

## Artifacts

- Canonical scorecard: `Code/Audits/Deliverable-Render/2026-12-26-SCORECARD.md`
- Checkpoint: `artifacts/audits/D-audit-Deliverable-Render--2026-12-26T01-53-31Z.CHECKPOINT.md`
- Surface inventory note: four setuptools console scripts + `render_metrics` module CLI (CF8)

## Environment

Python 3.14.3 venv at `/tmp/dr-audit-venv-20261226`. Evidence outputs under `/tmp/dr-scorecard-20261226/`. No `docs/PRODUCT_CONTRACT.md` in repo (README + prior audit contract draft in Code/Audits remain authoritative).