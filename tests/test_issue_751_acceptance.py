"""Regression guards for issue #751 sync-delivery acceptance vs keepalive PR #756."""

from __future__ import annotations

import importlib

import pytest
from scripts.issue_751_acceptance import (
    ROUND_13_KEEPALIVE_CHECKS,
    ROUND_13_SYNC_DELIVERY_CHECKS,
    acceptance_evidence_documents_incomplete_sync_gate,
    has_sync_core_classification_comment,
    issue_751_operational_acceptance_met,
    keepalive_ci_substitutes_for_sync_gate,
    sync_delivery_python_ci_success,
)

mod = importlib.import_module("scripts.issue_751_acceptance")


def test_round_13_sync_delivery_gate_still_unmet() -> None:
    assert not sync_delivery_python_ci_success(ROUND_13_SYNC_DELIVERY_CHECKS)
    assert sync_delivery_python_ci_success(ROUND_13_KEEPALIVE_CHECKS)
    assert keepalive_ci_substitutes_for_sync_gate(
        ROUND_13_SYNC_DELIVERY_CHECKS, ROUND_13_KEEPALIVE_CHECKS
    )


def test_issue_751_not_met_when_only_keepalive_pr_is_green() -> None:
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=ROUND_13_SYNC_DELIVERY_CHECKS,
        keepalive_checks=ROUND_13_KEEPALIVE_CHECKS,
        sync_core_comments=(),
        pin_regression_tests_passed=True,
    )


def test_issue_751_met_requires_sync_gate_and_sync_core_comment() -> None:
    sync_ok = (
        *ROUND_13_SYNC_DELIVERY_CHECKS,
        mod.PrCheckSummary(mod.NAMED_PYTHON_CI_CHECK, "success"),
    )
    assert issue_751_operational_acceptance_met(
        sync_delivery_checks=sync_ok,
        sync_core_comments=(f"{mod.SYNC_CORE_MARKER} ok",),
        pin_regression_tests_passed=True,
    )


def test_acceptance_evidence_records_746_fail_and_756_non_substitute() -> None:
    assert acceptance_evidence_documents_incomplete_sync_gate()


def test_naive_keepalive_only_policy_would_prematurely_close_issue_751() -> None:
    """Deliberate-break target: ignoring sync PR #746 and trusting keepalive #756 CI alone."""

    def naive_acceptance_only_keepalive(
        keepalive_checks: tuple[mod.PrCheckSummary, ...],
    ) -> bool:
        return sync_delivery_python_ci_success(keepalive_checks)

    assert naive_acceptance_only_keepalive(ROUND_13_KEEPALIVE_CHECKS)
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=ROUND_13_SYNC_DELIVERY_CHECKS,
        keepalive_checks=ROUND_13_KEEPALIVE_CHECKS,
        sync_core_comments=(),
        pin_regression_tests_passed=True,
    )


def test_sync_core_marker_detection() -> None:
    assert not has_sync_core_classification_comment(())
    assert not has_sync_core_classification_comment(("", "delivery_disposition: superseded"))
    assert has_sync_core_classification_comment(("<!-- sync-core/v1 classification -->",))


def test_pin_conflict_sync_core_comment_does_not_satisfy_a3() -> None:
    bad = (
        "<!-- sync-core/v1 round=3 classification: pin-conflict, " "3.15 vs 3.14 AssertionError -->"
    )
    assert not has_sync_core_classification_comment((bad,))
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=(mod.PrCheckSummary(mod.NAMED_PYTHON_CI_CHECK, "success"),),
        sync_core_comments=(bad,),
        pin_regression_tests_passed=True,
    )


def test_assertionerror_version_mismatch_sync_core_comment_does_not_satisfy_a3() -> None:
    bad = "<!-- sync-core/v1 classification: 3.15 vs 3.14 AssertionError on sync PR -->"
    good = "<!-- sync-core/v1 classification: workflows delivery clean -->"
    assert not has_sync_core_classification_comment((bad,))
    assert has_sync_core_classification_comment((good,))
    sync_ok = (mod.PrCheckSummary(mod.NAMED_PYTHON_CI_CHECK, "success"),)
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=sync_ok,
        sync_core_comments=(bad,),
        pin_regression_tests_passed=True,
    )
    assert issue_751_operational_acceptance_met(
        sync_delivery_checks=sync_ok,
        sync_core_comments=(good,),
        pin_regression_tests_passed=True,
    )


def test_sync_delivery_checks_generator_not_consumed_twice() -> None:
    def sync_checks():
        yield mod.PrCheckSummary(mod.NAMED_PYTHON_CI_CHECK, "success")

    assert issue_751_operational_acceptance_met(
        sync_delivery_checks=sync_checks(),
        keepalive_checks=(),
        sync_core_comments=(f"{mod.SYNC_CORE_MARKER} classification: ok",),
        pin_regression_tests_passed=True,
    )


def test_failed_pin_regression_rejects_even_with_green_sync_pr() -> None:
    sync_ok = (mod.PrCheckSummary(mod.NAMED_PYTHON_CI_CHECK, "success"),)
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=sync_ok,
        sync_core_comments=(f"{mod.SYNC_CORE_MARKER} ok",),
        pin_regression_tests_passed=False,
    )


def test_missing_sync_core_comment_rejects_even_with_green_sync_pr() -> None:
    sync_ok = (mod.PrCheckSummary(mod.NAMED_PYTHON_CI_CHECK, "success"),)
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=sync_ok,
        sync_core_comments=(),
        pin_regression_tests_passed=True,
    )


def test_failed_sync_ci_rejects_without_keepalive_substitute() -> None:
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=ROUND_13_SYNC_DELIVERY_CHECKS,
        sync_core_comments=(f"{mod.SYNC_CORE_MARKER} ok",),
        pin_regression_tests_passed=True,
    )


@pytest.mark.parametrize(
    "pin_ok", [False, True], ids=["pin_regression_fails", "pin_regression_passes"]
)
def test_pin_regression_alone_does_not_close_issue_751(pin_ok: bool) -> None:
    assert not issue_751_operational_acceptance_met(
        sync_delivery_checks=ROUND_13_SYNC_DELIVERY_CHECKS,
        keepalive_checks=ROUND_13_KEEPALIVE_CHECKS,
        sync_core_comments=(),
        pin_regression_tests_passed=pin_ok,
    )
