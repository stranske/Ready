## Why (verified evidence)

Core function F6 (Stress Lab presets) is scored PARTIAL in `docs/PRODUCT_CONTRACT.md` because dashboard flow tests stub out preset application and never assert that changing the preset changes stressed results. The product contract and module docstring document this gap; CI therefore does not guard preset wiring end-to-end.

- `tests/test_stress_lab.py:3-6` — documents preset sensitivity as unverified.
- `tests/test_stress_lab.py:364,434,481` — `monkeypatch.setattr(stress_lab, "apply_stress_preset", lambda config, _preset: config)` bypasses real presets in `test_stress_lab_main_*` flows.
- `pa_core/stress.py` / `apply_stress_preset` — presets such as `2008_vol_regime` change config fields (e.g. `sigma_H` triples on tip `8b542f4`); stubs hide that from dashboard tests.

**Reproduction (library preset effect):**

```bash
python - <<'PY'
from pa_core.config import load_config
from pa_core.stress import apply_stress_preset
base = load_config("examples/scenarios/my_first_scenario.yml")
stressed = apply_stress_preset(base, "2008_vol_regime")
assert stressed.sigma_H != base.sigma_H, (base.sigma_H, stressed.sigma_H)
print("sigma_H delta OK")
PY
```

## Tasks

- [ ] Add `tests/test_stress_lab.py::test_stress_lab_preset_changes_displayed_metrics` (or equivalent) that drives Stress Lab `main()` with two different presets **without** stubbing `apply_stress_preset`, and asserts displayed summary or session metrics differ.
- [ ] Remove or narrow the `apply_stress_preset` monkeypatch in existing `test_stress_lab_main_*` tests so at least one path exercises real presets.
- [ ] Update `docs/PRODUCT_CONTRACT.md` F6 row disposition when the witness exists.

## Acceptance Criteria

- Named test: `tests/test_stress_lab.py::test_stress_lab_preset_changes_displayed_metrics` asserting different presets yield different in-page metric text or stored session summary.
- Deliberate-break → revert: restore the lambda stub on `apply_stress_preset` in that test → named test FAILS → revert.

## Non-Goals

- Do not change preset definitions in `pa_core/stress.py` unless required for test stability.
- Do not add browser or live_llm markers.

_Surfaced by Track D audit 2026-12-25; verified by reading tests/test_stress_lab.py and running apply_stress_preset on tip 8b542f4._