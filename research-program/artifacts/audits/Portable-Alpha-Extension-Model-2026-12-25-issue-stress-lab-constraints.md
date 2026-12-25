## Why (verified evidence)

After a Scenario Wizard run, Stress Lab reads the in-session config via `current_scenario_config` (`dashboard/pages/6_Stress_Lab.py:72-74`, `dashboard/utils.py:95-98`) and seeds capital and simulation counts from it, but **constraint breach limits** stay hard-coded at sidebar defaults (`max_te=0.02`, `max_breach=0.5`, `max_cvar=0.05` at `dashboard/pages/6_Stress_Lab.py:147-151`). Wizard step 5 persists `sleeve_max_te`, `sleeve_max_breach`, `sleeve_max_cvar`, and `sleeve_max_shortfall` on the `ModelConfig` (`dashboard/pages/3_Scenario_Wizard.py:1310-1350`), so an analyst who tightens breach tolerance in the wizard still sees Stress Lab breach tables evaluated against generic defaults unless they re-enter limits manually.

## Tasks

- [ ] `dashboard/pages/6_Stress_Lab.py:147-151`: seed sidebar `max_te`, `max_breach`, and `max_cvar` from `session_cfg.sleeve_max_*` when `session_cfg` is set (mirror wizard defaults at `dashboard/pages/3_Scenario_Wizard.py:1310-1338`).
- [ ] Pass the selected limits into the constraint report builder call site in Stress Lab `main()` (same module) so displayed breach tables match session config.

## Acceptance Criteria

- Named test: `tests/test_stress_lab.py::test_stress_lab_seeds_constraint_limits_from_session_config` builds a `ModelConfig` with distinct `sleeve_max_te` / `sleeve_max_breach` / `sleeve_max_cvar`, drives Stress Lab `main()` with that session config stubbed, and asserts sidebar seed values match the session config.
- Deliberate-break → revert: hard-code sidebar defaults again → named test FAILS → revert.

## Non-Goals

- Do not change Monte Carlo simulation math in `pa_core/`.
- Do not rework wizard constraint UX.

_Surfaced by Track D audit 2026-12-25; verified by line reads on tip 5297463._