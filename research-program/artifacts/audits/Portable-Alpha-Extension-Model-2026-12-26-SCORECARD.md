# Scorecard — stranske/Portable-Alpha-Extension-Model — 2026-12-26 — tip 81ed385de347eeb77525739782adb9c805bc4002

Scorecard: 2 work / 4 partial / 0 broken / 0 fabricated / 0 not exercised of 6; journey: passes via golden runs, sweep/theta witness tests, and library probes; stops at live `--packet` when Kaleido/Chromium unavailable (exit 1, no PPTX); surfaces unscored 0; closed-still-broken 0

## Core function matrix

| id | score | exercise |
|----|-------|----------|
| F1 | WORKS | `tests/test_sweep_config.py` (10 passed); witness tests vary sweep dimensions; golden tutorials exercise CLI single-run paths |
| F2 | WORKS | Golden + `tests/test_sweep_config.py`; grid tests assert theta varies `terminal_AnnReturn` |
| F3 | PARTIAL | `tests/test_export_backend.py`, `tests/test_cli_packet_first_run.py` pass; live `--packet` fails renderer in audit env with **exit 1** (post-#2638); no PPTX without Kaleido |
| F4 | PARTIAL | `test_index_uploader_survives_rerun_after_run_click` passes; `test_wizard_run_request_cleared_when_leaving_step_5` fails locally (pyarrow requires NumPy 2.x vs 1.26 — env skew, CI ground truth) |
| F5 | PARTIAL | `tests/test_scenario_grid.py` pass; uploaded multi-column CSV mis-parses vs wizard (open #2664) |
| F6 | PARTIAL | `test_stress_lab_preset_changes_displayed_metrics` pass; upload path same #2664; session constraints fixed (#2665 closed) |

## Surface inventory

Unchanged vs 2026-12-25 (15 user surfaces; `dashboard/__init__.py` interior).

## Closed-issue re-checks (tip 81ed385)

| issue | result |
|-------|--------|
| #2638 first-run `--packet` | Fixed: `REAL_EXIT=1` on Kaleido failure; `tests/test_cli_packet_first_run.py` pass |
| #2641 wizard mode/alpha | Closed; `tests/test_wizard_config_wiring.py` pass |
| #2645 convert entrypoint | Closed; `tests/test_pa_convert_entrypoint.py` pass |
| #2665 stress constraints | Closed; `test_stress_lab_seeds_constraint_limits_from_session_config` pass |
| #2534 regime disclaimer | Fixed in `pa_core/reporting/disclaimers.py:20-22` |