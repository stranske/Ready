"""Read-only consistency checker for the published research-program tree.

Compares totals, unique unit ID membership, and per-ID states between
``queue.jsonl`` and ``STATUS.md``, and reports done-unit artifact presence and
``CHECKPOINT.md`` completion evidence. Diagnostics report only safe unit IDs
and relative paths under the published root.
"""

from __future__ import annotations

import argparse
import html
import json
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ROOT = REPO_ROOT / "research-program"

SAFE_UNIT_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
SAFE_STATUS = re.compile(r"^[A-Za-z][A-Za-z0-9_-]*$")
SAFE_RELATIVE_PATH = re.compile(r"^[A-Za-z0-9._-]+(?:/[A-Za-z0-9._-]+)*$")
ISO_TIMESTAMP = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$")
SUMMARY_LINE = re.compile(r"^Units:\s*(\d+)(?:\s+—\s+(.+))?$")
SUMMARY_BUCKET = re.compile(r"^([A-Za-z][A-Za-z0-9_-]*)\s+(\d+)$")
SEPARATOR_CELL = re.compile(r"^:?-{3,}:?$")


@dataclass(frozen=True)
class KnownOutputException:
    unit_id: str
    relative_path: str
    category: str
    reason: str


KNOWN_OUTPUT_EXCEPTIONS: dict[tuple[str, str], KnownOutputException] = {
    (
        "A-work-side-bundle",
        "artifacts/work-bundle/00-RUN-REPORT.md",
    ): KnownOutputException(
        unit_id="A-work-side-bundle",
        relative_path="artifacts/work-bundle/00-RUN-REPORT.md",
        category="withdrawn-report",
        reason="withdrawn from published work-bundle in b93f48f7",
    ),
    (
        "A-work-side-bundle-refresh",
        "logs/work-bundle/00-RUN-REPORT-2.md",
    ): KnownOutputException(
        unit_id="A-work-side-bundle-refresh",
        relative_path="logs/work-bundle/00-RUN-REPORT-2.md",
        category="published-under-logs",
        reason="report recorded under logs/ outside the mirrored artifacts/ tree",
    ),
}

KNOWN_CHECKPOINT_GAPS: frozenset[str] = frozenset(
    {
        "D-audit-Fine-Art-Archive--2026-09-23T09-11-19Z",
        "D-audit-Workflows--2026-09-23T22-11-13Z",
        "D-audit-Counter_Risk--2026-09-23T22-11-15Z",
        "D-audit-Workflows--2026-09-27T05-11-48Z",
        "D3-unblock-sweep-2026-10-05T00",
    }
)


@dataclass(frozen=True)
class QueueUnit:
    unit_id: str
    status: str
    out: object
    line_number: int


@dataclass(frozen=True)
class QueueData:
    total_records: int
    units: dict[str, QueueUnit]
    counts: Counter[str]
    errors: list[str]


@dataclass(frozen=True)
class StatusData:
    summary_total: int | None
    summary_counts: Counter[str]
    table_total: int
    table_statuses: dict[str, str]
    table_counts: Counter[str]
    errors: list[str]


@dataclass(frozen=True)
class CheckpointHistory:
    completed_ids: set[str]
    completed_timestamps: dict[str, str]
    invalidated_ids: set[str]
    errors: list[str]


@dataclass(frozen=True)
class CheckpointGap:
    unit_id: str
    relative_path: str | None
    artifact_state: str
    invalidated: bool
    known: bool = False


@dataclass(frozen=True)
class ProgrammeStatusReport:
    queue_total: int
    queue_unique_ids: int
    queue_counts: Counter[str]
    status_summary_total: int | None
    status_summary_counts: Counter[str]
    status_table_total: int
    status_unique_ids: int
    status_table_counts: Counter[str]
    done_total: int
    done_artifacts_present: int
    done_checkpoints_present: int
    errors: list[str]
    known_exceptions: list[KnownOutputException]
    checkpoint_gaps: list[CheckpointGap]

    @property
    def ok(self) -> bool:
        return not self.errors


