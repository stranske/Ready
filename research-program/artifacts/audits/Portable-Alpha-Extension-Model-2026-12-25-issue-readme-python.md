## Why (verified evidence)

The packaging section of `README.md` still tells operators the floor is Python 3.12, but the declared package metadata already requires 3.13. Issue #2447 raised `requires-python` to `>=3.13`; the README bullet at `README.md:382` was not updated and still reads **Python 3.12 or newer, as declared in pyproject.toml**, which is false on tip `8b542f4`.

- `pyproject.toml:130` — `requires-python = ">=3.13"`.
- `README.md:300` — Quick start correctly says **Python 3.13 or newer**.
- `README.md:382` — Contradicts both `pyproject.toml` and the earlier README section.

User-facing consequence: someone following only the packaging subsection installs 3.12, then `pip install` fails the metadata check (documented in `docs/evidence/issue-2336-png-failures/README.md`).

## Tasks

- [ ] Update `README.md:382` to state Python 3.13+ and match the wording in `README.md:300` (single source of truth).
- [ ] Grep `README.md` for any remaining 3.12 floor claims and align them with `pyproject.toml:130`.

## Acceptance Criteria

- Named test: `tests/test_docs_python_floor.py::test_readme_packaging_section_matches_requires_python` asserting the packaging subsection mentions 3.13 and does not claim 3.12 as the floor.
- Deliberate-break → revert: reintroduce the 3.12 sentence in README → named test FAILS → revert.

## Non-Goals

- Do not change `requires-python` or CI interpreter matrix in this issue.
- No scaffolding or TODO-only edits.

_Surfaced by Track D audit 2026-12-25; verified by reading README.md and pyproject.toml on clone tip 8b542f4._