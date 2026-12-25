## Why (verified evidence)

Stress Lab and Scenario Grid tell users to upload an index returns CSV, but both parsers take the **first numeric column** instead of the fleet-standard `Monthly_TR` column that `pa_core.data.loaders.load_index_returns` requires. Scenario Wizard already uses `load_index_returns` via `dashboard/pages/3_Scenario_Wizard.py:894-899`, so the **same file** yields different return series on different pages.

On tip `529746399730e4c52bbdc1c1cb7b57c843c7ab79`, uploading `Date,DivYield,Monthly_TR` with returns `0.01` and yields `0.02` produces `[0.02, 0.021]` from Stress Lab (`dashboard/pages/6_Stress_Lab.py:38-46`) and Scenario Grid (`dashboard/pages/5_Scenario_Grid.py:294-300`) instead of monthly returns.

**Reproduction:**

```bash
cd /path/to/Portable-Alpha-Extension-Model
/opt/anaconda3/bin/python3 - <<'PY'
import io, importlib.util
from pathlib import Path
csv = b"Date,DivYield,Monthly_TR\n2020-01-01,0.02,0.01\n2020-02-01,0.021,0.005\n"
spec = importlib.util.spec_from_file_location("s", Path("dashboard/pages/6_Stress_Lab.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
print("stress:", m._read_index_csv(io.BytesIO(csv)).tolist())
PY
```

Expected after fix: values match `Monthly_TR` (`0.01`, `0.005`), same as Wizard upload path.

## Tasks

- [ ] Replace `dashboard/pages/6_Stress_Lab.py:38-46` `_read_index_csv` with the shared loader pattern from `dashboard/pages/3_Scenario_Wizard.py:894-899` (temp file + `load_index_returns`).
- [ ] Replace `dashboard/pages/5_Scenario_Grid.py:292-300` first-numeric-column logic with the same shared loader for uploaded CSVs.
- [ ] Factor a single helper (for example in `dashboard/utils.py`) used by Wizard, Stress Lab, and Scenario Grid to avoid a third divergence.

## Acceptance Criteria

- Named test: `tests/test_dashboard_index_upload.py::test_stress_lab_and_grid_prefer_monthly_tr_column` asserts both pages load `[0.01, 0.005]` from the reproduction CSV bytes.
- Deliberate-break → revert: restore first-numeric-column selection in Stress Lab → named test FAILS → revert.

## Non-Goals

- Do not change `load_index_returns` column priority logic in `pa_core/data/loaders.py` (already prefers `Monthly_TR`).
- No change to bundled-sample paths that call `load_bundled_sample_index()`.

_Surfaced by Track D audit 2026-12-25; verified on clone tip 5297463 by live `_read_index_csv` output vs Wizard loader contract._