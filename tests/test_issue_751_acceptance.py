"""Regression guards for issue #751 sync-delivery acceptance vs keepalive PR #756."""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import replace

import pytest
from scripts.issue_751_acceptance import (
    KEEPALIVE_EVIDENCE_PR,
    NAMED_PYTHON_CI_CHECK,
    ROUND_13_KEEPALIVE_CHECKS,
    ROUND_13_SYNC_DELIVERY_CHECKS,
    ROUND_13_SYNC_DELIVERY_HEAD_SHA,
    SYNC_CORE_MARKER,
    SYNC_CORE_TRACKER_ISSUE,
    SYNC_DELIVERY_PR,
    PrCheckSummary,
    acceptance_evidence_documents_incomplete_sync_gate,
    has_sync_core_classification_comment,
    issue_751_operational_acceptance_met,
    keepalive_ci_substitutes_for_sync_gate,
    sync_delivery_python_ci_success,
)

GREEN_SYNC_CHECK = PrCheckSummary(
    NAMED_PYTHON_CI_CHECK, "success", SYNC_DELIVERY_PR, ROUND_13_SYNC_DELIVERY_HEAD_SHA
)
SYNC_CLASSIFICATION = f"{SYNC_CORE_MARKER} classification: ok -->"
SYNC_COMMENTS = {SYNC_DELIVERY_PR: (SYNC_CLASSIFICATION,)}


def test_round_13_sync_delivery_gate_still_unmet() -> None:
    assert not sync_delivery_python_ci_success(
        ROUND_13_SYNC_DELIVERY_CHECKS, head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA
    )
    assert not sync_delivery_python_ci_success(
        ROUND_13_KEEPALIVE_CHECKS, head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA
    )
    assert keepalive_ci_substitutes_for_sync_gate(
        ROUND_13_SYNC_DELIVERY_CHECKS,
        ROUND_13_KEEPALIVE_CHECKS,
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
    )


def test_keepalive_substitution_detected_with_same_evidence_in_both_inputs() -> None:
    assert keepalive_ci_substitutes_for_sync_gate(
        ROUND_13_KEEPALIVE_CHECKS,
        ROUND_13_KEEPALIVE_CHECKS,
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
    )
    assert not keepalive_ci_substitutes_for_sync_gate(
        (*ROUND_13_KEEPALIVE_CHECKS, GREEN_SYNC_CHECK),
        ROUND_13_KEEPALIVE_CHECKS,
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
    )


def test_issue_751_not_met_when_only_keepalive_pr_is_green() -> None:
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=ROUND_13_SYNC_DELIVERY_CHECKS,
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
        keepalive_checks=ROUND_13_KEEPALIVE_CHECKS,
        sync_core_comments={},
        pin_regression_tests_passed=True,
    )


@pytest.mark.parametrize(
    "keepalive_checks",
    [None, ROUND_13_KEEPALIVE_CHECKS],
    ids=["without-separate-keepalive-evidence", "same-checks-in-both-inputs"],
)
def test_issue_751_rejects_keepalive_checks_supplied_as_sync_delivery_checks(
    keepalive_checks: tuple[PrCheckSummary, ...] | None,
) -> None:
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=ROUND_13_KEEPALIVE_CHECKS,
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
        keepalive_checks=keepalive_checks,
        sync_core_comments=SYNC_COMMENTS,
        pin_regression_tests_passed=True,
    )


@pytest.mark.parametrize(
    ("check_pr", "expected"),
    [(KEEPALIVE_EVIDENCE_PR, False), (SYNC_DELIVERY_PR, True)],
    ids=["keepalive-pr", "sync-delivery-pr"],
)
def test_issue_751_distinguishes_identical_ci_results_from_prs_on_the_same_head(
    check_pr: int, expected: bool
) -> None:
    check = replace(GREEN_SYNC_CHECK, pr_number=check_pr)
    assert (
        issue_751_operational_acceptance_met(
            sync_delivery_checks=(check,),
            sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
            keepalive_checks=(replace(GREEN_SYNC_CHECK, pr_number=KEEPALIVE_EVIDENCE_PR),),
            sync_core_comments=SYNC_COMMENTS,
            pin_regression_tests_passed=True,
        )
        is expected
    )


@pytest.mark.parametrize(
    "unbound_check",
    [
        replace(GREEN_SYNC_CHECK, pr_number=KEEPALIVE_EVIDENCE_PR),
        replace(GREEN_SYNC_CHECK, head_sha="b" * 40),
        replace(GREEN_SYNC_CHECK, head_sha=None),
    ],
    ids=["wrong-pr-on-same-head", "wrong-head-on-same-pr", "missing-head"],
)
def test_issue_751_rejects_checks_without_matching_provenance(
    unbound_check: PrCheckSummary,
) -> None:
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=(unbound_check,),
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
        sync_core_comments=SYNC_COMMENTS,
        pin_regression_tests_passed=True,
    )


