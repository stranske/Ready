"""Consistency and evidence tests for scripts/check_programme_status.py."""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

import pytest
from scripts import check_programme_status as checker

REPO_ROOT = Path(__file__).resolve().parents[1]


def _format_units_summary(statuses: list[str]) -> str:
    counts = Counter(statuses)
    if not counts:
        return "Units: 0"
    ordered = ", ".join(f"{status} {counts[status]}" for status in sorted(counts))
    return f"Units: {len(statuses)} — {ordered}"


def _build_snapshot(
    root: Path,
    *,
    queue_units: list[dict[str, object]],
    status_rows: list[tuple[str, str]] | None = None,
    summary_line: str | None = None,
    checkpoint_lines: list[str] | None = None,
    artifacts: list[str] | None = None,
) -> Path:
    """Create a self-contained synthetic research-program tree in ``root``."""
    root.mkdir(parents=True, exist_ok=True)
    queue_text = "".join(json.dumps(unit) + "\n" for unit in queue_units)
    (root / "queue.jsonl").write_text(queue_text, encoding="utf-8")

    rows = (
        status_rows
        if status_rows is not None
        else [(str(unit["id"]), str(unit["status"])) for unit in queue_units]
    )
    resolved_summary = (
        summary_line
        if summary_line is not None
        else _format_units_summary([status for _, status in rows])
    )
    status_lines = [
        "# Research Program 2026-09 — STATUS (generated 2026-12-18T00:00:00Z)",
        "",
        resolved_summary,
        "Paused: False   Phase stops: []",
        "",
        "| id | track | phase | status | agent | executor | title | scorecard |",
        "|---|---|---|---|---|---|---|---|",
        *[
            f"| {unit_id} | D | D | {status} | cursor | driver | Example unit |  |"
            for unit_id, status in rows
        ],
        "",
    ]
    (root / "STATUS.md").write_text("\n".join(status_lines), encoding="utf-8")

    cp_lines = checkpoint_lines if checkpoint_lines is not None else []
    (root / "CHECKPOINT.md").write_text(
        "\n".join(cp_lines) + ("\n" if cp_lines else ""), encoding="utf-8"
    )

    for rel_path in artifacts or []:
        target = root / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("# Artifact\n\nSynthetic content.\n", encoding="utf-8")

    return root


