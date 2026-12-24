"""Tests for my_project module and backplane contract validation."""

import json
import sys
from pathlib import Path
from types import ModuleType
from unittest.mock import Mock

import pytest
from scripts.validate_run_contract import (
    INGEST_SCHEMA_FILES,
    _self_smoke,
    validate_envelope,
)
from scripts.validate_run_contract import main as validate_run_contract_main

from my_project import __version__, add, greet

REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_DIR = REPO_ROOT / "docs" / "contracts" / "schemas"
REGISTRY_PATH = REPO_ROOT / "config" / "backplane_participants.json"


def test_version() -> None:
    """Version should be a string."""
    assert isinstance(__version__, str)
    assert __version__ == "0.1.0"


def test_greet() -> None:
    """Greet should return proper greeting."""
    assert greet("World") == "Hello, World!"
    assert greet("Alice") == "Hello, Alice!"


def test_greet_empty() -> None:
    """Greet should handle empty string."""
    assert greet("") == "Hello, !"


def test_add() -> None:
    """Add should return sum of two numbers."""
    assert add(1, 2) == 3
    assert add(0, 0) == 0
    assert add(-1, 1) == 0


def test_add_negative() -> None:
    """Add should handle negative numbers."""
    assert add(-5, -3) == -8
    assert add(-10, 5) == -5


def test_ingest_schema_files_includes_capability_bundle() -> None:
    """Consumer ingest map must include capability-bundle/v1."""
    assert "capability-bundle/v1" in INGEST_SCHEMA_FILES
    assert INGEST_SCHEMA_FILES["capability-bundle/v1"] == "capability-bundle-v1.schema.json"


def _capability_bundle_consumer_registry() -> dict[str, object]:
    return {
        "participants": [
            {
                "repo": "stranske/Ready",
                "role": "consumer",
                "status": "emitting",
                "ingests": ["capability-bundle/v1"],
            }
        ]
    }


def _valid_capability_bundle() -> dict[str, object]:
    return {
        "schema_version": "capability-bundle/v1",
        "capability_id": "test.capability",
        "version": "1",
        "content_hash": ("sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"),
        "selector": {},
        "owner": "test-owner",
        "fragments": {"task": "validate capability-bundle consumer path"},
        "gates": ["gate1"],
        "rollback": "revert",
    }


def test_validate_envelope_accepts_valid_capability_bundle_consumer() -> None:
    """Consumer path must accept a schema-valid capability-bundle document."""
    report = validate_envelope(
        envelope=_valid_capability_bundle(),
        schema_dir=SCHEMA_DIR,
        registry=_capability_bundle_consumer_registry(),
        repo="stranske/Ready",
        manifest=None,
    )
    assert report.conformant
    assert not report.skipped
    assert report.role == "consumer"


def test_validate_envelope_rejects_invalid_capability_bundle_consumer() -> None:
    """Consumer path must reject capability-bundle documents missing required fields."""
    invalid = _valid_capability_bundle()
    del invalid["content_hash"]
    report = validate_envelope(
        envelope=invalid,
        schema_dir=SCHEMA_DIR,
        registry=_capability_bundle_consumer_registry(),
        repo="stranske/Ready",
        manifest=None,
    )
    assert not report.conformant
    assert report.violations
    assert any("ingested-as-capability-bundle/v1" in v.message for v in report.violations)
    for violation in report.violations:
        assert violation.path == ""
        assert "(" in violation.message and ")" in violation.message


def test_validate_consumer_reports_closest_ingest_schema() -> None:
    """With multiple declared ingests, violations must name the fewest-error schema."""
    registry = {
        "participants": [
            {
                "repo": "stranske/Ready",
                "role": "consumer",
                "status": "emitting",
                "ingests": ["evidence-object/v1", "capability-bundle/v1"],
            }
        ]
    }
    almost_bundle = _valid_capability_bundle()
    del almost_bundle["content_hash"]

    report = validate_envelope(
        envelope=almost_bundle,
        schema_dir=SCHEMA_DIR,
        registry=registry,
        repo="stranske/Ready",
        manifest=None,
    )

    assert not report.conformant
    assert report.violations
    for violation in report.violations:
        assert violation.message.startswith("ingested-as-capability-bundle/v1: (")
        assert violation.path == ""


