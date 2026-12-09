"""Protect the publication guard's Python runtime from pin drift."""

import shutil

import pytest

from tests import test_ci_python_standard as standard


def test_publication_guard_runtime_break_and_revert(tmp_path, monkeypatch):
    for name in ("ci.yml", "pr-00-gate.yml", "publication-guard.yml"):
        shutil.copy(standard.WORKFLOWS / name, tmp_path / name)
    monkeypatch.setattr(standard, "WORKFLOWS", tmp_path)
    guard = tmp_path / "publication-guard.yml"
    original = guard.read_text(encoding="utf-8")
    broken = original.replace("python-version: '3.14'", "python-version: '3.15'")
    assert broken != original
    guard.write_text(broken, encoding="utf-8")
    with pytest.raises(AssertionError, match=r"\['3\.15'\] == \['3\.14'\]"):
        standard.test_workflow_python_pins_follow_standard()
    guard.write_text(original, encoding="utf-8")
    standard.test_workflow_python_pins_follow_standard()