@pytest.mark.parametrize(
    ("current_conclusion", "unrelated_conclusion", "expected"),
    [("skipped", "success", False), ("success", "failure", True)],
    ids=["unrelated-success-cannot-pass", "unrelated-failure-cannot-block"],
)
@pytest.mark.parametrize("current_first", [False, True], ids=["current-last", "current-first"])
def test_issue_751_uses_current_sync_check_among_same_named_runs(
    current_conclusion: str, unrelated_conclusion: str, expected: bool, current_first: bool
) -> None:
    keepalive_check = replace(
        GREEN_SYNC_CHECK, pr_number=KEEPALIVE_EVIDENCE_PR, conclusion=unrelated_conclusion
    )
    stale_sync_check = replace(GREEN_SYNC_CHECK, head_sha="b" * 40, conclusion=unrelated_conclusion)
    current_sync_check = replace(GREEN_SYNC_CHECK, conclusion=current_conclusion)
    checks = (keepalive_check, stale_sync_check, current_sync_check)
    if current_first:
        checks = checks[::-1]

    assert (
        issue_751_operational_acceptance_met(
            sync_delivery_checks=checks,
            sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
            keepalive_checks=(keepalive_check,),
            sync_core_comments=SYNC_COMMENTS,
            pin_regression_tests_passed=True,
        )
        is expected
    )


def test_issue_751_requires_current_python_ci_when_other_checks_are_green() -> None:
    checks = (
        replace(GREEN_SYNC_CHECK, name="Gate / gate"),
        replace(GREEN_SYNC_CHECK, head_sha="b" * 40),
        replace(GREEN_SYNC_CHECK, pr_number=KEEPALIVE_EVIDENCE_PR),
    )

    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=checks,
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
        sync_core_comments=SYNC_COMMENTS,
        pin_regression_tests_passed=True,
    )


@pytest.mark.parametrize(
    ("first_conclusion", "second_conclusion", "expected"),
    [
        ("success", "skipped", False),
        ("skipped", "success", False),
        ("success", None, False),
        (None, "success", False),
        ("success", "success", True),
    ],
    ids=["success-first", "skipped-first", "pending-last", "pending-first", "repeated-success"],
)
def test_issue_751_rejects_conflicting_sync_checks_on_the_same_head(
    first_conclusion: str | None, second_conclusion: str | None, expected: bool
) -> None:
    assert (
        issue_751_operational_acceptance_met(
            sync_delivery_checks=(
                replace(GREEN_SYNC_CHECK, conclusion=first_conclusion),
                replace(GREEN_SYNC_CHECK, conclusion=second_conclusion),
            ),
            sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
            sync_core_comments=SYNC_COMMENTS,
            pin_regression_tests_passed=True,
        )
        is expected
    )


@pytest.mark.parametrize("uppercase_head", [False, True], ids=["check", "resolved-head"])
def test_issue_751_accepts_matching_shas_with_different_case(uppercase_head: bool) -> None:
    lower = ROUND_13_SYNC_DELIVERY_HEAD_SHA
    upper = lower.upper()
    resolved_head, check_head = (upper, lower) if uppercase_head else (lower, upper)

    assert issue_751_operational_acceptance_met(
        sync_delivery_checks=(replace(GREEN_SYNC_CHECK, head_sha=check_head),),
        sync_delivery_head_sha=resolved_head,
        sync_core_comments=SYNC_COMMENTS,
        pin_regression_tests_passed=True,
    )


def test_issue_751_rejects_conflicting_checks_for_same_sha_with_different_case() -> None:
    conflicting_check = replace(
        GREEN_SYNC_CHECK, head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA.upper(), conclusion="skipped"
    )

    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=(GREEN_SYNC_CHECK, conflicting_check),
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
        sync_core_comments=SYNC_COMMENTS,
        pin_regression_tests_passed=True,
    )


@pytest.mark.parametrize(
    "unresolved_head",
    [ROUND_13_SYNC_DELIVERY_HEAD_SHA[:7], "x" * 40],
    ids=["abbreviated-sha", "non-hex-sha"],
)
def test_issue_751_requires_a_full_resolved_sync_head(unresolved_head: str) -> None:
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=(replace(GREEN_SYNC_CHECK, head_sha=unresolved_head),),
        sync_delivery_head_sha=unresolved_head,
        sync_core_comments=SYNC_COMMENTS,
        pin_regression_tests_passed=True,
    )


def test_issue_751_met_requires_sync_gate_and_sync_core_comment() -> None:
    assert issue_751_operational_acceptance_met(
        sync_delivery_checks=(GREEN_SYNC_CHECK,),
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
        sync_core_comments=SYNC_COMMENTS,
        pin_regression_tests_passed=True,
    )


