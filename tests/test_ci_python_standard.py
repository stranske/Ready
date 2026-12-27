"""Keep repository-owned CI callers on the owner's tested Python standard."""

from __future__ import annotations

import json
import re
import shutil
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = REPO_ROOT / ".github" / "workflows"
CI_PYTHON_VERSIONS_ENV = WORKFLOWS / "ci-python-versions.env"
RENOVATE_CONFIG = REPO_ROOT / ".github" / "renovate.json"
RUNTIME_KEYS = {
    "python-version",
    "python-versions",
    "primary-python-version",
    "coverage-python-version",
    "PYTHON_VERSION",
    "COVERAGE_REFERENCE_RUNTIME",
}
_OLD_RUNTIME = re.compile(r"(?<![\d.])3\.12(?!\d)")
_FUTURE_RUNTIME = re.compile(r"(?<![\d.])3\.(?:1[5-9]|[2-9]\d)(?!\d)")


def _runtime_pins(node: Any, location: str) -> Iterator[tuple[str, Any]]:
    if isinstance(node, dict):
        for key, value in node.items():
            path = f"{location}.{key}"
            if key in RUNTIME_KEYS or (key == "python" and ".strategy.matrix" in location):
                yield path, value
            yield from _runtime_pins(value, path)
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from _runtime_pins(value, f"{location}[{index}]")


