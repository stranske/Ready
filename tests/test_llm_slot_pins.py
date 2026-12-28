"""Guards for consumer Anthropic slot pins in config/llm_slots.json."""

from __future__ import annotations

import json
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parent.parent
_SLOTS_PATH = _REPO_ROOT / "config" / "llm_slots.json"
_STALE_SONNET_PIN = "claude-sonnet-5-5"
_NOT_A_PIN_MARKER = "model-pin: not-a-pin"
_EXPECTED_SLOT2_MODEL = "claude-sonnet-5-6"


def test_llm_slots_json_has_no_unmarked_stale_sonnet_pin() -> None:
    """Acceptance: stale sonnet id must not appear without the explicit not-a-pin marker."""
    lines = _SLOTS_PATH.read_text(encoding="utf-8").splitlines()
    offending = [
        (index, line)
        for index, line in enumerate(lines, start=1)
        if _STALE_SONNET_PIN in line and _NOT_A_PIN_MARKER not in line
    ]
    assert not offending, (
        f"{_SLOTS_PATH.relative_to(_REPO_ROOT)} must not reference {_STALE_SONNET_PIN} "
        f"without `{_NOT_A_PIN_MARKER}`; found: {offending}"
    )


def test_slot2_json_pin_is_current_sonnet() -> None:
    payload = json.loads(_SLOTS_PATH.read_text(encoding="utf-8"))
    slot2 = payload["slots"][1]
    assert slot2["provider"] == "anthropic"
    assert slot2["model"] == _EXPECTED_SLOT2_MODEL