def safe_unit_label(unit_id: str) -> str:
    """Return unit_id only when it matches the safe identifier grammar."""
    if SAFE_UNIT_ID.fullmatch(unit_id):
        return unit_id
    return "<unsafe-unit-id>"


def safe_status_label(status: str) -> str:
    """Return status only when it matches the safe status token grammar."""
    if SAFE_STATUS.fullmatch(status):
        return status
    return "<invalid-status>"


def normalize_output_path(raw_out: object) -> tuple[str | None, str | None]:
    """Normalize a queue ``out`` field to a safe relative POSIX path under root."""
    if not isinstance(raw_out, str) or not raw_out.strip():
        return None, "missing output path"
    if (
        raw_out != raw_out.strip()
        or "\\" in raw_out
        or any(ord(ch) < 32 or ord(ch) == 127 for ch in raw_out)
    ):
        return None, "invalid output path"

    if raw_out.startswith(("artifacts/", "logs/")):
        candidate = raw_out
        posix = PurePosixPath(candidate)
        if (
            not candidate
            or posix.is_absolute()
            or ".." in posix.parts
            or "." in posix.parts
            or posix.as_posix() != candidate
            or not SAFE_RELATIVE_PATH.fullmatch(candidate)
        ):
            return None, "invalid relative output path"
        if len(posix.parts) < 2 or posix.parts[0] not in {"artifacts", "logs"}:
            return None, "unmapped output path"
        return candidate, None

    if "/research-program/" in raw_out:
        candidate = raw_out.rsplit("/research-program/", 1)[1]
    elif "/artifacts/" in raw_out:
        candidate = "artifacts/" + raw_out.rsplit("/artifacts/", 1)[1]
    elif "/logs/" in raw_out:
        candidate = "logs/" + raw_out.rsplit("/logs/", 1)[1]
    elif raw_out.startswith(("/", "~", "[LOCAL_HOME]", "[LOCAL_WORKSPACE]")) or (
        len(raw_out) >= 2 and raw_out[1] == ":"
    ):
        return None, "unmapped output path"
    else:
        candidate = raw_out

    posix = PurePosixPath(candidate)
    if (
        not candidate
        or posix.is_absolute()
        or ".." in posix.parts
        or "." in posix.parts
        or posix.as_posix() != candidate
        or not SAFE_RELATIVE_PATH.fullmatch(candidate)
    ):
        return None, "invalid relative output path"
    if len(posix.parts) < 2 or posix.parts[0] not in {"artifacts", "logs"}:
        return None, "unmapped output path"
    return candidate, None


def _reject_non_finite(token: str) -> object:
    raise ValueError(f"non-finite JSON constant: {token}")


