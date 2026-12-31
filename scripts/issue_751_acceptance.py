"""Issue #751 acceptance helpers — sync delivery gate vs keepalive evidence."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

SYNC_DELIVERY_PR = 746
KEEPALIVE_EVIDENCE_PR = 756
NAMED_PYTHON_CI_CHECK = "Python CI / python 3.13"
SYNC_CORE_MARKER = "<!-- sync-core/v1"

REPO_ROOT = Path(__file__).resolve().parents[1]
ACCEPTANCE_EVIDENCE_PATH = REPO_ROOT / ".agents" / "issue-751-acceptance.md"


@dataclass(frozen=True)
class PrCheckSummary:
    name: str
    conclusion: str


def _normalize_conclusion(value: str) -> str:
    return value.strip().lower()


def sync_delivery_python_ci_success(checks: Iterable[PrCheckSummary]) -> bool:
    for check in checks:
        if check.name == NAMED_PYTHON_CI_CHECK:
            return _normalize_conclusion(check.conclusion) == "success"
    return False


def has_sync_core_classification_comment(comments: Iterable[str]) -> bool:
    """True for a sync-core marker comment that satisfies issue #751 A3."""
    for comment in comments:
        if SYNC_CORE_MARKER not in comment:
            continue
        lowered = comment.lower()
        if "pin-conflict" in lowered:
            continue
        if "assertionerror" in lowered and "3.15" in comment and "3.14" in comment:
            continue
        return True
    return False


def keepalive_ci_substitutes_for_sync_gate(
    sync_delivery_checks: Iterable[PrCheckSummary],
    keepalive_checks: Iterable[PrCheckSummary],
) -> bool:
    """True when keepalive Python CI is green while the named sync delivery gate is not."""
    keepalive_ok = sync_delivery_python_ci_success(keepalive_checks)
    sync_ok = sync_delivery_python_ci_success(sync_delivery_checks)
    return keepalive_ok and not sync_ok


def issue_751_operational_acceptance_met(
    *,
    sync_delivery_checks: Iterable[PrCheckSummary],
    sync_core_comments: Iterable[str],
    pin_regression_tests_passed: bool,
    keepalive_checks: Iterable[PrCheckSummary] | None = None,
) -> bool:
    """Return whether issue #751 named operational acceptance is satisfied.

    Pin regression on ``main`` (merged #756) does not substitute for sync PR #746 gate
    success or a sync-core classification comment on #746/#747.
    """
    sync_checks = tuple(sync_delivery_checks)
    if keepalive_checks is not None and keepalive_ci_substitutes_for_sync_gate(
        sync_checks, keepalive_checks
    ):
        return False
    if not pin_regression_tests_passed:
        return False
    if not sync_delivery_python_ci_success(sync_checks):
        return False
    return has_sync_core_classification_comment(sync_core_comments)


def acceptance_evidence_documents_incomplete_sync_gate(
    path: Path = ACCEPTANCE_EVIDENCE_PATH,
) -> bool:
    """Round-13 evidence: regression tests do not complete sync delivery acceptance on closed #746."""
    text = path.read_text(encoding="utf-8")
    needles = (
        "Does not** complete T1–T3 or A1/A3 on closed #746",
        "gh pr checks 746` remains **fail**",
        "Green Gate on #756 does **not** substitute",
    )
    return all(needle in text for needle in needles)


# Recorded stranske/Ready#746 / #756 check snapshots (issue #751 round 13, PR #756 merge).
ROUND_13_SYNC_DELIVERY_CHECKS = (
    PrCheckSummary("Gate / gate", "fail"),
    PrCheckSummary("classify changed paths", "fail"),
    PrCheckSummary("generated delivery seal", "fail"),
)

ROUND_13_KEEPALIVE_CHECKS = (
    PrCheckSummary("Gate / gate", "success"),
    PrCheckSummary(NAMED_PYTHON_CI_CHECK, "success"),
)