CANARY_RAW_PROMPT = "CANARY_RAW_PROMPT_XYZ791"
CANARY_CREDENTIALS = "CANARY_CREDENTIALS_XYZ791"
CANARY_BAD_CONTENT_HASH = "CANARY_BAD_CONTENT_HASH_XYZ791"


def _run_capability_bundle_cli(
    *,
    tmp_path: Path,
    envelope: dict[str, object],
    report_path: Path | None = None,
) -> tuple[int, str, dict[str, object]]:
    """Drive validate_run_contract.main with --report-json for a temp envelope."""
    registry_path = tmp_path / "registry.json"
    registry_path.write_text(json.dumps(_capability_bundle_consumer_registry()), encoding="utf-8")
    envelope_path = tmp_path / "capability-bundle.json"
    envelope_path.write_text(json.dumps(envelope), encoding="utf-8")
    report_file = report_path or (tmp_path / "report.json")
    args = [
        str(envelope_path),
        "--registry",
        str(registry_path),
        "--repo",
        "stranske/Ready",
        "--schema-dir",
        str(SCHEMA_DIR),
        "--report-json",
        str(report_file),
    ]
    exit_code = validate_run_contract_main(args)
    report_text = report_file.read_text(encoding="utf-8")
    return exit_code, report_text, json.loads(report_text)


@pytest.mark.parametrize(
    ("mutator", "expected_keyword", "expected_path"),
    [
        (lambda bundle: {**bundle, "raw_prompt": CANARY_RAW_PROMPT}, "not", ""),
        (lambda bundle: {**bundle, "credentials": CANARY_CREDENTIALS}, "not", ""),
        (
            lambda bundle: {
                **bundle,
                "content_hash": f"sha256:{CANARY_BAD_CONTENT_HASH}",
            },
            "pattern",
            "/content_hash",
        ),
    ],
    ids=["raw_prompt", "credentials", "content_hash"],
)
def test_capability_bundle_rejection_omits_payloads(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    mutator,
    expected_keyword: str,
    expected_path: str,
) -> None:
    """Rejected capability-bundle fields must not appear in CLI or report-json output."""
    exit_code, report_text, report = _run_capability_bundle_cli(
        tmp_path=tmp_path,
        envelope=mutator(_valid_capability_bundle()),
    )

    captured = capsys.readouterr()
    assert "ingested-as-capability-bundle/v1" in captured.err
    for canary in (CANARY_RAW_PROMPT, CANARY_CREDENTIALS, CANARY_BAD_CONTENT_HASH):
        assert canary not in captured.err

    combined = captured.out + captured.err + report_text
    for canary in (CANARY_RAW_PROMPT, CANARY_CREDENTIALS, CANARY_BAD_CONTENT_HASH):
        assert canary not in combined

    assert exit_code == 1
    assert not report["conformant"]
    assert report["violations"]
    matching = [
        v
        for v in report["violations"]
        if v["path"] == expected_path and f"({expected_keyword})" in v["message"]
    ]
    assert matching, report["violations"]
    for violation in report["violations"]:
        msg = violation["message"]
        assert msg.startswith("ingested-as-capability-bundle/v1: (")
        assert msg.endswith(")")
    for violation in report["violations"]:
        assert set(violation.keys()) == {"path", "message"}
        assert "(" in violation["message"] and ")" in violation["message"]
        for canary in (CANARY_RAW_PROMPT, CANARY_CREDENTIALS, CANARY_BAD_CONTENT_HASH):
            assert canary not in violation["message"]
            assert canary not in violation["path"]