def _unique_json_object(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def _inspect_relative_file(root: Path, relative_path: str) -> tuple[Path | None, str | None]:
    """Validate that no component is a symlink and return regular file path if present."""
    posix = PurePosixPath(relative_path)
    current = root
    for part in posix.parts:
        current = current / part
        if current.is_symlink():
            return None, "symlinks are not allowed"
    if not current.exists():
        return None, None
    if not current.is_file():
        return None, "not a regular file"
    return current, None


def _read_required_text(root: Path, relative_path: str) -> tuple[str | None, str | None]:
    path, error = _inspect_relative_file(root, relative_path)
    if error is not None:
        return None, f"{relative_path}: {error}"
    if path is None:
        return None, f"{relative_path}: required file is missing"
    try:
        return path.read_text(encoding="utf-8"), None
    except (OSError, UnicodeError):
        return None, f"{relative_path}: cannot read UTF-8 file"


def load_queue(root: Path) -> QueueData:
    """Parse ``queue.jsonl`` without mutating the tree or echoing raw record text."""
    text, read_error = _read_required_text(root, "queue.jsonl")
    if read_error is not None or text is None:
        return QueueData(0, {}, Counter(), [read_error or "queue.jsonl: unreadable"])

    units: dict[str, QueueUnit] = {}
    counts: Counter[str] = Counter()
    errors: list[str] = []
    total_records = 0

    for line_number, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        total_records += 1
        try:
            record = json.loads(
                line,
                object_pairs_hook=_unique_json_object,
                parse_constant=_reject_non_finite,
            )
        except ValueError:
            errors.append(f"queue.jsonl:{line_number}: invalid JSON record")
            continue
        if not isinstance(record, dict):
            errors.append(f"queue.jsonl:{line_number}: expected JSON object")
            continue

        raw_id = record.get("id")
        raw_status = record.get("status")
        if not isinstance(raw_id, str) or not SAFE_UNIT_ID.fullmatch(raw_id):
            errors.append(f"queue.jsonl:{line_number}: invalid or missing unit id")
            continue
        if not isinstance(raw_status, str) or not SAFE_STATUS.fullmatch(raw_status):
            errors.append(f"queue.jsonl:{line_number}: {raw_id}: invalid or missing unit status")
            continue

        counts[raw_status] += 1
        if raw_id in units:
            errors.append(f"duplicate-queue-id: {raw_id} (line {line_number})")
            continue
        units[raw_id] = QueueUnit(
            unit_id=raw_id,
            status=raw_status,
            out=record.get("out"),
            line_number=line_number,
        )

    return QueueData(total_records, units, counts, errors)


def _split_markdown_row(line: str) -> list[str] | None:
    stripped = line.strip()
    if not (stripped.startswith("|") and stripped.endswith("|") and len(stripped) >= 2):
        return None
    return [cell.strip() for cell in stripped[1:-1].split("|")]


def load_status(root: Path) -> StatusData:
    """Parse totals and unit table from ``STATUS.md``."""
    text, read_error = _read_required_text(root, "STATUS.md")
    if read_error is not None or text is None:
        return StatusData(
            None, Counter(), 0, {}, Counter(), [read_error or "STATUS.md: unreadable"]
        )

    lines = text.splitlines()
    errors: list[str] = []
    summary_total: int | None = None
    summary_counts: Counter[str] = Counter()
    summary_line_found = False
    summary_has_breakdown = False

    table_header_index: int | None = None
    header_width: int | None = None
    id_col: int | None = None
    status_col: int | None = None

    for index, line in enumerate(lines):
        if line.startswith("Units:"):
            if summary_line_found:
                errors.append(f"STATUS.md:{index + 1}: duplicate Units summary line")
                continue
            summary_line_found = True
            match = SUMMARY_LINE.fullmatch(line.strip())
            if match is None:
                errors.append(f"STATUS.md:{index + 1}: malformed Units summary line")
                continue
            summary_total = int(match.group(1))
            breakdown = match.group(2)
            if breakdown is not None:
                summary_has_breakdown = True
                for token in breakdown.split(","):
                    bucket_match = SUMMARY_BUCKET.fullmatch(token.strip())
                    if bucket_match is None:
                        errors.append(
                            f"STATUS.md:{index + 1}: malformed status count in Units summary"
                        )
                        continue
                    bucket_status = bucket_match.group(1)
                    bucket_count = int(bucket_match.group(2))
                    if bucket_status in summary_counts:
                        errors.append(
                            f"STATUS.md:{index + 1}: duplicate status bucket {bucket_status}"
                        )
                        continue
                    summary_counts[bucket_status] = bucket_count
            elif summary_total != 0:
                errors.append(f"STATUS.md:{index + 1}: Units summary missing status breakdown")

        if line.lstrip().startswith("|"):
            cells = _split_markdown_row(line)
            if cells is not None and "id" in cells and "status" in cells:
                if table_header_index is not None:
                    errors.append(f"STATUS.md:{index + 1}: duplicate unit status table")
                elif cells.count("id") != 1 or cells.count("status") != 1:
                    errors.append(
                        f"STATUS.md:{index + 1}: duplicate id or status column in table header"
                    )
                else:
                    table_header_index = index
                    header_width = len(cells)
                    id_col = cells.index("id")
                    status_col = cells.index("status")

    if not summary_line_found:
        errors.append("STATUS.md: missing Units summary line")

    table_statuses: dict[str, str] = {}
    table_counts: Counter[str] = Counter()
    table_total = 0

    if table_header_index is None or header_width is None or id_col is None or status_col is None:
        errors.append("STATUS.md: missing unit status table")
        return StatusData(
            summary_total, summary_counts, table_total, table_statuses, table_counts, errors
        )

    separator_index = table_header_index + 1
    if separator_index >= len(lines):
        errors.append("STATUS.md: missing unit status table separator")
        return StatusData(
            summary_total, summary_counts, table_total, table_statuses, table_counts, errors
        )

    separator_cells = _split_markdown_row(lines[separator_index])
    if (
        separator_cells is None
        or len(separator_cells) != header_width
        or not all(SEPARATOR_CELL.fullmatch(cell) for cell in separator_cells)
    ):
        errors.append(f"STATUS.md:{separator_index + 1}: invalid unit status table separator")
        return StatusData(
            summary_total, summary_counts, table_total, table_statuses, table_counts, errors
        )

    required_cols = max(id_col, status_col) + 1
    for row_index in range(separator_index + 1, len(lines)):
        line = lines[row_index]
        if not line.lstrip().startswith("|"):
            break
        cells = _split_markdown_row(line)
        if cells is None or len(cells) < required_cols:
            errors.append(f"STATUS.md:{row_index + 1}: malformed unit table row")
            continue
        table_total += 1
        unit_id = cells[id_col]
        status = cells[status_col]
        if not SAFE_UNIT_ID.fullmatch(unit_id):
            errors.append(f"STATUS.md:{row_index + 1}: invalid or missing unit id")
            continue
        if not SAFE_STATUS.fullmatch(status):
            errors.append(f"STATUS.md:{row_index + 1}: {unit_id}: invalid or missing unit status")
            continue
        table_counts[status] += 1
        if unit_id in table_statuses:
            errors.append(f"duplicate-status-id: {unit_id} (line {row_index + 1})")
            continue
        table_statuses[unit_id] = status

    if summary_total is not None:
        if summary_has_breakdown and sum(summary_counts.values()) != summary_total:
            errors.append(
                "status-summary-mismatch: "
                f"Units total={summary_total} sum(buckets)={sum(summary_counts.values())}"
            )
        if summary_total != table_total:
            errors.append(
                f"status-table-total-mismatch: summary={summary_total} table={table_total}"
            )
        if +summary_counts != +table_counts:
            errors.append(
                "status-table-breakdown-mismatch: "
                f"summary={_format_counts(+summary_counts)} table={_format_counts(+table_counts)}"
            )

    return StatusData(
        summary_total, summary_counts, table_total, table_statuses, table_counts, errors
    )


def load_checkpoint(root: Path) -> CheckpointHistory:
    """Parse chronological completion and invalidation events from ``CHECKPOINT.md``."""
    text, read_error = _read_required_text(root, "CHECKPOINT.md")
    if read_error is not None or text is None:
        return CheckpointHistory(set(), {}, set(), [read_error or "CHECKPOINT.md: unreadable"])

    completed_ids: set[str] = set()
    completed_timestamps: dict[str, str] = {}
    invalidated_ids: set[str] = set()

    for line in text.splitlines():
        if not line.startswith("## "):
            continue
        parts = [part.strip() for part in line[3:].split(" — ")]
        if len(parts) < 3 or not ISO_TIMESTAMP.fullmatch(parts[0]):
            continue
        timestamp = parts[0]
        subject = parts[1]
        event = parts[2]
        if not SAFE_UNIT_ID.fullmatch(subject):
            continue
        if event == "done":
            completed_ids.add(subject)
            completed_timestamps[subject] = timestamp
            invalidated_ids.discard(subject)
        elif event.startswith("completion invalidated"):
            completed_ids.discard(subject)
            completed_timestamps.pop(subject, None)
            invalidated_ids.add(subject)

    return CheckpointHistory(completed_ids, completed_timestamps, invalidated_ids, [])


def _format_counts(counts: Counter[str]) -> str:
    if not counts:
        return "none"
    return ",".join(f"{status}={counts[status]}" for status in sorted(counts))


def check_programme_status(root: Path) -> ProgrammeStatusReport:
    """Run all read-only consistency and evidence checks against ``root``."""
    if not root.is_dir() or root.is_symlink():
        return ProgrammeStatusReport(
            queue_total=0,
            queue_unique_ids=0,
            queue_counts=Counter(),
            status_summary_total=None,
            status_summary_counts=Counter(),
            status_table_total=0,
            status_unique_ids=0,
            status_table_counts=Counter(),
            done_total=0,
            done_artifacts_present=0,
            done_checkpoints_present=0,
            errors=["published root must be an existing directory, not a symlink"],
            known_exceptions=[],
            checkpoint_gaps=[],
        )

    queue_data = load_queue(root)
    status_data = load_status(root)
    checkpoint_data = load_checkpoint(root)

    errors: list[str] = [*queue_data.errors, *status_data.errors, *checkpoint_data.errors]

    if status_data.summary_total is not None:
        if queue_data.total_records != status_data.summary_total:
            errors.append(
                "totals-mismatch: "
                f"queue={queue_data.total_records} status_summary={status_data.summary_total}"
            )
        if +queue_data.counts != +status_data.summary_counts:
            errors.append(
                "status-counts-mismatch: "
                f"queue={_format_counts(+queue_data.counts)} "
                f"status_summary={_format_counts(+status_data.summary_counts)}"
            )
    if queue_data.total_records != status_data.table_total:
        errors.append(
            f"totals-mismatch: queue={queue_data.total_records} status_table={status_data.table_total}"
        )
    if +queue_data.counts != +status_data.table_counts:
        errors.append(
            "status-counts-mismatch: "
            f"queue={_format_counts(+queue_data.counts)} "
            f"status_table={_format_counts(+status_data.table_counts)}"
        )

    queue_ids = set(queue_data.units)
    status_ids = set(status_data.table_statuses)

    for unit_id in sorted(queue_ids - status_ids):
        errors.append(
            f"missing-in-status: {safe_unit_label(unit_id)} "
            f"(queue={safe_status_label(queue_data.units[unit_id].status)})"
        )
    for unit_id in sorted(status_ids - queue_ids):
        errors.append(
            f"missing-in-queue: {safe_unit_label(unit_id)} "
            f"(status={safe_status_label(status_data.table_statuses[unit_id])})"
        )
    for unit_id in sorted(queue_ids & status_ids):
        queue_status = queue_data.units[unit_id].status
        table_status = status_data.table_statuses[unit_id]
        if queue_status != table_status:
            errors.append(
                f"status-mismatch: {safe_unit_label(unit_id)} "
                f"(queue={safe_status_label(queue_status)}, "
                f"status={safe_status_label(table_status)})"
            )

    done_units = [
        unit
        for unit in sorted(queue_data.units.values(), key=lambda item: item.unit_id)
        if unit.status == "done"
    ]
    done_artifacts_present = 0
    done_checkpoints_present = 0
    known_exceptions: list[KnownOutputException] = []
    checkpoint_gaps: list[CheckpointGap] = []

    for unit in done_units:
        rel_path, path_error = normalize_output_path(unit.out)
        artifact_state = "missing"
        if path_error is not None or rel_path is None:
            errors.append(
                f"missing-artifact: {safe_unit_label(unit.unit_id)} "
                f"({path_error or 'invalid output path'})"
            )
        else:
            artifact_path, inspect_error = _inspect_relative_file(root, rel_path)
            exception = KNOWN_OUTPUT_EXCEPTIONS.get((unit.unit_id, rel_path))
            if inspect_error is not None:
                errors.append(
                    f"unsafe-artifact-path: {safe_unit_label(unit.unit_id)} "
                    f"{rel_path} ({inspect_error})"
                )
            elif artifact_path is not None:
                done_artifacts_present += 1
                artifact_state = "present"
                if exception is not None and exception.category == "published-under-logs":
                    known_exceptions.append(exception)
            elif exception is not None and exception.category == "withdrawn-report":
                known_exceptions.append(exception)
                artifact_state = f"known-exception:{exception.category}"
            else:
                errors.append(f"missing-artifact: {safe_unit_label(unit.unit_id)} {rel_path}")

        if unit.unit_id in checkpoint_data.completed_ids:
            done_checkpoints_present += 1
        else:
            checkpoint_gaps.append(
                CheckpointGap(
                    unit_id=unit.unit_id,
                    relative_path=rel_path,
                    artifact_state=artifact_state,
                    invalidated=unit.unit_id in checkpoint_data.invalidated_ids,
                    known=unit.unit_id in KNOWN_CHECKPOINT_GAPS,
                )
            )

    return ProgrammeStatusReport(
        queue_total=queue_data.total_records,
        queue_unique_ids=len(queue_data.units),
        queue_counts=queue_data.counts,
        status_summary_total=status_data.summary_total,
        status_summary_counts=status_data.summary_counts,
        status_table_total=status_data.table_total,
        status_unique_ids=len(status_data.table_statuses),
        status_table_counts=status_data.table_counts,
        done_total=len(done_units),
        done_artifacts_present=done_artifacts_present,
        done_checkpoints_present=done_checkpoints_present,
        errors=errors,
        known_exceptions=known_exceptions,
        checkpoint_gaps=checkpoint_gaps,
    )


def format_report(report: ProgrammeStatusReport) -> str:
    """Format diagnostics using only safe unit IDs, relative paths, and counts."""
    lines: list[str] = []
    for error in report.errors:
        lines.append(f"ERROR: {error}")
    for exception in report.known_exceptions:
        lines.append(
            f"KNOWN_EXCEPTION: {exception.category}: {safe_unit_label(exception.unit_id)} "
            f"path={exception.relative_path} ({exception.reason})"
        )
    for gap in report.checkpoint_gaps:
        path_display = gap.relative_path if gap.relative_path is not None else "<unmapped>"
        checkpoint_state = (
            "invalidated-without-recompletion" if gap.invalidated else "missing-completion-event"
        )
        disposition = "known-engine-owned" if gap.known else "unexpected-checkpoint-gap"
        lines.append(
            f"ADVISORY: checkpoint-gap: {safe_unit_label(gap.unit_id)} "
            f"path={path_display} artifact={gap.artifact_state} "
            f"checkpoint={checkpoint_state} disposition={disposition}"
        )
    summary_total = (
        str(report.status_summary_total) if report.status_summary_total is not None else "missing"
    )
    known_gap_count = sum(1 for gap in report.checkpoint_gaps if gap.known)
    unexpected_gap_count = len(report.checkpoint_gaps) - known_gap_count
    lines.append(
        f"queue_units={report.queue_total} "
        f"status_summary_units={summary_total} "
        f"status_table_units={report.status_table_total} "
        f"done_units={report.done_total} "
        f"artifacts_present={report.done_artifacts_present} "
        f"known_exceptions={len(report.known_exceptions)} "
        f"checkpoint_completions={report.done_checkpoints_present} "
        f"checkpoint_gaps={len(report.checkpoint_gaps)} "
        f"known_checkpoint_gaps={known_gap_count} "
        f"unexpected_checkpoint_gaps={unexpected_gap_count} "
        f"errors={len(report.errors)}"
    )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=DEFAULT_ROOT,
        help="published research-program root directory (default: research-program/)",
    )
    parser.add_argument(
        "--fail-on-advisories",
        action="store_true",
        help="exit non-zero when unresolved checkpoint completion gaps are present",
    )
    parser.add_argument(
        "--github-summary",
        type=Path,
        help="append the checker exit status and safe diagnostics to a job summary",
    )
    args = parser.parse_args(argv)
    report = check_programme_status(args.root)
    output = format_report(report)
    print(output)
    status = int(bool(report.errors or (args.fail_on_advisories and report.checkpoint_gaps)))
    if args.github_summary:
        with args.github_summary.open("a", encoding="utf-8") as summary:
            summary.write(
                f"### Programme consistency\n\nChecker exit status: {status}\n\n"
                f"<pre>{html.escape(output)}</pre>\n"
            )
    return status


if __name__ == "__main__":
    raise SystemExit(main())