@pytest.mark.parametrize(
    ("issue_number", "expected"),
    [(SYNC_DELIVERY_PR, True), (SYNC_CORE_TRACKER_ISSUE, True), (KEEPALIVE_EVIDENCE_PR, False)],
    ids=["sync-pr", "tracker-issue", "keepalive-pr"],
)
def test_issue_751_requires_classification_on_sync_pr_or_tracker(
    issue_number: int, expected: bool
) -> None:
    assert (
        issue_751_operational_acceptance_met(
            sync_delivery_checks=(GREEN_SYNC_CHECK,),
            sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
            sync_core_comments={issue_number: (SYNC_CLASSIFICATION,)},
            pin_regression_tests_passed=True,
        )
        is expected
    )


def test_acceptance_evidence_records_746_fail_and_756_non_substitute() -> None:
    assert acceptance_evidence_documents_incomplete_sync_gate()


def test_issue_751_rejects_recorded_keepalive_success_before_skipped_sync_ci() -> None:
    # Supply valid classification and pin evidence so only the sync CI result decides.
    mixed_checks = (*ROUND_13_KEEPALIVE_CHECKS, *ROUND_13_SYNC_DELIVERY_CHECKS)
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=mixed_checks,
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
        keepalive_checks=ROUND_13_KEEPALIVE_CHECKS,
        sync_core_comments=SYNC_COMMENTS,
        pin_regression_tests_passed=True,
    )

    rerun_checks = tuple(
        (
            GREEN_SYNC_CHECK
            if check.pr_number == SYNC_DELIVERY_PR and check.name == NAMED_PYTHON_CI_CHECK
            else check
        )
        for check in mixed_checks
    )
    assert issue_751_operational_acceptance_met(
        sync_delivery_checks=rerun_checks,
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
        keepalive_checks=ROUND_13_KEEPALIVE_CHECKS,
        sync_core_comments=SYNC_COMMENTS,
        pin_regression_tests_passed=True,
    )


def test_sync_core_marker_detection() -> None:
    assert not has_sync_core_classification_comment(())
    assert not has_sync_core_classification_comment(("", "delivery_disposition: superseded"))
    assert has_sync_core_classification_comment(("<!-- sync-core/v1 classification -->",))


def test_pin_conflict_sync_core_comment_does_not_satisfy_a3() -> None:
    bad = "<!-- sync-core/v1 round=3 classification: pin-conflict, 3.15 vs 3.14 AssertionError -->"
    assert not has_sync_core_classification_comment((bad,))
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=(GREEN_SYNC_CHECK,),
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
        sync_core_comments={SYNC_DELIVERY_PR: (bad,)},
        pin_regression_tests_passed=True,
    )


def test_assertionerror_version_mismatch_sync_core_comment_does_not_satisfy_a3() -> None:
    bad = "<!-- sync-core/v1 classification: 3.15 vs 3.14 AssertionError on sync PR -->"
    good = "<!-- sync-core/v1 classification: workflows delivery clean -->"
    assert not has_sync_core_classification_comment((bad,))
    assert has_sync_core_classification_comment((good,))
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=(GREEN_SYNC_CHECK,),
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
        sync_core_comments={SYNC_DELIVERY_PR: (bad,)},
        pin_regression_tests_passed=True,
    )
    assert issue_751_operational_acceptance_met(
        sync_delivery_checks=(GREEN_SYNC_CHECK,),
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
        sync_core_comments={SYNC_DELIVERY_PR: (good,)},
        pin_regression_tests_passed=True,
    )


def test_sync_delivery_checks_generator_not_consumed_twice() -> None:
    def sync_checks() -> Iterator[PrCheckSummary]:
        yield GREEN_SYNC_CHECK

    assert issue_751_operational_acceptance_met(
        sync_delivery_checks=sync_checks(),
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
        keepalive_checks=(),
        sync_core_comments=SYNC_COMMENTS,
        pin_regression_tests_passed=True,
    )


def test_failed_pin_regression_rejects_even_with_green_sync_pr() -> None:
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=(GREEN_SYNC_CHECK,),
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
        sync_core_comments=SYNC_COMMENTS,
        pin_regression_tests_passed=False,
    )


def test_missing_sync_core_comment_rejects_even_with_green_sync_pr() -> None:
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=(GREEN_SYNC_CHECK,),
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
        sync_core_comments={},
        pin_regression_tests_passed=True,
    )


def test_failed_sync_ci_rejects_without_keepalive_substitute() -> None:
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=ROUND_13_SYNC_DELIVERY_CHECKS,
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
        sync_core_comments=SYNC_COMMENTS,
        pin_regression_tests_passed=True,
    )


@pytest.mark.parametrize(
    "pin_ok", [False, True], ids=["pin_regression_fails", "pin_regression_passes"]
)
def test_pin_regression_alone_does_not_close_issue_751(pin_ok: bool) -> None:
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=ROUND_13_SYNC_DELIVERY_CHECKS,
        sync_delivery_head_sha=ROUND_13_SYNC_DELIVERY_HEAD_SHA,
        keepalive_checks=ROUND_13_KEEPALIVE_CHECKS,
        sync_core_comments={},
        pin_regression_tests_passed=pin_ok,
    )