def test_deliberate_break_legacy_consumer_diagnostics_echo_canary(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Pre-#791 _validate_consumer used jsonschema err.message and leaked canaries (RED gate)."""
    import scripts.validate_run_contract as vrc

    def legacy_validate_consumer(
        *,
        document: object,
        schema_dir: Path,
        entry: dict[str, object],
        report: vrc.Report,
    ) -> vrc.Report:
        ingests = list(entry.get("ingests", []) or [])
        schema_tokens = [t for t in ingests if t in vrc.INGEST_SCHEMA_FILES]
        per_schema_errors: dict[str, list[str]] = {}
        for token in schema_tokens:
            validator = vrc._validator_for_schema(schema_dir, vrc.INGEST_SCHEMA_FILES[token])
            errs = [e.message for e in validator.iter_errors(document)]
            if not errs:
                vrc._scan_unsafe(document, report)
                return report
            per_schema_errors[token] = errs
        best = min(per_schema_errors.items(), key=lambda kv: len(kv[1]))
        for msg in best[1]:
            report.fail(f"ingested-as-{best[0]}: {msg}")
        return report

    monkeypatch.setattr(vrc, "_validate_consumer", legacy_validate_consumer)

    envelope = {**_valid_capability_bundle(), "credentials": CANARY_CREDENTIALS}
    report = validate_envelope(
        envelope=envelope,
        schema_dir=SCHEMA_DIR,
        registry=_capability_bundle_consumer_registry(),
        repo="stranske/Ready",
        manifest=None,
    )
    combined = " ".join(f"{v.path} {v.message}" for v in report.violations)
    assert CANARY_CREDENTIALS in combined


def test_consumer_ingest_diagnostics_ignore_jsonschema_instance_messages(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Consumer violations must use validator keywords, never jsonschema err.message."""
    import scripts.validate_run_contract as vrc

    class FakeError:
        message = f"instance echoed forbidden value {CANARY_RAW_PROMPT}"
        validator = "not"
        absolute_path = ["raw_prompt"]

    class FakeValidator:
        def iter_errors(self, document: object):
            return [FakeError()]

    monkeypatch.setattr(
        vrc,
        "_validator_for_schema",
        lambda schema_dir, schema_file: FakeValidator(),
    )

    report = validate_envelope(
        envelope=_valid_capability_bundle(),
        schema_dir=SCHEMA_DIR,
        registry=_capability_bundle_consumer_registry(),
        repo="stranske/Ready",
        manifest=None,
    )

    assert not report.conformant
    assert report.violations
    combined = " ".join(f"{v.path} {v.message}" for v in report.violations)
    assert CANARY_RAW_PROMPT not in combined
    assert all("(not)" in v.message for v in report.violations)
    assert all(v.path == "/raw_prompt" for v in report.violations)


def test_capability_bundle_cli_report_json_hides_canaries_in_stdio(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Drive main with --report-json; stdout, stderr, and report file must omit rejected values."""
    envelope = {**_valid_capability_bundle(), "credentials": CANARY_CREDENTIALS}
    exit_code, report_text, report = _run_capability_bundle_cli(
        tmp_path=tmp_path,
        envelope=envelope,
    )
    captured = capsys.readouterr()
    combined = captured.out + captured.err + report_text
    assert CANARY_CREDENTIALS not in combined
    assert exit_code == 1
    assert not report["conformant"]
    assert report["violations"]
    for violation in report["violations"]:
        assert set(violation.keys()) == {"path", "message"}
        assert CANARY_CREDENTIALS not in violation["message"]
        assert CANARY_CREDENTIALS not in violation["path"]


def test_capability_bundle_report_json_excludes_envelope_fields(
    tmp_path: Path,
) -> None:
    """--report-json must serialize only Report metadata, never the ingested document."""
    envelope = {
        **_valid_capability_bundle(),
        "credentials": CANARY_CREDENTIALS,
        "raw_prompt": CANARY_RAW_PROMPT,
    }
    exit_code, report_text, report = _run_capability_bundle_cli(
        tmp_path=tmp_path,
        envelope=envelope,
    )

    assert exit_code == 1
    assert set(report.keys()) == {"repo", "role", "conformant", "skipped", "violations"}
    for forbidden in (
        "fragments",
        "capability_id",
        "content_hash",
        "raw_prompt",
        "credentials",
        CANARY_RAW_PROMPT,
        CANARY_CREDENTIALS,
    ):
        assert forbidden not in report_text


def test_validate_consumer_avoids_jsonschema_error_messages() -> None:
    """Consumer ingest path must not report jsonschema err.message (instance echo risk)."""
    script_path = REPO_ROOT / "scripts" / "validate_run_contract.py"
    source = script_path.read_text(encoding="utf-8")
    start = source.index("def _validate_consumer(")
    end = source.index("\ndef _sha256_file(", start)
    consumer_block = source[start:end]
    assert "e.message" not in consumer_block
    assert "err.message" not in consumer_block


def test_bundled_backplane_registry_has_no_enrolled_participants() -> None:
    """Ready must stay opt-in: the bundled registry must not enroll backplane consumers."""
    payload = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    assert payload == {"participants": []}


def test_capability_bundle_schema_forbids_confidential_top_level_fields() -> None:
    """Bundled capability-bundle schema must keep not/required guards for confidential fields."""
    schema = json.loads(
        (SCHEMA_DIR / "capability-bundle-v1.schema.json").read_text(encoding="utf-8")
    )
    not_block = schema.get("not", {}).get("anyOf", [])
    required_fields = {tuple(item["required"]) for item in not_block if "required" in item}
    assert required_fields == {
        ("raw_prompt",),
        ("credentials",),
        ("local_weights",),
        ("posterior_weights",),
    }


def test_default_registry_skips_backplane_validation(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Bundled empty registry must skip validation and print the opt-in skip line."""
    envelope_path = tmp_path / "run.json"
    envelope_path.write_text("{}", encoding="utf-8")

    exit_code = validate_run_contract_main(
        [
            str(envelope_path),
            "--registry",
            str(REGISTRY_PATH),
            "--repo",
            "stranske/Ready",
            "--schema-dir",
            str(SCHEMA_DIR),
        ]
    )

    captured = capsys.readouterr()
    assert exit_code == 0
    assert "not a (yet-emitting) backplane participant (opt-in); skipping" in captured.out


def test_self_smoke_validates_all_schema_files(capsys: pytest.CaptureFixture[str]) -> None:
    """Self-smoke must load every bundled Draft 2020-12 schema."""
    expected = sorted(p.name for p in SCHEMA_DIR.glob("*.schema.json"))
    assert expected, "expected at least one schema under docs/contracts/schemas"
    assert _self_smoke(SCHEMA_DIR, REGISTRY_PATH) == 0
    prefix = "PASS schema loads + valid Draft202012: "
    validated = [
        line.removeprefix(prefix)
        for line in capsys.readouterr().out.splitlines()
        if line.startswith(prefix)
    ]
    assert validated == expected


def test_self_smoke_fails_when_schema_dir_empty(tmp_path: Path) -> None:
    """Self-smoke must fail when no bundled schemas are present."""
    empty_dir = tmp_path / "schemas"
    empty_dir.mkdir()
    assert _self_smoke(empty_dir, REGISTRY_PATH) == 1


def test_ingest_schema_files_requires_capability_bundle_mapping() -> None:
    """Deliberate-break guard: capability-bundle mapping is required."""
    assert "capability-bundle/v1" in INGEST_SCHEMA_FILES


def test_local_fallback_embedding_preserves_empty_string_positions() -> None:
    """Empty and whitespace-only inputs keep index-aligned vectors."""
    from tools.embedding_provider import LocalFallbackEmbeddingProvider

    provider = LocalFallbackEmbeddingProvider()
    response = provider.embed(["a", "", "b", "   "])

    dimensions = response.metadata.dimensions
    assert dimensions is not None
    assert len(response.vectors) == 4
    assert all(len(vector) == dimensions for vector in response.vectors)
    assert response.vectors[0] != response.vectors[2]
    assert response.vectors[1] == [0.0] * dimensions
    assert response.vectors[3] == [0.0] * dimensions


def test_local_fallback_embedding_all_empty_inputs_stay_aligned() -> None:
    from tools.embedding_provider import LocalFallbackEmbeddingProvider

    provider = LocalFallbackEmbeddingProvider()
    response = provider.embed(["", " "])

    dimensions = response.metadata.dimensions
    assert dimensions is not None
    assert len(response.vectors) == 2
    assert all(vector == [0.0] * dimensions for vector in response.vectors)


def test_openai_embedding_preserves_blank_positions_and_normalization(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Reconstruct aligned vectors while retaining the existing text stripping."""
    from tools.embedding_provider import OpenAIEmbeddingProvider

    client = Mock()
    client.embed_documents.return_value = [[1.0, 2.0], [3.0, 4.0]]
    factory = Mock(return_value=client)
    sdk = ModuleType("langchain_openai")
    monkeypatch.setattr(sdk, "OpenAIEmbeddings", factory, raising=False)
    monkeypatch.setitem(sys.modules, "langchain_openai", sdk)
    monkeypatch.setenv("OPENAI_API_KEY", "test-only-placeholder")

    response = OpenAIEmbeddingProvider().embed(iter(["", "  a  ", " \t", "b", ""]))

    client.embed_documents.assert_called_once_with(["a", "b"])
    assert response.vectors == [[0.0, 0.0], [1.0, 2.0], [0.0, 0.0], [3.0, 4.0], [0.0, 0.0]]
    assert response.metadata.dimensions == 2
    assert response.metadata.provider == "openai"
    assert not response.metadata.is_fallback


@pytest.mark.parametrize("texts", [["", " \t", "\n"], []])
def test_openai_embedding_all_blank_inputs_do_not_call_sdk(
    monkeypatch: pytest.MonkeyPatch, texts: list[str]
) -> None:
    """Blank-only input preserves slots without requiring credentials or the SDK."""
    from tools.embedding_provider import OpenAIEmbeddingProvider

    factory = Mock(side_effect=AssertionError("Blank inputs must not initialize the SDK"))
    sdk = ModuleType("langchain_openai")
    monkeypatch.setattr(sdk, "OpenAIEmbeddings", factory, raising=False)
    monkeypatch.setitem(sys.modules, "langchain_openai", sdk)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)

    response = OpenAIEmbeddingProvider().embed(iter(texts))

    factory.assert_not_called()
    assert response.vectors == [[] for _ in texts]
    assert response.metadata.dimensions is None


@pytest.mark.parametrize(
    "score",
    [float("nan"), float("inf"), float("-inf")],
)
def test_format_similarity_non_finite_scores_return_safe_fallback(score: float) -> None:
    """Non-finite similarity scores must not crash duplicate-comment formatting."""
    from scripts.langchain.issue_dedup import _format_similarity

    assert _format_similarity(score) == "0%"


@pytest.mark.parametrize(
    "raw",
    ["nan", "inf", "-inf", "NaN", "INF"],
)
def test_verdict_policy_coerce_confidence_rejects_non_finite_strings(raw: str) -> None:
    """Non-finite confidence strings must clamp to 0.0 before policy evaluation."""
    from scripts.langchain.verdict_policy import _coerce_confidence

    assert _coerce_confidence(raw) == 0.0


@pytest.mark.parametrize(
    "value",
    [float("nan"), float("inf"), float("-inf")],
)
def test_verdict_policy_normalize_confidence_rejects_non_finite_floats(value: float) -> None:
    """Non-finite confidence floats must clamp to 0.0 before threshold checks."""
    from scripts.langchain.verdict_policy import _normalize_confidence

    assert _normalize_confidence(value) == 0.0


def test_verdict_policy_split_pass_concerns_with_inf_confidence_does_not_trigger_human() -> None:
    """Split pass/concerns with infinite concerns confidence must clamp before threshold check."""
    from scripts.langchain.verdict_policy import ProviderVerdict, evaluate_verdict_policy

    verdicts = [
        ProviderVerdict(provider="a", model="m1", verdict="pass", confidence=0.9),
        ProviderVerdict(provider="b", model="m2", verdict="concerns", confidence=float("inf")),
    ]
    result = evaluate_verdict_policy(verdicts)
    assert result.split_verdict is True
    assert result.concerns_confidence == 0.0
    assert result.needs_human is False


def test_ci_failure_triage_playbook_urls_resolve_to_existing_docs() -> None:
    """All DEFAULT_TRIAGE_PATTERNS playbook_url paths must exist under docs/."""
    from tools.ci_failure_triage import DEFAULT_TRIAGE_PATTERNS

    repo_root = Path(__file__).resolve().parents[1]
    for pattern in DEFAULT_TRIAGE_PATTERNS:
        if not pattern.playbook_url:
            continue
        doc_path = pattern.playbook_url.split("#", 1)[0]
        docs_root = (repo_root / "docs").resolve()
        resolved_doc = (repo_root / doc_path).resolve()
        assert (
            resolved_doc.is_relative_to(docs_root) and resolved_doc.is_file()
        ), f"{pattern.error_type} playbook_url {pattern.playbook_url!r} must resolve under docs/"