def _tree_digest(root: Path) -> dict[str, str]:
    digests: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        if path.is_file() and not path.is_symlink():
            rel = path.relative_to(root).as_posix()
            digests[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
    return digests


def test_clean_snapshot_passes_without_errors_or_advisories(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _build_snapshot(
        tmp_path / "research-program",
        queue_units=[
            {
                "id": "R1-clean",
                "status": "done",
                "out": "[LOCAL_HOME]/.codex/automations/research-program/artifacts/research/R1-clean.md",
            },
            {
                "id": "D3-failed",
                "status": "failed",
                "out": "[LOCAL_HOME]/.codex/automations/research-program/artifacts/sweeps/D3-failed.md",
            },
            {
                "id": "A-superseded",
                "status": "superseded",
                "out": "[LOCAL_HOME]/.codex/automations/research-program/artifacts/dossiers/A-superseded.md",
            },
        ],
        checkpoint_lines=[
            "## 2026-09-04T17:39:06Z — R1-clean — done — cursor produced 500 words at artifacts/research/R1-clean.md in 60s",
        ],
        artifacts=["artifacts/research/R1-clean.md"],
    )

    before = _tree_digest(root)
    exit_code = checker.main(["--root", str(root)])
    output = capsys.readouterr().out

    assert exit_code == 0
    assert "ERROR:" not in output
    assert "ADVISORY:" not in output
    assert "KNOWN_EXCEPTION:" not in output
    assert (
        "queue_units=3 status_summary_units=3 status_table_units=3 "
        "done_units=1 artifacts_present=1 known_exceptions=0 "
        "checkpoint_completions=1 checkpoint_gaps=0 "
        "known_checkpoint_gaps=0 unexpected_checkpoint_gaps=0 errors=0"
    ) in output
    assert _tree_digest(root) == before


def test_paired_status_swap_fails_despite_unchanged_totals(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """A paired status swap preserves totals and ID sets, yet must fail."""
    root = _build_snapshot(
        tmp_path / "paired-swap",
        queue_units=[
            {
                "id": "unit-alpha",
                "status": "done",
                "out": "artifacts/research/unit-alpha.md",
            },
            {
                "id": "unit-beta",
                "status": "failed",
                "out": "artifacts/research/unit-beta.md",
            },
        ],
        # Swap the two statuses in STATUS.md while keeping totals (2: done 1, failed 1) identical.
        status_rows=[
            ("unit-alpha", "failed"),
            ("unit-beta", "done"),
        ],
        summary_line="Units: 2 — done 1, failed 1",
        checkpoint_lines=[
            "## 2026-09-04T17:39:06Z — unit-alpha — done — completed",
        ],
        artifacts=["artifacts/research/unit-alpha.md"],
    )

    report = checker.check_programme_status(root)
    assert report.queue_total == report.status_summary_total == report.status_table_total == 2
    assert report.queue_counts == report.status_summary_counts == report.status_table_counts
    assert not report.ok
    assert "status-mismatch: unit-alpha (queue=done, status=failed)" in report.errors
    assert "status-mismatch: unit-beta (queue=failed, status=done)" in report.errors

    exit_code = checker.main(["--root", str(root)])
    output = capsys.readouterr().out
    assert exit_code == 1
    assert "ERROR: status-mismatch: unit-alpha (queue=done, status=failed)" in output
    assert "ERROR: status-mismatch: unit-beta (queue=failed, status=done)" in output
    assert "errors=2" in output


def test_membership_mismatches_in_both_directions_and_duplicates_fail(tmp_path: Path) -> None:
    root = _build_snapshot(
        tmp_path / "membership",
        queue_units=[
            {"id": "only-in-queue", "status": "failed", "out": "artifacts/a.md"},
            {"id": "shared-unit", "status": "done", "out": "artifacts/shared.md"},
            {"id": "shared-unit", "status": "done", "out": "artifacts/shared.md"},
        ],
        status_rows=[
            ("shared-unit", "done"),
            ("only-in-status", "failed"),
            ("only-in-status", "failed"),
        ],
        summary_line="Units: 3 — done 1, failed 2",
        checkpoint_lines=["## 2026-09-05T00:00:00Z — shared-unit — done — ok"],
        artifacts=["artifacts/shared.md"],
    )

    report = checker.check_programme_status(root)
    assert not report.ok
    assert any(err.startswith("duplicate-queue-id: shared-unit") for err in report.errors)
    assert any(err.startswith("duplicate-status-id: only-in-status") for err in report.errors)
    assert "missing-in-status: only-in-queue (queue=failed)" in report.errors
    assert "missing-in-queue: only-in-status (status=failed)" in report.errors


def test_missing_artifact_fails_while_known_exceptions_are_distinguished(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    exceptions_root = _build_snapshot(
        tmp_path / "known-exceptions",
        queue_units=[
            {
                "id": "A-work-side-bundle",
                "status": "done",
                "out": "[LOCAL_HOME]/.codex/automations/research-program/artifacts/work-bundle/00-RUN-REPORT.md",
            },
            {
                "id": "A-work-side-bundle-refresh",
                "status": "done",
                "out": "[LOCAL_HOME]/.codex/automations/research-program/logs/work-bundle/00-RUN-REPORT-2.md",
            },
            {
                "id": "R1-normal",
                "status": "done",
                "out": "[LOCAL_HOME]/.codex/automations/research-program/artifacts/research/R1.md",
            },
        ],
        checkpoint_lines=[
            "## 2026-09-04T17:49:08Z — A-work-side-bundle — done — ok",
            "## 2026-09-04T18:02:38Z — A-work-side-bundle-refresh — done — ok",
            "## 2026-09-04T18:10:00Z — R1-normal — done — ok",
        ],
        artifacts=["artifacts/research/R1.md", "logs/work-bundle/00-RUN-REPORT-2.md"],
    )

    exit_code = checker.main(["--root", str(exceptions_root)])
    output = capsys.readouterr().out
    assert exit_code == 0
    assert (
        "KNOWN_EXCEPTION: withdrawn-report: A-work-side-bundle "
        "path=artifacts/work-bundle/00-RUN-REPORT.md "
        "(withdrawn from published work-bundle in b93f48f7)"
    ) in output
    assert (
        "KNOWN_EXCEPTION: published-under-logs: A-work-side-bundle-refresh "
        "path=logs/work-bundle/00-RUN-REPORT-2.md"
    ) in output
    assert (
        "artifacts_present=2 known_exceptions=2 checkpoint_completions=3 "
        "checkpoint_gaps=0 known_checkpoint_gaps=0 unexpected_checkpoint_gaps=0 errors=0" in output
    )

    missing_root = _build_snapshot(
        tmp_path / "missing-artifact",
        queue_units=[
            {
                "id": "R2-missing",
                "status": "done",
                "out": "[LOCAL_HOME]/.codex/automations/research-program/artifacts/research/R2-missing.md",
            },
            # Known exception unit ID pointing to a DIFFERENT missing path must still fail.
            {
                "id": "A-work-side-bundle",
                "status": "done",
                "out": "[LOCAL_HOME]/.codex/automations/research-program/artifacts/work-bundle/OTHER.md",
            },
            # Different unit pointing to the logs path must still fail.
            {
                "id": "Other-unit",
                "status": "done",
                "out": "[LOCAL_HOME]/.codex/automations/research-program/logs/work-bundle/00-RUN-REPORT-2.md",
            },
        ],
        checkpoint_lines=[
            "## 2026-09-04T18:00:00Z — R2-missing — done — ok",
            "## 2026-09-04T18:01:00Z — A-work-side-bundle — done — ok",
            "## 2026-09-04T18:02:00Z — Other-unit — done — ok",
        ],
    )

    exit_code = checker.main(["--root", str(missing_root)])
    output = capsys.readouterr().out
    assert exit_code == 1
    assert "ERROR: missing-artifact: R2-missing artifacts/research/R2-missing.md" in output
    assert "ERROR: missing-artifact: A-work-side-bundle artifacts/work-bundle/OTHER.md" in output
    assert "ERROR: missing-artifact: Other-unit logs/work-bundle/00-RUN-REPORT-2.md" in output
    assert "known_exceptions=0" in output
    assert "errors=3" in output


def test_published_under_logs_report_is_required(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    unit_id = "A-work-side-bundle-refresh"
    relative_path = "logs/work-bundle/00-RUN-REPORT-2.md"
    root = _build_snapshot(
        tmp_path / "logs-report",
        queue_units=[{"id": unit_id, "status": "done", "out": relative_path}],
        checkpoint_lines=[f"## 2026-09-04T18:02:38Z — {unit_id} — done — ok"],
        artifacts=[relative_path],
    )
    (root / relative_path).unlink()

    assert checker.main(["--root", str(root)]) == 1
    output = capsys.readouterr().out
    assert f"ERROR: missing-artifact: {unit_id} {relative_path}" in output
    assert "known_exceptions=0" in output


def test_append_only_completion_clears_advisory_checkpoint_gap(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _build_snapshot(
        tmp_path / "checkpoint-gap",
        queue_units=[
            {
                "id": "D-audit-Workflows--2026-09-23T22-11-13Z",
                "status": "done",
                "out": "[LOCAL_HOME]/.codex/automations/research-program/artifacts/audits/Workflows-2026-09-23.md",
            },
            {
                "id": "D3-unblock-sweep-2026-10-05T00",
                "status": "done",
                "out": "[LOCAL_HOME]/.codex/automations/research-program/artifacts/sweeps/D3-unblock-sweep-2026-10-05T00.md",
            },
        ],
        checkpoint_lines=[
            "## 2026-09-24T03:09:00Z — D-audit-Workflows--2026-09-23T22-11-13Z — fail — short draft",
            "## 2026-10-05T00:47:18Z — unblock — enqueued D3-unblock-sweep-2026-10-05T00",
        ],
        artifacts=[
            "artifacts/audits/Workflows-2026-09-23.md",
            "artifacts/sweeps/D3-unblock-sweep-2026-10-05T00.md",
        ],
    )

    before_code = checker.main(["--root", str(root)])
    before_out = capsys.readouterr().out
    assert before_code == 0
    assert (
        "ADVISORY: checkpoint-gap: D-audit-Workflows--2026-09-23T22-11-13Z "
        "path=artifacts/audits/Workflows-2026-09-23.md artifact=present "
        "checkpoint=missing-completion-event disposition=known-engine-owned"
    ) in before_out
    assert (
        "ADVISORY: checkpoint-gap: D3-unblock-sweep-2026-10-05T00 "
        "path=artifacts/sweeps/D3-unblock-sweep-2026-10-05T00.md artifact=present "
        "checkpoint=missing-completion-event disposition=known-engine-owned"
    ) in before_out
    assert (
        "checkpoint_completions=0 checkpoint_gaps=2 "
        "known_checkpoint_gaps=2 unexpected_checkpoint_gaps=0 errors=0"
    ) in before_out

    # Strict advisory mode fails while gaps remain open.
    assert checker.main(["--root", str(root), "--fail-on-advisories"]) == 1
    capsys.readouterr()

    # Append a matching append-only completion event for one unit.
    checkpoint_path = root / "CHECKPOINT.md"
    with checkpoint_path.open("a", encoding="utf-8") as handle:
        handle.write(
            "## 2026-10-12T00:00:00Z — D-audit-Workflows--2026-09-23T22-11-13Z — done — "
            "accepted on review\n"
        )

    after_one_code = checker.main(["--root", str(root)])
    after_one_out = capsys.readouterr().out
    assert after_one_code == 0
    assert "D-audit-Workflows--2026-09-23T22-11-13Z" not in after_one_out
    assert "ADVISORY: checkpoint-gap: D3-unblock-sweep-2026-10-05T00" in after_one_out
    assert (
        "checkpoint_completions=1 checkpoint_gaps=1 "
        "known_checkpoint_gaps=1 unexpected_checkpoint_gaps=0 errors=0"
    ) in after_one_out

    # Append completion for the second unit; all advisories disappear.
    with checkpoint_path.open("a", encoding="utf-8") as handle:
        handle.write(
            "## 2026-10-12T00:05:00Z — D3-unblock-sweep-2026-10-05T00 — done — "
            "owner session accepted\n"
        )

    after_both_code = checker.main(["--root", str(root), "--fail-on-advisories"])
    after_both_out = capsys.readouterr().out
    assert after_both_code == 0
    assert "ADVISORY:" not in after_both_out
    assert (
        "checkpoint_completions=2 checkpoint_gaps=0 "
        "known_checkpoint_gaps=0 unexpected_checkpoint_gaps=0 errors=0"
    ) in after_both_out


def test_invalidated_completion_stays_advisory_until_recompleted(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _build_snapshot(
        tmp_path / "invalidated",
        queue_units=[
            {"id": "A-verify-Sample", "status": "done", "out": "artifacts/dossiers/Sample.md"},
        ],
        checkpoint_lines=[
            "## 2026-09-04T17:31:21Z — A-verify-Sample — done — first pass",
            "## 2026-09-04T22:42:09Z — A-verify-Sample — completion invalidated: failed offload",
        ],
        artifacts=["artifacts/dossiers/Sample.md"],
    )

    assert checker.main(["--root", str(root)]) == 0
    output = capsys.readouterr().out
    assert (
        "ADVISORY: checkpoint-gap: A-verify-Sample path=artifacts/dossiers/Sample.md "
        "artifact=present checkpoint=invalidated-without-recompletion "
        "disposition=unexpected-checkpoint-gap"
    ) in output

    with (root / "CHECKPOINT.md").open("a", encoding="utf-8") as handle:
        handle.write("## 2026-09-04T23:07:21Z — A-verify-Sample — done — validated\n")

    assert checker.main(["--root", str(root), "--fail-on-advisories"]) == 0
    cleared = capsys.readouterr().out
    assert "ADVISORY:" not in cleared
    assert (
        "checkpoint_completions=1 checkpoint_gaps=0 "
        "known_checkpoint_gaps=0 unexpected_checkpoint_gaps=0 errors=0"
    ) in cleared


def test_diagnostics_report_only_safe_ids_and_relative_paths(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _build_snapshot(
        tmp_path / "safe-output",
        queue_units=[
            {
                "id": "unit-safe-gap",
                "status": "done",
                "out": "/Users/SYNTHETIC_USER/.codex/automations/research-program/artifacts/audits/sample.md",
                "title": "SYNTHETIC_TITLE_SECRET",
                "summary": "ghp_SYNTHETIC_SUMMARY_TOKEN",
            },
            {
                "id": "unit-unmapped",
                "status": "done",
                "out": "/Users/SYNTHETIC_USER/private/secret-report.md",
                "title": "SYNTHETIC_PRIVATE_TITLE",
            },
        ],
        checkpoint_lines=[
            "## 2026-09-04T18:00:00Z — unit-safe-gap — fail — /Users/SYNTHETIC_USER/clones/Repo ghp_SYNTHETIC_CP",
        ],
        artifacts=["artifacts/audits/sample.md"],
    )

    exit_code = checker.main(["--root", str(root)])
    output = capsys.readouterr().out
    assert exit_code == 1
    assert "unit-safe-gap" in output
    assert "path=artifacts/audits/sample.md" in output
    assert "ERROR: missing-artifact: unit-unmapped (unmapped output path)" in output
    for forbidden in (
        "SYNTHETIC_USER",
        "SYNTHETIC_TITLE_SECRET",
        "SYNTHETIC_SUMMARY_TOKEN",
        "SYNTHETIC_PRIVATE_TITLE",
        "SYNTHETIC_CP",
        "secret-report.md",
        str(tmp_path),
    ):
        assert forbidden not in output


def test_symlinks_and_malformed_inputs_fail_closed(tmp_path: Path) -> None:
    real_target = tmp_path / "outside.md"
    real_target.write_text("outside\n", encoding="utf-8")

    # Symlinked root fails closed.
    linked_root = tmp_path / "linked-root"
    linked_root.symlink_to(tmp_path, target_is_directory=True)
    report = checker.check_programme_status(linked_root)
    assert not report.ok
    assert any("symlink" in err for err in report.errors)

    # Symlinked artifact fails closed.
    root = _build_snapshot(
        tmp_path / "symlink-artifact",
        queue_units=[{"id": "unit-link", "status": "done", "out": "artifacts/linked.md"}],
        checkpoint_lines=["## 2026-09-04T18:00:00Z — unit-link — done — ok"],
    )
    (root / "artifacts").mkdir(parents=True)
    (root / "artifacts" / "linked.md").symlink_to(real_target)
    link_report = checker.check_programme_status(root)
    assert not link_report.ok
    assert (
        "unsafe-artifact-path: unit-link artifacts/linked.md (symlinks are not allowed)"
        in link_report.errors
    )

    # Duplicate JSON keys and invalid STATUS summary fail closed.
    malformed = tmp_path / "malformed"
    malformed.mkdir()
    (malformed / "queue.jsonl").write_text(
        '{"id": "u1", "id": "u2", "status": "done"}\n', encoding="utf-8"
    )
    (malformed / "STATUS.md").write_text("# STATUS\n", encoding="utf-8")
    (malformed / "CHECKPOINT.md").write_text("", encoding="utf-8")
    bad_report = checker.check_programme_status(malformed)
    assert not bad_report.ok
    assert any("invalid JSON record" in err for err in bad_report.errors)
    assert "STATUS.md: missing Units summary line" in bad_report.errors
    assert "STATUS.md: missing unit status table" in bad_report.errors

    # Non-regular file (FIFO) in artifact path fails closed without hanging.
    fifo_root = _build_snapshot(
        tmp_path / "fifo-artifact",
        queue_units=[{"id": "unit-fifo", "status": "done", "out": "artifacts/pipe.md"}],
        checkpoint_lines=["## 2026-09-04T18:00:00Z — unit-fifo — done — ok"],
    )
    (fifo_root / "artifacts").mkdir(parents=True)
    os.mkfifo(fifo_root / "artifacts" / "pipe.md")
    fifo_report = checker.check_programme_status(fifo_root)
    assert not fifo_report.ok
    assert (
        "unsafe-artifact-path: unit-fifo artifacts/pipe.md (not a regular file)"
        in fifo_report.errors
    )

    # STATUS summary/table internal disagreement fails closed.
    mismatch_root = _build_snapshot(
        tmp_path / "summary-mismatch",
        queue_units=[{"id": "u-one", "status": "done", "out": "artifacts/u-one.md"}],
        summary_line="Units: 2 — done 1, failed 1",
        checkpoint_lines=["## 2026-09-04T18:00:00Z — u-one — done — ok"],
        artifacts=["artifacts/u-one.md"],
    )
    mismatch_report = checker.check_programme_status(mismatch_root)
    assert not mismatch_report.ok
    assert "status-table-total-mismatch: summary=2 table=1" in mismatch_report.errors
    assert "totals-mismatch: queue=1 status_summary=2" in mismatch_report.errors


REFRESH_UNIT = "A-work-side-bundle-refresh"
REFRESH_PATH = "logs/work-bundle/00-RUN-REPORT-2.md"


def _unexpected_live_snapshot_errors(errors: list[str], *, refresh_present: bool) -> list[str]:
    """Return live-snapshot errors that this test (not the publisher) owns.

    The scheduled research-program publisher commits done queue rows whose
    artifacts stay on the engine host (for example ``artifacts/forward/*``).
    Those ``missing-artifact`` rows are reported by the main-push advisory in
    publication-guard.yml; pinning them here made every unrelated pull request
    fail whenever the publisher ran. Every other error kind is still owned here.
    """
    refresh_error = f"missing-artifact: {REFRESH_UNIT} {REFRESH_PATH}"
    unexpected = []
    for error in errors:
        kind, _, detail = error.partition(": ")
        unit_id, _, rel_path = detail.partition(" ")
        unpublished = (
            kind == "missing-artifact"
            and checker.SAFE_UNIT_ID.fullmatch(unit_id) is not None
            and rel_path != ""
            and " " not in rel_path
            and not rel_path.startswith("(")
        )
        if not unpublished:
            unexpected.append(error)
    if (refresh_error in errors) == refresh_present:
        unexpected.append(f"refresh-artifact-state: present={refresh_present}")
    return unexpected


def test_live_snapshot_tolerates_unpublished_publisher_artifacts() -> None:
    # Errors printed by Python CI on sync PR #797 (run 51906130370).
    ci_errors = [
        f"missing-artifact: {REFRESH_UNIT} {REFRESH_PATH}",
        "missing-artifact: D5-forward-Counter_Risk--2026-12-24T21-33-22Z "
        "artifacts/forward/Counter_Risk-2026-12-24-DIRECTION.md",
        "missing-artifact: D5-forward-Orchestrator--2026-12-25T02-24-17Z "
        "artifacts/forward/Orchestrator-2026-12-25-DIRECTION.md",
    ]
    assert _unexpected_live_snapshot_errors(ci_errors, refresh_present=False) == []
    # The refresh report must still match the checkout either way.
    assert _unexpected_live_snapshot_errors(ci_errors, refresh_present=True) == [
        "refresh-artifact-state: present=True"
    ]
    assert _unexpected_live_snapshot_errors([], refresh_present=False) == [
        "refresh-artifact-state: present=False"
    ]
    # Structural errors are never tolerated.
    for structural in (
        "status-counts-mismatch: queue=done=1 status_summary=done=2",
        "missing-artifact: u1 (absolute output path)",
        "unsafe-artifact-path: u1 artifacts/u1.md (symlink)",
    ):
        assert _unexpected_live_snapshot_errors([structural], refresh_present=True) == [structural]


def test_real_published_snapshot_is_consistent_and_read_only() -> None:
    published_root = REPO_ROOT / "research-program"
    refresh_unit = REFRESH_UNIT
    refresh_path = REFRESH_PATH
    # A checkout omits the engine logs that can accompany a retained snapshot.
    refresh_present = (published_root / refresh_path).is_file()
    watched_files = [
        published_root / "STATUS.md",
        published_root / "queue.jsonl",
        published_root / "CHECKPOINT.md",
        REPO_ROOT / ".github" / "workflows" / "publication-guard.yml",
        REPO_ROOT / "scripts" / "check_publication_safety.py",
    ]
    before = {path: hashlib.sha256(path.read_bytes()).hexdigest() for path in watched_files}
    clean_env = {
        key: value
        for key, value in os.environ.items()
        if not key.startswith(("COVERAGE_", "COV_CORE_"))
    }

    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "check_programme_status.py")],
        cwd=REPO_ROOT,
        env=clean_env,
        capture_output=True,
        text=True,
        check=False,
    )

    assert not proc.stderr
    output = proc.stdout
    printed_errors = [
        line.removeprefix("ERROR: ") for line in output.splitlines() if line.startswith("ERROR:")
    ]
    assert proc.returncode == int(bool(printed_errors)), output
    assert _unexpected_live_snapshot_errors(printed_errors, refresh_present=refresh_present) == []

    # Reports known exceptions distinctly with safe relative paths.
    assert (
        "KNOWN_EXCEPTION: withdrawn-report: A-work-side-bundle "
        "path=artifacts/work-bundle/00-RUN-REPORT.md"
    ) in output
    refresh_label = f"KNOWN_EXCEPTION: published-under-logs: {refresh_unit} path={refresh_path}"
    assert (refresh_label in output) == refresh_present

    # Output contains only safe unit IDs and relative paths (no host or local-home prefixes).
    for forbidden in ("/Users/", "[LOCAL_HOME]", "[LOCAL_WORKSPACE]", str(REPO_ROOT)):
        assert forbidden not in output

    # Report structure agrees across queue and STATUS and keeps any open checkpoint gaps visible.
    report = checker.check_programme_status(published_root)
    assert report.errors == printed_errors
    assert (
        report.queue_total
        == report.queue_unique_ids
        == report.status_summary_total
        == report.status_table_total
        == report.status_unique_ids
        > 0
    )
    assert report.queue_counts == report.status_summary_counts == report.status_table_counts
    for gap in report.checkpoint_gaps:
        assert checker.SAFE_UNIT_ID.fullmatch(gap.unit_id)
        assert gap.relative_path is not None
        disposition = "known-engine-owned" if gap.known else "unexpected-checkpoint-gap"
        assert (
            f"ADVISORY: checkpoint-gap: {gap.unit_id} path={gap.relative_path} "
            f"artifact={gap.artifact_state}"
        ) in output
        assert f"disposition={disposition}" in output

    # Checker leaves the published tree and publication gate unchanged.
    after = {path: hashlib.sha256(path.read_bytes()).hexdigest() for path in watched_files}
    assert after == before


def test_queue_and_status_summary_edge_cases_and_malformed_tables(tmp_path: Path) -> None:
    # Empty 0-unit snapshot passes cleanly.
    empty_root = _build_snapshot(
        tmp_path / "empty-snapshot",
        queue_units=[],
        status_rows=[],
        summary_line="Units: 0",
        checkpoint_lines=[],
    )
    empty_report = checker.check_programme_status(empty_root)
    assert empty_report.ok
    assert empty_report.queue_total == empty_report.queue_unique_ids == 0
    assert empty_report.status_summary_total == empty_report.status_table_total == 0
    assert "errors=0" in checker.format_report(empty_report)

    # Zero-count summary bucket normalizes cleanly against queue and table counts.
    zero_bucket_root = _build_snapshot(
        tmp_path / "zero-bucket",
        queue_units=[{"id": "u-done", "status": "done", "out": "artifacts/research/u-done.md"}],
        summary_line="Units: 1 — done 1, failed 0",
        checkpoint_lines=["## 2026-09-05T00:00:00Z — u-done — done — ok"],
        artifacts=["artifacts/research/u-done.md"],
    )
    assert checker.check_programme_status(zero_bucket_root).ok

    # Direct queue-vs-STATUS summary count divergence fails even when table is absent.
    no_table_root = tmp_path / "no-table"
    no_table_root.mkdir()
    (no_table_root / "queue.jsonl").write_text(
        '{"id": "u1", "status": "done", "out": "artifacts/u1.md"}\n'
        '{"id": "u2", "status": "failed", "out": "artifacts/u2.md"}\n',
        encoding="utf-8",
    )
    (no_table_root / "STATUS.md").write_text(
        "# STATUS\n\nUnits: 2 — done 2\n",
        encoding="utf-8",
    )
    (no_table_root / "CHECKPOINT.md").write_text(
        "## 2026-09-05T00:00:00Z — u1 — done — ok\n",
        encoding="utf-8",
    )
    (no_table_root / "artifacts").mkdir()
    (no_table_root / "artifacts" / "u1.md").write_text("ok\n", encoding="utf-8")
    no_table_report = checker.check_programme_status(no_table_root)
    assert not no_table_report.ok
    assert "STATUS.md: missing unit status table" in no_table_report.errors
    assert (
        "status-counts-mismatch: queue=done=1,failed=1 status_summary=done=2"
        in no_table_report.errors
    )

    # Duplicate summary line, malformed summary buckets, duplicate bucket, and sum mismatch.
    bad_summary = tmp_path / "bad-summary"
    bad_summary.mkdir()
    (bad_summary / "queue.jsonl").write_text("", encoding="utf-8")
    (bad_summary / "STATUS.md").write_text(
        "\n".join(
            [
                "Units: 3 — done 1, done 1, badtoken",
                "Units: 3 — done 3",
                "| id | status |",
                "|---|",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    (bad_summary / "CHECKPOINT.md").write_text("", encoding="utf-8")
    bad_summary_report = checker.check_programme_status(bad_summary)
    assert not bad_summary_report.ok
    assert "STATUS.md:1: duplicate status bucket done" in bad_summary_report.errors
    assert "STATUS.md:1: malformed status count in Units summary" in bad_summary_report.errors
    assert "STATUS.md:2: duplicate Units summary line" in bad_summary_report.errors
    assert "STATUS.md:4: invalid unit status table separator" in bad_summary_report.errors

    # Malformed Units line, missing breakdown for non-zero total, duplicate header/table, and bad rows.
    bad_table = tmp_path / "bad-table"
    bad_table.mkdir()
    (bad_table / "queue.jsonl").write_text(
        "\n"
        '["not-an-object"]\n'
        '{"id": "u-nan", "status": "done", "score": NaN}\n'
        '{"id": "bad id SECRET_ID", "status": "done"}\n'
        '{"id": "u-bad-status", "status": "bad status SECRET_STATUS"}\n',
        encoding="utf-8",
    )
    (bad_table / "STATUS.md").write_text(
        "\n".join(
            [
                "Units: 2",
                "| id | id | status |",
                "| id | status |",
                "|---|---|",
                "| only-one-cell |",
                "| bad row id SECRET_ROW | done |",
                "| valid-id | bad row status SECRET_ROW_STATUS |",
                "",
                "| id | status |",
                "|---|---|",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    (bad_table / "CHECKPOINT.md").write_text("", encoding="utf-8")
    bad_table_report = checker.check_programme_status(bad_table)
    assert not bad_table_report.ok
    assert "queue.jsonl:2: expected JSON object" in bad_table_report.errors
    assert "queue.jsonl:3: invalid JSON record" in bad_table_report.errors
    assert "queue.jsonl:4: invalid or missing unit id" in bad_table_report.errors
    assert "queue.jsonl:5: u-bad-status: invalid or missing unit status" in bad_table_report.errors
    assert "STATUS.md:1: Units summary missing status breakdown" in bad_table_report.errors
    assert "STATUS.md:2: duplicate id or status column in table header" in bad_table_report.errors
    assert "STATUS.md:9: duplicate unit status table" in bad_table_report.errors
    assert "STATUS.md:5: malformed unit table row" in bad_table_report.errors
    assert "STATUS.md:6: invalid or missing unit id" in bad_table_report.errors
    assert "STATUS.md:7: valid-id: invalid or missing unit status" in bad_table_report.errors
    rendered = checker.format_report(bad_table_report)
    for secret in ("SECRET_ID", "SECRET_STATUS", "SECRET_ROW", "SECRET_ROW_STATUS"):
        assert secret not in rendered

    # Missing table separator and malformed Units summary line.
    no_sep = tmp_path / "no-sep"
    no_sep.mkdir()
    (no_sep / "queue.jsonl").write_text("", encoding="utf-8")
    (no_sep / "STATUS.md").write_text("Units: not-a-number\n| id | status |\n", encoding="utf-8")
    (no_sep / "CHECKPOINT.md").write_text("", encoding="utf-8")
    no_sep_report = checker.check_programme_status(no_sep)
    assert "STATUS.md:1: malformed Units summary line" in no_sep_report.errors
    assert "STATUS.md: missing unit status table separator" in no_sep_report.errors

    # Summary bucket sum mismatch with valid table.
    sum_mismatch = _build_snapshot(
        tmp_path / "sum-mismatch",
        queue_units=[{"id": "u1", "status": "done", "out": "artifacts/u1.md"}],
        summary_line="Units: 2 — done 1",
        checkpoint_lines=["## 2026-09-05T00:00:00Z — u1 — done — ok"],
        artifacts=["artifacts/u1.md"],
    )
    sum_report = checker.check_programme_status(sum_mismatch)
    assert "status-summary-mismatch: Units total=2 sum(buckets)=1" in sum_report.errors


@pytest.mark.parametrize("path", ["artifacts/project/logs/report.md", "artifacts/logs/report.md"])
def test_canonical_output_path_keeps_nested_logs(path: str) -> None:
    assert checker.normalize_output_path(path) == (path, None)


def test_output_path_normalization_safe_labels_and_unreadable_required_files(
    tmp_path: Path,
) -> None:
    assert checker.safe_unit_label("good-id_1.0") == "good-id_1.0"
    assert checker.safe_unit_label("bad id/secret") == "<unsafe-unit-id>"
    assert checker.safe_status_label("done") == "done"
    assert checker.safe_status_label("bad status") == "<invalid-status>"

    assert checker.normalize_output_path(None) == (None, "missing output path")
    assert checker.normalize_output_path("   ") == (None, "missing output path")
    assert checker.normalize_output_path("artifacts/bad\\path.md") == (None, "invalid output path")
    assert checker.normalize_output_path("artifacts/bad\npath.md") == (None, "invalid output path")
    assert checker.normalize_output_path("/tmp/other/artifacts/r.md") == ("artifacts/r.md", None)
    assert checker.normalize_output_path("/tmp/other/logs/r.md") == ("logs/r.md", None)
    assert checker.normalize_output_path("C:/private/secret.md") == (None, "unmapped output path")
    assert checker.normalize_output_path("STATUS.md") == (None, "unmapped output path")
    assert checker.normalize_output_path(
        "[LOCAL_HOME]/.codex/automations/research-program/STATUS.md"
    ) == (None, "unmapped output path")
    assert checker.normalize_output_path("artifacts/../STATUS.md") == (
        None,
        "invalid relative output path",
    )

    # Missing required files fail closed across queue, STATUS, and CHECKPOINT.
    empty_dir = tmp_path / "missing-files"
    empty_dir.mkdir()
    missing_report = checker.check_programme_status(empty_dir)
    assert not missing_report.ok
    assert "queue.jsonl: required file is missing" in missing_report.errors
    assert "STATUS.md: required file is missing" in missing_report.errors
    assert "CHECKPOINT.md: required file is missing" in missing_report.errors

    # Symlinked required file and invalid UTF-8 required file fail closed.
    bad_files = tmp_path / "bad-files"
    bad_files.mkdir()
    outside = tmp_path / "outside.txt"
    outside.write_text("outside\n", encoding="utf-8")
    (bad_files / "queue.jsonl").symlink_to(outside)
    (bad_files / "STATUS.md").write_bytes(b"\xff\xfe\xfd")
    (bad_files / "CHECKPOINT.md").write_text("", encoding="utf-8")
    bad_files_report = checker.check_programme_status(bad_files)
    assert "queue.jsonl: symlinks are not allowed" in bad_files_report.errors
    assert "STATUS.md: cannot read UTF-8 file" in bad_files_report.errors


def test_known_exception_without_checkpoint_and_checkpoint_timestamps(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _build_snapshot(
        tmp_path / "exception-and-timestamps",
        queue_units=[
            {
                "id": "A-work-side-bundle",
                "status": "done",
                "out": "[LOCAL_HOME]/.codex/automations/research-program/artifacts/work-bundle/00-RUN-REPORT.md",
            },
            {
                "id": "A-verify-Sample",
                "status": "done",
                "out": "artifacts/dossiers/Sample.md",
            },
        ],
        checkpoint_lines=[
            "## not-a-timestamp — A-work-side-bundle — done — ignored",
            "## 2026-09-04T17:00:00Z — bad id — done — ignored",
            "## 2026-09-04T17:31:21Z — A-verify-Sample — done — first pass",
            "## 2026-09-04T22:42:09Z — A-verify-Sample — completion invalidated: failed offload",
            "## 2026-09-04T23:07:21Z — A-verify-Sample — done — validated",
        ],
        artifacts=["artifacts/dossiers/Sample.md"],
    )

    history = checker.load_checkpoint(root)
    assert history.completed_ids == {"A-verify-Sample"}
    assert history.completed_timestamps == {"A-verify-Sample": "2026-09-04T23:07:21Z"}
    assert not history.invalidated_ids

    exit_code = checker.main(["--root", str(root)])
    output = capsys.readouterr().out
    assert exit_code == 0
    assert (
        "KNOWN_EXCEPTION: withdrawn-report: A-work-side-bundle "
        "path=artifacts/work-bundle/00-RUN-REPORT.md"
    ) in output
    assert (
        "ADVISORY: checkpoint-gap: A-work-side-bundle "
        "path=artifacts/work-bundle/00-RUN-REPORT.md "
        "artifact=known-exception:withdrawn-report "
        "checkpoint=missing-completion-event disposition=unexpected-checkpoint-gap"
    ) in output
    assert (
        "known_exceptions=1 checkpoint_completions=1 checkpoint_gaps=1 "
        "known_checkpoint_gaps=0 unexpected_checkpoint_gaps=1 errors=0"
    ) in output


def test_five_known_checkpoint_gaps_distinguished_from_unexpected_gaps(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    expected_known_ids = [
        "D-audit-Counter_Risk--2026-09-23T22-11-15Z",
        "D-audit-Fine-Art-Archive--2026-09-23T09-11-19Z",
        "D-audit-Workflows--2026-09-23T22-11-13Z",
        "D-audit-Workflows--2026-09-27T05-11-48Z",
        "D3-unblock-sweep-2026-10-05T00",
    ]
    assert frozenset(expected_known_ids) == checker.KNOWN_CHECKPOINT_GAPS

    queue_units: list[dict[str, object]] = [
        {
            "id": unit_id,
            "status": "done",
            "out": f"[LOCAL_HOME]/.codex/automations/research-program/artifacts/audits/{index}.md",
        }
        for index, unit_id in enumerate(expected_known_ids)
    ]
    queue_units.append(
        {
            "id": "D-audit-New-Gap--2026-12-18T00-00-00Z",
            "status": "done",
            "out": "[LOCAL_HOME]/.codex/automations/research-program/artifacts/audits/new.md",
        }
    )
    artifacts = [f"artifacts/audits/{index}.md" for index in range(len(expected_known_ids))] + [
        "artifacts/audits/new.md"
    ]
    root = _build_snapshot(
        tmp_path / "known-vs-unexpected-gaps",
        queue_units=queue_units,
        checkpoint_lines=[],
        artifacts=artifacts,
    )

    report = checker.check_programme_status(root)
    assert report.ok
    assert [gap.unit_id for gap in report.checkpoint_gaps if gap.known] == sorted(
        expected_known_ids
    )
    assert [gap.unit_id for gap in report.checkpoint_gaps if not gap.known] == [
        "D-audit-New-Gap--2026-12-18T00-00-00Z"
    ]

    exit_code = checker.main(["--root", str(root)])
    output = capsys.readouterr().out
    assert exit_code == 0
    for unit_id in expected_known_ids:
        assert f"ADVISORY: checkpoint-gap: {unit_id}" in output
        assert "disposition=known-engine-owned" in output
    assert (
        "ADVISORY: checkpoint-gap: D-audit-New-Gap--2026-12-18T00-00-00Z "
        "path=artifacts/audits/new.md artifact=present "
        "checkpoint=missing-completion-event disposition=unexpected-checkpoint-gap"
    ) in output
    assert (
        "checkpoint_gaps=6 known_checkpoint_gaps=5 unexpected_checkpoint_gaps=1 errors=0" in output
    )


def test_actions_summary_shows_new_error_when_exit_code_stays_one(tmp_path: Path) -> None:
    refresh_id = "A-work-side-bundle-refresh"
    refresh_log = "logs/work-bundle/00-RUN-REPORT-2.md"
    sweep_id = "QX-002-sweep"
    sweep = "artifacts/research/QX-002-sweep.md"
    published_path = "[LOCAL_HOME]/.codex/automations/research-program"
    root = _build_snapshot(
        tmp_path / "snapshot",
        queue_units=[
            {"id": refresh_id, "status": "done", "out": f"{published_path}/{refresh_log}"},
            {"id": sweep_id, "status": "done", "out": f"{published_path}/{sweep}"},
        ],
        artifacts=[sweep],
    )
    initial = tmp_path / "initial-summary"
    after = tmp_path / "changed-summary"

    assert checker.main(["--root", str(root), "--github-summary", str(initial)]) == 1
    (root / sweep).unlink()
    assert checker.main(["--root", str(root), "--github-summary", str(after)]) == 1

    before_summary = initial.read_text()
    after_summary = after.read_text()
    for summary in (before_summary, after_summary):
        assert "Checker exit status: 1" in summary
        assert f"ERROR: missing-artifact: {refresh_id} {refresh_log}" in summary
    assert "errors=1" in before_summary
    assert f"ERROR: missing-artifact: {sweep_id} {sweep}" not in before_summary
    assert f"ERROR: missing-artifact: {sweep_id} {sweep}" in after_summary
    assert "errors=2" in after_summary