def _parse_dotenv(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        key, _, value = stripped.partition("=")
        values[key.strip()] = value.strip()
    return values


def _contains_runtime_pattern(value: Any, pattern: re.Pattern[str]) -> bool:
    if isinstance(value, list):
        return any(_contains_runtime_pattern(item, pattern) for item in value)
    if isinstance(value, str):
        value = value.strip()
        try:
            decoded = json.loads(value)
        except (TypeError, ValueError):
            entries = value.splitlines()
            if len(entries) > 1:
                return any(_contains_runtime_pattern(entry.strip(), pattern) for entry in entries)
        else:
            if isinstance(decoded, (list, str)) and decoded != value:
                return _contains_runtime_pattern(decoded, pattern)
    return pattern.search(str(value)) is not None


def _contains_old_runtime(value: Any) -> bool:
    return _contains_runtime_pattern(value, _OLD_RUNTIME)


def _contains_future_runtime(value: Any) -> bool:
    return _contains_runtime_pattern(value, _FUTURE_RUNTIME)


# The two whole-suite callers also test 3.15 (owner, 2026-12-27); every other pin stays on 3.13/3.14.
CALLER_VERSIONS = ["3.13", "3.14", "3.15"]
APPROVED_315_LOCATIONS = {
    "ci.yml.jobs.python.with.python-versions",
    "pr-00-gate.yml.jobs.python-ci.with.python-versions",
}
# The shared env file is delivered by Workflows sync, so accept it before and after that delivery.
SHARED_ENV_VERSIONS = (["3.13", "3.14"], CALLER_VERSIONS)


def test_workflow_python_pins_follow_standard() -> None:
    workflows = {
        path.name: yaml.load(path.read_text(encoding="utf-8"), Loader=_UniqueKeyLoader)
        for path in sorted(WORKFLOWS.iterdir())
        if path.is_file() and path.suffix in {".yml", ".yaml"}
    }
    assert workflows, "No workflow YAML was inspected"
    offenders = [
        location
        for filename, workflow in workflows.items()
        for location, value in _runtime_pins(workflow, filename)
        if _contains_old_runtime(value)
    ]
    assert not offenders, f"Python 3.12 runtime pins remain: {offenders}"
    for filename, job in (("ci.yml", "python"), ("pr-00-gate.yml", "python-ci")):
        config = workflows[filename]["jobs"][job]
        assert json.loads(config["with"]["python-versions"]) == CALLER_VERSIONS
        assert config["with"]["primary-python-version"] == "3.14"
        assert not config.get("continue-on-error", False)

    integration_steps = workflows["publication-guard.yml"]["jobs"]["publication-safety"]["steps"]
    runtimes = [
        step["with"]["python-version"]
        for step in integration_steps
        if "python-version" in step.get("with", {})
    ]
    assert runtimes == ["3.14"]

    future_offenders = [
        location
        for filename, workflow in workflows.items()
        for location, value in _runtime_pins(workflow, filename)
        if location not in APPROVED_315_LOCATIONS and _contains_future_runtime(value)
    ]
    assert not future_offenders, f"Unapproved Python 3.15+ runtime pins remain: {future_offenders}"


def _workflow_callers_match_ci_python_versions_env(
    env_path: Path = CI_PYTHON_VERSIONS_ENV,
) -> None:
    """Managed env pins must match CI/Gate/integration callers (sync-core pin-conflict guard)."""
    env = _parse_dotenv(env_path)
    versions = [part.strip() for part in env["CI_PYTHON_VERSIONS"].split(",")]
    assert versions in SHARED_ENV_VERSIONS
    primary = env["CI_PYTHON_VERSION"]
    assert primary == "3.14"

    workflows = {
        filename: yaml.safe_load((WORKFLOWS / filename).read_text(encoding="utf-8"))
        for filename in ("ci.yml", "pr-00-gate.yml", "publication-guard.yml")
    }
    for filename, job in (("ci.yml", "python"), ("pr-00-gate.yml", "python-ci")):
        config = workflows[filename]["jobs"][job]
        assert json.loads(config["with"]["python-versions"]) == CALLER_VERSIONS
        assert config["with"]["primary-python-version"] == primary

    integration_steps = workflows["publication-guard.yml"]["jobs"]["publication-safety"]["steps"]
    runtimes = [
        step["with"]["python-version"]
        for step in integration_steps
        if "python-version" in step.get("with", {})
    ]
    assert runtimes == [primary]


def test_ci_python_versions_env_matches_workflow_callers() -> None:
    _workflow_callers_match_ci_python_versions_env()


@pytest.mark.parametrize("versions", ["3.13,3.14", "3.13,3.14,3.15"])
def test_both_shared_env_delivery_states_pass_both_validators(
    versions: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The matrix change and the Workflows env sync land separately, in either order."""
    for filename in ("ci.yml", "pr-00-gate.yml", "publication-guard.yml"):
        shutil.copy(WORKFLOWS / filename, tmp_path / filename)
    env_copy = tmp_path / "ci-python-versions.env"
    env_copy.write_text(
        f"CI_PYTHON_VERSIONS={versions}\nCI_PYTHON_VERSION=3.14\n", encoding="utf-8"
    )
    monkeypatch.setattr(f"{__name__}.WORKFLOWS", tmp_path)
    _workflow_callers_match_ci_python_versions_env(env_copy)
    test_ci_python_versions_env_matches_standard()


def test_ci_python_versions_env_detects_publication_guard_primary_break_and_revert(
    tmp_path: Path,
) -> None:
    env_copy = tmp_path / "ci-python-versions.env"
    env_copy.write_text(CI_PYTHON_VERSIONS_ENV.read_text(encoding="utf-8"), encoding="utf-8")
    _workflow_callers_match_ci_python_versions_env(env_copy)
    original = env_copy.read_text(encoding="utf-8")
    broken = original.replace(
        "CI_PYTHON_VERSION=3.14",
        "CI_PYTHON_VERSION=3.15",
        1,
    )
    assert broken != original
    env_copy.write_text(broken, encoding="utf-8")
    with pytest.raises(AssertionError, match=r"3\.15.*3\.14"):
        _workflow_callers_match_ci_python_versions_env(env_copy)
    env_copy.write_text(CI_PYTHON_VERSIONS_ENV.read_text(encoding="utf-8"), encoding="utf-8")
    _workflow_callers_match_ci_python_versions_env(env_copy)


def test_ci_python_versions_env_detects_publication_guard_only_315_break_and_revert(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Reproduce sync delivery pin-conflict: env primary 3.14 vs publication-guard 3.15."""
    for filename in ("ci.yml", "pr-00-gate.yml", "publication-guard.yml"):
        shutil.copy(WORKFLOWS / filename, tmp_path / filename)
    env_copy = tmp_path / "ci-python-versions.env"
    env_copy.write_text(CI_PYTHON_VERSIONS_ENV.read_text(encoding="utf-8"), encoding="utf-8")
    monkeypatch.setattr(f"{__name__}.WORKFLOWS", tmp_path)
    _workflow_callers_match_ci_python_versions_env(env_copy)
    guard = tmp_path / "publication-guard.yml"
    original = guard.read_text(encoding="utf-8")
    broken = original.replace("python-version: '3.14'", "python-version: '3.15'", 1)
    assert broken != original
    guard.write_text(broken, encoding="utf-8")
    with pytest.raises(AssertionError, match=r"\['3\.15'\] == \['3\.14'\]"):
        _workflow_callers_match_ci_python_versions_env(env_copy)
    guard.write_text(original, encoding="utf-8")
    _workflow_callers_match_ci_python_versions_env(env_copy)


@pytest.fixture
def workflow_directory(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Exercise runtime validation without modifying protected workflow files."""
    for filename in (
        "ci.yml",
        "maint-dependabot-auto-lock.yml",
        "pr-00-gate.yml",
        "publication-guard.yml",
    ):
        source = WORKFLOWS / filename
        (tmp_path / filename).write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
    monkeypatch.setattr(f"{__name__}.WORKFLOWS", tmp_path)
    return tmp_path


@pytest.mark.parametrize("key", sorted(RUNTIME_KEYS))
@pytest.mark.parametrize(
    "value",
    [
        "3.12",
        3.12,
        ["3.13", "3.12"],
        '["3.12", "3.14"]',
        "3.12.8",
        "3.12-dev",
        "pypy3.12",
        "pypy-3.12",
        "~3.12",
    ],
)
def test_runtime_standard_rejects_old_pins(workflow_directory: Path, key: str, value: Any) -> None:
    document = {"jobs": {"probe": {"steps": [{"env": {key: value}}]}}}
    (workflow_directory / "probe.yml").write_text(yaml.safe_dump(document), encoding="utf-8")

    with pytest.raises(AssertionError, match=rf"probe.yml.jobs.probe.steps\[0\].env.{key}"):
        test_workflow_python_pins_follow_standard()


@pytest.mark.parametrize("value", ["3.120", '"3.120"', "13.12", "3.13", "3.14", "1.3.12"])
def test_runtime_scan_preserves_other_version_tokens(value: str) -> None:
    assert not _contains_old_runtime(value)


def test_runtime_standard_rejects_pins_in_yaml_extension(workflow_directory: Path) -> None:
    (workflow_directory / "probe.yaml").write_text("PYTHON_VERSION: '3.12'\n", encoding="utf-8")

    with pytest.raises(AssertionError, match="probe.yaml.PYTHON_VERSION"):
        test_workflow_python_pins_follow_standard()


def test_runtime_standard_preserves_support_floors(workflow_directory: Path) -> None:
    document = (
        "# Supports Python 3.12\nenv: {PACKAGE_PYTHON_FLOOR: '3.12', PYTHON_VERSION: '3.14'}\n"
    )
    (workflow_directory / "probe.yml").write_text(document, encoding="utf-8")

    test_workflow_python_pins_follow_standard()


def test_runtime_standard_rejects_duplicate_pins(workflow_directory: Path) -> None:
    document = "env: {PYTHON_VERSION: '3.12', PYTHON_VERSION: '3.14'}\n"
    (workflow_directory / "probe.yml").write_text(document, encoding="utf-8")

    with pytest.raises(yaml.constructor.ConstructorError, match="duplicate key 'PYTHON_VERSION'"):
        test_workflow_python_pins_follow_standard()


@pytest.mark.parametrize("filename", ["ci.yml", "pr-00-gate.yml"])
def test_runtime_standard_detects_matrix_break_and_revert(
    workflow_directory: Path, filename: str
) -> None:
    path = workflow_directory / filename
    original = path.read_text(encoding="utf-8")
    test_workflow_python_pins_follow_standard()
    broken = original.replace('["3.13", "3.14", "3.15"]', '["3.12", "3.14"]', 1)
    assert broken != original, "The probe must change a matrix pin"
    try:
        path.write_text(broken, encoding="utf-8")
        with pytest.raises(AssertionError, match="Python 3.12 runtime pins remain"):
            test_workflow_python_pins_follow_standard()
    finally:
        path.write_text(original, encoding="utf-8")
    test_workflow_python_pins_follow_standard()


class _UniqueKeyLoader(yaml.SafeLoader):
    """Reject duplicate explicit keys while retaining SafeLoader semantics."""

    def __init__(self, stream: Any) -> None:
        super().__init__(stream)
        self._checked_mappings: set[int] = set()

    def _check_mapping_for_duplicate_keys(self, node: yaml.nodes.MappingNode) -> None:
        if id(node) in self._checked_mappings:
            return
        self._checked_mappings.add(id(node))
        seen: set[Any] = set()
        merge_seen = False
        for key_node, value_node in node.value:
            if key_node.tag == "tag:yaml.org,2002:merge":
                if merge_seen:
                    raise yaml.constructor.ConstructorError(
                        "while constructing a mapping",
                        node.start_mark,
                        "duplicate key '<<'",
                        key_node.start_mark,
                    )
                merge_seen = True
                if isinstance(value_node, yaml.nodes.MappingNode):
                    self._check_mapping_for_duplicate_keys(value_node)
                elif isinstance(value_node, yaml.nodes.SequenceNode):
                    for item in value_node.value:
                        if isinstance(item, yaml.nodes.MappingNode):
                            self._check_mapping_for_duplicate_keys(item)
                continue
            key = self.construct_object(key_node, deep=False)
            if key in seen:
                raise yaml.constructor.ConstructorError(
                    "while constructing a mapping",
                    node.start_mark,
                    f"duplicate key {key!r}",
                    key_node.start_mark,
                )
            seen.add(key)

    def construct_mapping(self, node: Any, deep: bool = False) -> dict[Any, Any]:
        if isinstance(node, yaml.nodes.MappingNode):
            self._check_mapping_for_duplicate_keys(node)
        return super().construct_mapping(node, deep=deep)


def test_workflow_yaml_has_no_duplicate_keys() -> None:
    for path in sorted(WORKFLOWS.iterdir()):
        if path.is_file() and path.suffix in {".yml", ".yaml"}:
            yaml.load(path.read_text(encoding="utf-8"), Loader=_UniqueKeyLoader)


def test_duplicate_key_validation_rejects_hidden_runtime_pin() -> None:
    fixture = Path(__file__).parent / "fixtures" / "ci_python_standard" / "duplicate-runtime.yml"
    with pytest.raises(yaml.constructor.ConstructorError, match="duplicate key 'python-version'"):
        yaml.load(fixture.read_text(encoding="utf-8"), Loader=_UniqueKeyLoader)


def test_duplicate_key_validation_allows_explicit_merge_overrides() -> None:
    document = "base: &base {python-version: '3.13'}\njob: {<<: *base, python-version: '3.14'}"
    loaded = yaml.load(document, Loader=_UniqueKeyLoader)
    assert loaded["job"]["python-version"] == "3.14"


def test_duplicate_key_validation_rejects_duplicate_keys_in_merge_operand() -> None:
    document = "job: {<<: &base {python-version: '3.12', python-version: '3.14'}}"
    with pytest.raises(yaml.constructor.ConstructorError, match="duplicate key 'python-version'"):
        yaml.load(document, Loader=_UniqueKeyLoader)


def test_runtime_scan_rejects_python_matrix_reference() -> None:
    document = """jobs:
  test:
    strategy:
      matrix:
        python: ['3.14', '3.12']
    steps:
      - uses: actions/setup-python@v6
        with:
          python-version: ${{ matrix.python }}
"""
    pins = list(_runtime_pins(yaml.safe_load(document), "matrix.yml"))
    assert any(_contains_old_runtime(value) for _, value in pins)
    assert ("matrix.yml.jobs.test.strategy.matrix.python", ["3.14", "3.12"]) in pins


@pytest.mark.parametrize("versions", ["3.14\n3.12\n", "3.14\n3.12.11\n", "3.14\r\n 3.12 \r\n"])
def test_runtime_scan_rejects_multiline_python_input(versions: str) -> None:
    assert _contains_old_runtime(versions)
    assert not _contains_old_runtime("3.13\n3.14\n")


@pytest.mark.parametrize("reuse", ["*override", "[*override]"])
def test_duplicate_key_validation_allows_reused_flattened_anchor(reuse: str) -> None:
    document = (
        "base: &base {python-version: '3.13'}\n"
        "override: &override {<<: *base, python-version: '3.14'}\n"
        "job: {<<: " + reuse + "}\n"
    )
    loaded = yaml.load(document, Loader=_UniqueKeyLoader)
    assert loaded["job"]["python-version"] == "3.14"


@pytest.mark.parametrize("versions", ['[\n  "3.12",\n  "3.14"\n]', '[\n  "3.14",\n  "3.12"\n]'])
def test_runtime_scan_rejects_multiline_json_runtime_array(versions: str) -> None:
    assert _contains_old_runtime(versions)
    assert not _contains_old_runtime('[\n  "3.13",\n  "3.14"\n]')


def test_duplicate_key_validation_rejects_repeated_merge_key() -> None:
    document = "job: {<<: {python-version: '3.12'}, <<: {python-version: '3.14'}}"
    with pytest.raises(yaml.constructor.ConstructorError, match="duplicate key '<<'"):
        yaml.load(document, Loader=_UniqueKeyLoader)


def test_duplicate_key_validation_allows_single_merge_key_sequence() -> None:
    document = "job: {<<: [{python-version: '3.14'}, {python-version: '3.13'}]}"
    loaded = yaml.load(document, Loader=_UniqueKeyLoader)
    assert loaded == yaml.safe_load(document)
    assert "python-version" in loaded["job"]


def test_runtime_standard_detects_publication_guard_315_break_and_revert(
    workflow_directory: Path,
) -> None:
    path = workflow_directory / "publication-guard.yml"
    original = path.read_text(encoding="utf-8")
    test_workflow_python_pins_follow_standard()
    broken = original.replace("python-version: '3.14'", "python-version: '3.15'", 1)
    assert broken != original, "The probe must change the publication-guard Python pin"
    try:
        path.write_text(broken, encoding="utf-8")
        with pytest.raises(AssertionError, match=r"\['3\.15'\] == \['3\.14'\]"):
            test_workflow_python_pins_follow_standard()
    finally:
        path.write_text(original, encoding="utf-8")
    test_workflow_python_pins_follow_standard()


def test_runtime_standard_detects_dependabot_auto_lock_315_break_and_revert(
    workflow_directory: Path,
) -> None:
    path = workflow_directory / "maint-dependabot-auto-lock.yml"
    original = path.read_text(encoding="utf-8")
    test_workflow_python_pins_follow_standard()
    broken = original.replace("python-version: '3.14'", "python-version: '3.15'", 1)
    assert broken != original, "The probe must change the maint-dependabot-auto-lock Python pin"
    try:
        path.write_text(broken, encoding="utf-8")
        with pytest.raises(
            AssertionError,
            match=r"Unapproved Python 3\.15\+ runtime pins remain: .*maint-dependabot-auto-lock\.yml",
        ):
            test_workflow_python_pins_follow_standard()
    finally:
        path.write_text(original, encoding="utf-8")
    test_workflow_python_pins_follow_standard()


@pytest.mark.parametrize("key", sorted(RUNTIME_KEYS))
@pytest.mark.parametrize(
    "value",
    [
        "3.15",
        3.15,
        ["3.14", "3.15"],
        '["3.14", "3.15"]',
        "3.14\n3.15\n",
        "3.15.2",
        "3.16",
        "pypy-3.15",
        "~3.15",
    ],
)
def test_runtime_standard_rejects_unapproved_315_pins(
    workflow_directory: Path, key: str, value: Any
) -> None:
    document = {"jobs": {"probe": {"steps": [{"with": {key: value}}]}}}
    (workflow_directory / "probe.yml").write_text(yaml.safe_dump(document), encoding="utf-8")

    with pytest.raises(
        AssertionError,
        match=rf"Unapproved Python 3\.15\+ runtime pins remain: .*probe\.yml\.jobs\.probe\.steps\[0\]\.with\.{key}",
    ):
        test_workflow_python_pins_follow_standard()


def test_future_runtime_scan_rejects_python_matrix_reference() -> None:
    document = """jobs:
  test:
    strategy:
      matrix:
        python: ['3.14', '3.15']
    steps:
      - uses: actions/setup-python@v6
        with:
          python-version: ${{ matrix.python }}
"""
    pins = list(_runtime_pins(yaml.safe_load(document), "matrix.yml"))
    assert any(_contains_future_runtime(value) for _, value in pins)
    assert ("matrix.yml.jobs.test.strategy.matrix.python", ["3.14", "3.15"]) in pins


@pytest.mark.parametrize(
    "value",
    ["3.150", '"3.150"', "13.15", "3.13", "3.14", "1.3.15", "3.160", "13.16", "1.3.16"],
)
def test_future_runtime_scan_preserves_other_version_tokens(value: str) -> None:
    assert not _contains_future_runtime(value)


def _has_workflow_python_cap(config: dict[str, Any]) -> bool:
    narrowing_keys = (
        "matchFileNames",
        "matchPaths",
        "matchUpdateTypes",
        "excludePackageNames",
        "excludePackagePatterns",
    )
    rules = config.get("packageRules", [])
    return any(
        isinstance(rule, dict)
        and rule.get("enabled", True) is True
        and "github-actions" in rule.get("matchManagers", [])
        and {"actions/python-versions", "python"}.issubset(set(rule.get("matchPackageNames", [])))
        and rule.get("allowedVersions") == "<3.15"
        and not any(rule.get(key) for key in narrowing_keys)
        for rule in rules
    )


def test_renovate_config_caps_workflow_python_below_315() -> None:
    config = json.loads(RENOVATE_CONFIG.read_text(encoding="utf-8"))
    assert _has_workflow_python_cap(config), (
        ".github/renovate.json must cap github-actions actions/python-versions below 3.15 "
        "without narrowing filters so Renovate does not bump workflow pins past Python 3.14"
    )


@pytest.mark.parametrize(
    "config",
    [
        {},
        {
            "packageRules": [
                {
                    "enabled": False,
                    "matchManagers": ["github-actions"],
                    "matchPackageNames": ["actions/python-versions", "python"],
                    "allowedVersions": "<3.15",
                }
            ]
        },
        {
            "packageRules": [
                {
                    "matchManagers": ["github-actions"],
                    "matchPackageNames": ["actions/python-versions", "python"],
                    "allowedVersions": "<3.16",
                }
            ]
        },
        {
            "packageRules": [
                {
                    "matchManagers": ["github-actions"],
                    "matchPackageNames": ["python"],
                    "allowedVersions": "<3.15",
                }
            ]
        },
        {
            "packageRules": [
                {
                    "matchManagers": ["github-actions"],
                    "matchPackageNames": ["actions/python-versions", "python"],
                    "matchFileNames": [".github/workflows/ci.yml"],
                    "allowedVersions": "<3.15",
                }
            ]
        },
        {
            "packageRules": [
                {
                    "matchManagers": ["github-actions"],
                    "matchPackageNames": ["actions/python-versions", "python"],
                    "matchUpdateTypes": ["major"],
                    "allowedVersions": "<3.15",
                }
            ]
        },
    ],
)
def test_renovate_config_cap_rejects_missing_or_narrowed_rule(config: dict[str, Any]) -> None:
    assert not _has_workflow_python_cap(config)


def test_ci_python_versions_env_matches_standard() -> None:
    env_path = WORKFLOWS / "ci-python-versions.env"
    values = {}
    for line in env_path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, value = stripped.split("=", 1)
        values[key.strip()] = value.strip()
    assert values.get("CI_PYTHON_VERSIONS", "").split(",") in SHARED_ENV_VERSIONS
    assert values.get("CI_PYTHON_VERSION") == "3.14"
