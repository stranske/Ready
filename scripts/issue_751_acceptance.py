"""Issue #751 acceptance helpers — sync delivery gate vs keepalive evidence."""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from pathlib import Path

SYNC_DELIVERY_PR = 746
SYNC_CORE_TRACKER_ISSUE = 747
KEEPALIVE_EVIDENCE_PR = 756
NAMED_PYTHON_CI_CHECK = "Python CI / python 3.13"
SYNC_CORE_MARKER = "<!-- sync-core/v1"

REPO_ROOT = Path(__file__).resolve().parents[1]
ACCEPTANCE_EVIDENCE_PATH = REPO_ROOT / ".agents" / "issue-751-acceptance.md"


@dataclass(frozen=True)
class PrCheckSummary:
    name: str
    conclusion: str | None
    pr_number: int
    head_sha: str | None


def _normalize_conclusion(value: str | None) -> str | None:
    return value.strip().lower() if value is not None else None


def sync_delivery_python_ci_success(checks: Iterable[PrCheckSummary], *, head_sha: str) -> bool:
    """Require unambiguous success for the named job on the resolved head of PR #746."""
    if not head_sha or re.fullmatch(r"[0-9a-fA-F]{40}", head_sha) is None:
        return False
    resolved_head = head_sha.lower()
    found = False
    for check in checks:
        if (
            check.pr_number == SYNC_DELIVERY_PR
            and check.head_sha is not None
            and check.head_sha.lower() == resolved_head
            and check.name == NAMED_PYTHON_CI_CHECK
        ):
            if _normalize_conclusion(check.conclusion) != "success":
                return False
            found = True
    return found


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
    *,
    sync_delivery_head_sha: str,
) -> bool:
    """Flag recorded keepalive success while the sync delivery gate remains unmet."""
    keepalive_ok = any(
        check.pr_number == KEEPALIVE_EVIDENCE_PR
        and check.name == NAMED_PYTHON_CI_CHECK
        and _normalize_conclusion(check.conclusion) == "success"
        for check in keepalive_checks
    )
    sync_ok = sync_delivery_python_ci_success(sync_delivery_checks, head_sha=sync_delivery_head_sha)
    return keepalive_ok and not sync_ok


def issue_751_operational_acceptance_met(
    *,
    sync_delivery_checks: Iterable[PrCheckSummary],
    sync_delivery_head_sha: str,
    sync_core_comments: Mapping[int, Iterable[str]],
    pin_regression_tests_passed: bool,
    keepalive_checks: Iterable[PrCheckSummary] | None = None,
) -> bool:
    """Return whether issue #751 named operational acceptance is satisfied.

    Pin regression on ``main`` (merged #756) does not substitute for sync PR #746 gate
    success or a sync-core classification comment on #746/#747. Comments are
    grouped by the PR or issue number they were read from.
    """
    sync_checks = tuple(sync_delivery_checks)
    if keepalive_checks is not None and keepalive_ci_substitutes_for_sync_gate(
        sync_checks, keepalive_checks, sync_delivery_head_sha=sync_delivery_head_sha
    ):
        return False
    if not pin_regression_tests_passed:
        return False
    if not sync_delivery_python_ci_success(sync_checks, head_sha=sync_delivery_head_sha):
        return False
    return any(
        has_sync_core_classification_comment(sync_core_comments.get(number, ()))
        for number in (SYNC_DELIVERY_PR, SYNC_CORE_TRACKER_ISSUE)
    )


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
ROUND_13_SYNC_DELIVERY_HEAD_SHA = "886aa3ef7564ab9eacf9c1ffca46427eb069bca4"
ROUND_13_SYNC_DELIVERY_CHECKS = (
    PrCheckSummary("Gate / gate", "fail", SYNC_DELIVERY_PR, ROUND_13_SYNC_DELIVERY_HEAD_SHA),
    PrCheckSummary(
        "classify changed paths", "fail", SYNC_DELIVERY_PR, ROUND_13_SYNC_DELIVERY_HEAD_SHA
    ),
    PrCheckSummary(
        "generated delivery seal", "fail", SYNC_DELIVERY_PR, ROUND_13_SYNC_DELIVERY_HEAD_SHA
    ),
    PrCheckSummary(
        NAMED_PYTHON_CI_CHECK, "skipped", SYNC_DELIVERY_PR, ROUND_13_SYNC_DELIVERY_HEAD_SHA
    ),
)

# The recorded keepalive result gives the run and PR number without the head SHA.
ROUND_13_KEEPALIVE_CHECKS = (
    PrCheckSummary("Gate / gate", "success", KEEPALIVE_EVIDENCE_PR, None),
    PrCheckSummary(NAMED_PYTHON_CI_CHECK, "success", KEEPALIVE_EVIDENCE_PR, None),
)
