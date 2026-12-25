# Scorecard — stranske/Portable-Alpha-Extension-Model — 2026-12-25 — tip 8b542f4d18ea7028326d9288587203cb398ddd45

Scorecard: 2 work / 4 partial / 0 broken / 0 fabricated / 0 not exercised of 6; journey: passes (CLI `pa run` + Excel artifact + library sweep witness); surfaces unscored 0; closed-still-broken 0.

## 1. Purpose and core functions

| id | core function | entry point | source |
|---|---|---|---|
| F1 | run model → sleeve metrics + artifacts | `run_single` / `pa run` | `docs/PRODUCT_CONTRACT.md` |
| F2 | parameter sweep → grid summaries | sweep / `analysis_mode` | contract |
| F3 | export Excel/PNG/board pack | `--png` / `--packet` | contract |
| F4 | Scenario Wizard → Results | `dashboard/pages/3_Scenario_Wizard.py` | contract |
| F5 | Scenario Grid | `dashboard/pages/5_Scenario_Grid.py` | contract |
| F6 | Stress Lab presets | `dashboard/pages/6_Stress_Lab.py` | contract |

## 2. Live exercise results

| id | score | how exercised | varying-input check |
|---|---|---|---|
| F1 | WORKS | `run_single` on `config/params_agents_generic.yml` with theta_extpa 0.2 vs 0.8 | ExternalPA terminal_AnnReturn 0.0381 vs 0.0443 (Δ 0.0061) |
| F2 | WORKS | `pytest tests/test_sweep_config.py::test_sweep_theta_endpoints_match_validated_controls` | validated sweep endpoints (CI witness) |
| F3 | PARTIAL | `pa run` → `out.xlsx` 350892 bytes; PNG not exercised this session | Excel path OK; image export deferred to CI Plotly 6.x pin |
| F4 | PARTIAL | `tests/test_wizard_run_journey_apptest.py` (32/33 pass locally) | apptest harness; 1 local fail = pyarrow/numpy skew, CI green |
| F5 | PARTIAL | `tests/test_scenario_grid.py` in witness batch | in-page grid via stubbed Streamlit tests |
| F6 | PARTIAL | `tests/test_stress_lab.py` flows with stubbed `apply_stress_preset` | library preset changes sigma_H; dashboard preset sensitivity unverified (#2655) |

## 3. Audit rounds on this repo

| date | source | exercised | issues filed |
|---|---|---|---|
| 2026-11-24 | Track D | F1–F6 | 1 (#2534) |
| 2026-12-25 | Track D refill | F1–F6 | 2 (#2654, #2655) |

## 4. Core function × audit matrix

| id | works today | ever exercised | closed-still-broken |
|---|---|---|---|
| F1 | yes | 2026-12-25 | — |
| F2 | yes | 2026-12-25 | — |
| F3 | partial | 2026-12-25 | — |
| F4–F6 | partial (harness / preset gap) | 2026-12-25 | — |

## 5. Productivity verdict

Tip advanced through agent bootstrap PRs (#2650–#2653); CI on `main` remains green. Core Monte Carlo and sweep witnesses still respond to capital and theta inputs. Open P1/P2 backlog from recent bootstraps (#2641–#2643, #2638) predates this round; this refill filed doc drift (#2654) and F6 test coverage (#2655). Regime disclaimer fix from #2534 holds on tip.

## 6. Surface inventory and coverage

Diff vs `2026-11-24-surface-inventory.txt`: unchanged (15 surfaces). **surfaces unscored 0**.

## 7. Environment notes

Clone: research-program `[LOCAL_WORKSPACE]/Portable-Alpha-Extension-Model` @ `8b542f4`. pytest collect 2425/2429. Local anaconda: wizard apptest hit pyarrow requires NumPy 2.0 (env mismatch); CI is ground truth. UX panel: not browser-driven.