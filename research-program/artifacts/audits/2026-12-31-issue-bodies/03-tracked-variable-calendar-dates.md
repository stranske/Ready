## Why

`docs/contracts/tracked-variable-v1.md:82-83` specifies that `as_of` and `period_end` are valid ISO calendar dates (`YYYY-MM-DD`, "calendar-checked; invalid dates such as `\"2024-02-30\"` fail"). While `validate_fact_sets` in `scripts/validate_run_contract.py:567-572` enforces calendar validity via `_validate_iso_calendar_date_field` (`scripts/validate_run_contract.py:130-149`) and `docs/contracts/schemas/mosaic-core-v1.schema.json` declares `"format": "date"`, `docs/contracts/schemas/tracked-variable-v1.schema.json:103-112` declares only the digit regex `^[0-9]{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12][0-9]|3[01])$` without `"format": "date"`. Neither `validate_tracked_variables` (`scripts/validate_run_contract.py:381-401`) nor `_validate_consumer` (`scripts/validate_run_contract.py:1079-1080`) calls `_validate_iso_calendar_date_field` on `as_of` or `period_end`.

This is a current validation gap on `tracked-variable/v1`: running `scripts/validate_run_contract.py --tracked-variables` on a payload with `"as_of": "2024-02-30"` and `"period_end": "2026-04-31"` prints `tracked-variable/v1: 1 file(s) conform to schema` and exits `0`.

## Scope

In scope: `docs/contracts/schemas/tracked-variable-v1.schema.json`, `scripts/validate_run_contract.py` (`validate_tracked_variables` and `_validate_consumer`), `tests/contracts/test_backplane_schemas.py`, and `tests/contracts/test_validate_run_contract.py`.

Out of scope: `fact-set/v1` and `mosaic-core/v1` date checks (already enforced), and historical non-`tracked-variable/v1` records.

## Non-Goals

- Do NOT make `as_of` or `period_end` required fields in `docs/contracts/schemas/tracked-variable-v1.schema.json` (both remain optional on `tracked-variable/v1`).
- Do NOT print rejected confidential evidence excerpts in violation messages (`scripts/validate_run_contract.py:374-376`).
- Scaffold-only completion does NOT count: `tests/contracts/test_validate_run_contract.py::test_tracked_variable_rejects_impossible_calendar_dates` must fail when `as_of: "2024-02-30"` or `period_end: "2026-04-31"` is passed to `--tracked-variables` or consumer ingestion, and pass once enforced.

## Tasks

- [ ] Add `"format": "date"` alongside the existing pattern on `as_of` and `period_end` in `docs/contracts/schemas/tracked-variable-v1.schema.json:103-112`.
- [ ] Enforce `_validate_iso_calendar_date_field` in `scripts/validate_run_contract.py` inside `validate_tracked_variables` and the `tracked-variable/v1` branch of `_validate_consumer` whenever `as_of` or `period_end` is present.
- [ ] Add `test_tracked_variable_rejects_impossible_calendar_dates` in `tests/contracts/test_validate_run_contract.py` and impossible-date checks in `tests/contracts/test_backplane_schemas.py` verifying `"2024-02-30"` and `"2026-04-31"` are rejected while `"2024-02-29"` is accepted.

## Acceptance Criteria

- [ ] `python -m pytest tests/contracts/test_validate_run_contract.py tests/contracts/test_backplane_schemas.py` passes all tests including `tests/contracts/test_validate_run_contract.py::test_tracked_variable_rejects_impossible_calendar_dates`.
- [ ] `python scripts/validate_run_contract.py --tracked-variables` exits non-zero when a JSON input carries `"as_of": "2024-02-30"` or `"period_end": "2026-04-31"`.
- [ ] Deliberate break and revert: temporarily omit `"format": "date"` in `docs/contracts/schemas/tracked-variable-v1.schema.json` and bypass `_validate_iso_calendar_date_field` in `validate_tracked_variables` in `scripts/validate_run_contract.py`, verify `python -m pytest tests/contracts/test_validate_run_contract.py::test_tracked_variable_rejects_impossible_calendar_dates` fails, then revert the break and verify it passes.

## Implementation Notes

Verified against `stranske/Workflows` commit `dff83611d069b8104d1c0a9c0c24eeab50e7c1dd`. Note that `docs/contracts/schemas/mosaic-core-v1.schema.json` already pairs `"format": "date"` with `^[0-9]{4}-[0-9]{2}-[0-9]{2}$`, and `tests/contracts/test_validate_run_contract.py` already covers impossible dates like `"2026-02-30"` for `mosaic-core/v1` and `"2024-02-30"` for `fact-set/v1`.
