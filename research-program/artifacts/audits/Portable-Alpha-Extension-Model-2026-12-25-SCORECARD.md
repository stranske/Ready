# Scorecard — stranske/Portable-Alpha-Extension-Model — 2026-12-25 — tip 529746399730e4c52bbdc1c1cb7b57c843c7ab79

Scorecard: 2 work / 4 partial / 0 broken / 0 fabricated / 0 not exercised of 6; journey: passes via `run_single` theta and `alpha_shares` sweep probes; stops at first-run `pa run --packet` (no PPTX, exit 0; open #2638); surfaces unscored 0; closed-still-broken 0.

## Core function matrix

| id | score | exercise |
|----|-------|----------|
| F1 | WORKS | `theta_extpa` 0.2 vs 0.8 → ExternalPA terminal_AnnReturn 0.04659 vs 0.04504 |
| F2 | WORKS | `active_extension_diminishing_returns.yml` sweep 187 pts; max ExternalPA 0.03867 vs 0.07849 after capital shift |
| F3 | PARTIAL | `tests/test_export_backend.py` + sweep PNG tests pass; live first-run `--packet` fails diff (#2638) |
| F4 | PARTIAL | `test_index_uploader_survives_rerun_after_run_click` passes; full wizard step test flaky locally (pyarrow/numpy env) |
| F5 | PARTIAL | Grid tests pass; uploaded multi-column CSV mis-parses (#2664) |
| F6 | PARTIAL | `test_stress_lab_preset_changes_displayed_metrics` passes; upload path same CSV bug (#2664); constraint defaults (#2665) |

## Surface inventory

Unchanged vs 2026-10-24 (15 user surfaces). `dashboard/__init__.py` counted as interior package marker.