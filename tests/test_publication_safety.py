"""Exercise the publication guard through its dependency-free command line."""

import importlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts/check_publication_safety.py"


@pytest.fixture
def tmp_path(tmp_path):
    """Give each synthetic research tree an isolated parent directory."""
    root = tmp_path / "research"
    root.mkdir()
    return root


def allowlist_for(root: Path) -> Path:
    return root / ".publication-allow"


def run_guard(root, allowlist=None):
    cmd = [sys.executable, str(SCRIPT), "--root", str(root)]
    if allowlist is not None:
        cmd.extend(["--allowlist", str(allowlist)])
    return subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        check=False,
    )


def load_scanner():
    return importlib.import_module("scripts.check_publication_safety")


@pytest.mark.parametrize(
    ("content", "rule"),
    [
        ("/Users/example/file", "home-path"),
        *[
            (prefix + "SENSITIVE_SENTINEL", "credential")
            for prefix in (
                "sk-ant-",
                "sk-proj-",
                "ghp_",
                "github_pat_",
                "lsv2_",
                "crsr_",
                "AIza",
            )
        ],
        *[
            (prefix + "SYNTHETIC_SUFFIX-123_abc", "credential")
            for prefix in (
                "gho_",
                "ghs_",
                "ghu_",
                "ghr_",
                "sk-svcacct-",
                "xoxb-",
                "xoxp-",
                "xoxa-",
                "xoxr-",
                "xoxs-",
            )
        ],
        ("AKIAABCDEFGH12345678", "credential"),
        ("-----BEGIN PRIVATE KEY-----", "private-key"),
        ("-----BEGIN ENCRYPTED PRIVATE KEY-----", "private-key"),
        ("-----BEGIN RSA PRIVATE KEY-----", "private-key"),
        ("-----BEGIN OPENSSH PRIVATE KEY-----", "private-key"),
        ("clones/Repo/file.py", "scratch-path"),
        ("/private/tmp/draft", "scratch-path"),
        ("scratchpad/notes", "scratch-path"),
        ("worker.local:8080", "internal-host"),
        ("http://localhost:8000/", "internal-host"),
    ],
)
def test_each_rule_reports_location_without_content(tmp_path, content, rule):
    (tmp_path / "report.bin").write_bytes(b"\xff\x00first line\n" + content.encode())
    result = run_guard(tmp_path)
    assert result.returncode == 1
    assert f"report.bin:2: {rule}" in result.stdout
    assert "files_scanned=1" in result.stdout
    assert content not in result.stdout
    assert "SENSITIVE_SENTINEL" not in result.stdout + result.stderr
    assert "SYNTHETIC_SUFFIX" not in result.stdout + result.stderr
    assert "ABCDEFGH12345678" not in result.stdout + result.stderr


@pytest.mark.parametrize(
    "content",
    [
        "Docs mention gho_ and AKIA without embedding a token.\n",
        "gho_short\n",
        "ghs_tooshort\n",
        "AKIA\n",
        "AKIA123\n",
        "MAKIAABCDEFGH12345678\n",
        "xoxb-short\n",
    ],
)
def test_bounded_credential_negatives_do_not_flag_prose_or_short_tokens(tmp_path, content):
    (tmp_path / "report.md").write_text(content)
    result = run_guard(tmp_path)
    assert result.returncode == 0
    assert "credential=0" in result.stdout


def test_all_hits_and_rule_totals_are_reported(tmp_path):
    (tmp_path / "one").write_text("ghp_fake ghp_fake\nclones/project\n")
    (tmp_path / "two").write_text("localhost:8000\n")
    result = run_guard(tmp_path)
    assert result.returncode == 1
    for expected in (
        "one:1: credential (2 hit(s))",
        "one:2: scratch-path",
        "two:1: internal-host",
        "files_scanned=2",
        "credential=2",
        "home-path=0",
        "private-key=0",
    ):
        assert expected in result.stdout


def test_all_rules_on_one_line_are_reported_even_with_an_exception(tmp_path):
    (tmp_path / "report.txt").write_text(
        "Public introduction\n"
        "/Users/example clones/example localhost:8000 "
        "BEGIN RSA PRIVATE KEY ghp_SYNTHETIC\n"
    )
    expected_rules = ("home-path", "credential", "private-key", "scratch-path", "internal-host")

    result = run_guard(tmp_path)

    assert result.returncode == 1
    for rule in expected_rules:
        assert result.stdout.count(f"report.txt:2: {rule} (1 hit(s))") == 1
    assert result.stdout.splitlines()[-1] == (
        "files_scanned=1 home-path=1 credential=1 private-key=1 "
        "scratch-path=1 internal-host=1 allowed_hits=0 errors=0"
    )

    allowlist_for(tmp_path).write_text(
        "report.txt:home-path # Reviewed synthetic documentation example.\n"
    )
    result = run_guard(tmp_path)

    assert result.returncode == 1
    assert "report.txt:2: home-path" not in result.stdout
    for rule in expected_rules[1:]:
        assert result.stdout.count(f"report.txt:2: {rule} (1 hit(s))") == 1
    assert result.stdout.splitlines()[-1] == (
        "files_scanned=1 home-path=0 credential=1 private-key=1 "
        "scratch-path=1 internal-host=1 allowed_hits=1 errors=0"
    )
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert not result.stderr


def test_clean_tree_and_zeros(tmp_path):
    (tmp_path / "report.md").write_text("Public research report.\n")
    result = run_guard(tmp_path)
    assert result.returncode == 0
    for expected in (
        "files_scanned=1",
        "home-path=0",
        "credential=0",
        "private-key=0",
        "scratch-path=0",
        "internal-host=0",
        "errors=0",
    ):
        assert expected in result.stdout


def test_hidden_nested_files_are_scanned_alongside_root_findings(tmp_path):
    nested = tmp_path / ".archive" / "exports"
    nested.mkdir(parents=True)
    (nested / ".report.bin").write_bytes(
        b"\xff\x00Public introduction\nclones/example localhost:8000\n"
    )
    (tmp_path / "report.md").write_text("Public introduction\n/Users/example/report\n")
    (nested / "clean.md").write_text("Public content\n")

    result = run_guard(tmp_path)

    assert result.returncode == 1
    for expected in (
        ".archive/exports/.report.bin:2: scratch-path (1 hit(s))",
        ".archive/exports/.report.bin:2: internal-host (1 hit(s))",
        "report.md:2: home-path (1 hit(s))",
        "files_scanned=3",
        "home-path=1 credential=0 private-key=0 scratch-path=1 internal-host=1",
        "allowed_hits=0 errors=0",
    ):
        assert expected in result.stdout
    assert "example" not in result.stdout + result.stderr
    assert not result.stderr


@pytest.mark.parametrize("missing", [False, True])
def test_empty_or_missing_tree_fails(tmp_path, missing):
    result = run_guard(tmp_path / "missing" if missing else tmp_path)
    assert result.returncode == 1
    assert "zero files scanned" in result.stdout


def test_allowlist_is_exact_and_rule_specific(tmp_path):
    (tmp_path / "fixture").write_text("ghp_synthetic\n")
    allowlist_for(tmp_path).write_text(
        "fixture:credential # Synthetic scanner regression example.\n"
    )
    result = run_guard(tmp_path)
    assert result.returncode == 0
    assert "allowed_hits=1" in result.stdout
    (tmp_path / "fixture").write_text("ghp_synthetic\nclones/example\n")
    (tmp_path / "other").write_text("ghp_synthetic\n")
    result = run_guard(tmp_path)
    assert result.returncode == 1
    assert "fixture:2: scratch-path" in result.stdout
    assert "other:1: credential" in result.stdout


@pytest.mark.parametrize("reason", [" # Synthetic regression fixture.", "", " # "])
def test_explicit_allowlist_overrides_default_and_requires_reason(tmp_path, reason):
    (tmp_path / "fixture").write_text("clones/example\n")
    # A valid default must not mask an invalid explicitly selected allowlist.
    allowlist_for(tmp_path).write_text("fixture:scratch-path # Default fixture exception.\n")
    explicit = tmp_path.parent / "reviewed-allowlist"
    explicit.write_text(f"fixture:scratch-path{reason}\n")

    result = run_guard(tmp_path, explicit)

    # The unselected local policy is still scanned as publication content.
    assert "files_scanned=2" in result.stdout
    if reason.strip() == "# Synthetic regression fixture.":
        assert result.returncode == 0
        assert "allowed_hits=1" in result.stdout
        assert "scratch-path=0" in result.stdout
    else:
        assert result.returncode == 1
        assert "expected exact path:rule # reason" in result.stdout
        assert "fixture:1: scratch-path" in result.stdout
        assert "allowed_hits=0" in result.stdout


@pytest.mark.parametrize(
    "entry",
    [
        "fixture:credential",
        "fixture:credential # ",
        "fixture:unknown # reason",
        "../fixture:credential # reason",
        "/fixture:credential # reason",
        "*:credential # reason",
        "missing:credential # reason",
    ],
)
def test_invalid_allowlist_fails(tmp_path, entry):
    (tmp_path / "fixture").write_text("Public content\n")
    allowlist_for(tmp_path).write_text(entry + "\n")
    result = run_guard(tmp_path)
    assert result.returncode == 1
    assert "ERROR: .publication-allow:1:" in result.stdout


def test_allowlist_itself_is_scanned(tmp_path):
    (tmp_path / "fixture").write_text("Public content\n")
    allowlist_for(tmp_path).write_text("fixture:credential # ghp_synthetic\n")
    result = run_guard(tmp_path)
    assert result.returncode == 1
    assert ".publication-allow:1: credential" in result.stdout


@pytest.mark.parametrize("explicit", [False, True])
def test_invalid_utf8_policy_fails_and_preserves_all_findings(tmp_path, explicit):
    (tmp_path / "report.md").write_text("Public introduction\nclones/example\n")
    policy = tmp_path.parent / "reviewed-policy" if explicit else allowlist_for(tmp_path)
    policy.write_bytes(
        b"report.md:scratch-path # Reviewed example.\n"
        b"# Invalid UTF-8: \xff\n"
        b"# scratchpad/POLICY_SENTINEL\n"
    )

    result = run_guard(tmp_path, policy if explicit else None)

    assert result.returncode == 1
    assert "ERROR: .publication-allow: cannot read UTF-8 allowlist" in result.stdout
    assert "report.md:2: scratch-path (1 hit(s))" in result.stdout
    assert ".publication-allow:3: scratch-path (1 hit(s))" in result.stdout
    assert "files_scanned=1" in result.stdout
    assert "scratch-path=2" in result.stdout
    assert "allowed_hits=0" in result.stdout
    assert "errors=1" in result.stdout
    assert "POLICY_SENTINEL" not in result.stdout + result.stderr
    assert not result.stderr


@pytest.mark.parametrize("has_hit", [False, True])
def test_missing_explicit_allowlist_fails_and_continues_scan(tmp_path, has_hit):
    content = "clones/example\n" if has_hit else "Public content\n"
    (tmp_path / "report.md").write_text(content)
    allowlist_for(tmp_path).write_text("report.md:scratch-path # Reviewed fixture.\n")

    result = run_guard(tmp_path, tmp_path.parent / "missing-policy")

    assert result.returncode == 1
    assert "explicitly selected allowlist does not exist" in result.stdout
    assert "files_scanned=2" in result.stdout
    assert "allowed_hits=0" in result.stdout
    assert "errors=1" in result.stdout
    if has_hit:
        assert "report.md:1: scratch-path (1 hit(s))" in result.stdout


def test_allowlist_cannot_self_allow(tmp_path):
    allowlist_for(tmp_path).write_text(
        ".publication-allow:credential # attempt to bypass self-scan\n"
    )
    result = run_guard(tmp_path)
    assert result.returncode == 1
    assert (
        "ERROR: .publication-allow:1: cannot allowlist the allowlist file itself" in result.stdout
    )


@pytest.mark.parametrize("directory", [False, True])
def test_symlinks_cannot_hide_or_import_content(tmp_path, directory):
    root = tmp_path / "research"
    root.mkdir()
    target = tmp_path / "outside"
    if directory:
        target.mkdir()
    else:
        target.write_text("Public content")
    (root / "link").symlink_to(target, target_is_directory=directory)
    result = run_guard(root)
    assert result.returncode == 1
    assert "symlinks are not allowed" in result.stdout


def test_named_pipe_fails_without_blocking_other_findings(tmp_path):
    os.mkfifo(tmp_path / "a-pipe")
    (tmp_path / "report.md").write_text("Public introduction\nclones/example\n")

    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(tmp_path)],
        capture_output=True,
        text=True,
        check=False,
        timeout=5,
    )

    assert result.returncode == 1
    assert "ERROR: a-pipe: not a regular file" in result.stdout
    assert "report.md:2: scratch-path (1 hit(s))" in result.stdout
    assert "files_scanned=1" in result.stdout
    assert "errors=1" in result.stdout


@pytest.mark.parametrize("location", ["local", "explicit"])
@pytest.mark.parametrize("kind", ["pipe", "directory"])
def test_nonregular_allowlist_fails_without_blocking_scan(tmp_path, location, kind):
    (tmp_path / "report.md").write_text("Public introduction\nclones/example\n")
    policy = {
        "local": tmp_path / ".publication-allow",
        "explicit": tmp_path.parent / "reviewed-policy",
    }[location]
    if kind == "pipe":
        os.mkfifo(policy)
    else:
        policy.mkdir()
    cmd = [sys.executable, str(SCRIPT), "--root", str(tmp_path)]
    if location == "explicit":
        cmd.extend(["--allowlist", str(policy)])

    result = subprocess.run(cmd, capture_output=True, text=True, check=False, timeout=5)

    assert result.returncode == 1
    assert "ERROR: .publication-allow: not a regular file" in result.stdout
    assert "report.md:2: scratch-path (1 hit(s))" in result.stdout
    assert "files_scanned=1" in result.stdout
    assert "allowed_hits=0" in result.stdout
    assert "errors=1" in result.stdout


def test_publication_guard_workflow_runs_prepare_then_scan():
    workflow = (REPO / ".github/workflows/publication-guard.yml").read_text()
    assert "prepare_publication.py" in workflow
    assert "check_publication_safety.py --root" in workflow
    assert "resolve_allowlist" in workflow
    assert "policy_scope" in workflow
    assert workflow.count('--allowlist "$selected_allowlist"') == 2
    assert workflow.index("prepare_publication.py") < workflow.index(
        "check_publication_safety.py --root"
    )


def _run_publication_workflow_shell(root: Path) -> list[subprocess.CompletedProcess[str]]:
    """Execute actual blocks with the runner's output-expression substitution."""

    repo = root.parent
    workflow_root = repo / "research-program"
    root.rename(workflow_root)
    shutil.copytree(REPO / "scripts", repo / "scripts")
    workflow = yaml.safe_load((REPO / ".github/workflows/publication-guard.yml").read_text())
    steps = workflow["jobs"]["publication-safety"]["steps"]
    runnable = {step["name"]: step for step in steps if "run" in step}
    output = repo / "github-output"
    env = {**os.environ, "GITHUB_OUTPUT": str(output)}
    results = [
        subprocess.run(
            ["bash", "-c", runnable["Resolve publication policy"]["run"]],
            cwd=repo,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
    ]
    outputs = dict(line.split("=", 1) for line in output.read_text().splitlines())

    def render(value: str) -> str:
        for key, output_value in outputs.items():
            value = value.replace(
                "${{ steps.publication-policy.outputs." + key + " }}", output_value
            )
        return value

    for name in ("Check published research", "Prepare publication staging copy"):
        step = runnable[name]
        step_env = {**env, **{key: render(value) for key, value in step.get("env", {}).items()}}
        results.append(
            subprocess.run(
                ["bash", "-c", render(step["run"])],
                cwd=repo,
                env=step_env,
                capture_output=True,
                text=True,
                check=False,
            )
        )
    return results


@pytest.mark.parametrize("scope", ["local", "root"])
def test_publication_workflow_treats_output_paths_as_data(tmp_path, scope):
    repo = tmp_path / "literal$(touch injected)"
    root = repo / "content"
    root.mkdir(parents=True)
    (root / "evidence.txt").write_text("Public content\n")
    policy = root / ".publication-allow" if scope == "local" else repo / ".publication-allow"
    policy.write_text("# Reviewed empty policy.\n")

    results = _run_publication_workflow_shell(root)

    assert not (repo / "injected").exists(), "workflow output became shell code"
    assert [result.returncode for result in results] == [0, 0, 0], [
        result.stderr for result in results
    ]


def test_publication_guard_actual_workflow_shell_preserves_policy_parity(tmp_path):
    fixture = tmp_path / "evidence.txt"
    fixture.write_text("-----BEGIN PRIVATE KEY-----\nSYNTHETIC_TEST_MARKER")
    (tmp_path.parent / ".publication-allow").write_text("# Root policy denies the fixture.\n")
    (tmp_path / ".publication-allow").write_text(
        "evidence.txt:private-key # Reviewed synthetic incomplete-key fixture.\n"
    )

    results = _run_publication_workflow_shell(tmp_path)

    assert [result.returncode for result in results] == [0, 0, 0]


def test_publication_guard_actual_workflow_shell_uses_root_fallback(tmp_path):
    fixture = tmp_path / "evidence.txt"
    fixture.write_text("-----BEGIN PRIVATE KEY-----\nSYNTHETIC_TEST_MARKER")
    (tmp_path.parent / ".publication-allow").write_text(
        "evidence.txt:private-key # Reviewed synthetic root fallback fixture.\n"
    )

    results = _run_publication_workflow_shell(tmp_path)

    assert [result.returncode for result in results] == [0, 0, 0]


@pytest.mark.parametrize("target", ["root-policy", "missing-policy"])
def test_publication_guard_actual_workflow_shell_rejects_local_policy_symlinks(tmp_path, target):
    (tmp_path / "evidence.txt").write_text("Public content\n")
    (tmp_path.parent / ".publication-allow").write_text("# Root fallback policy.\n")
    if target == "root-policy":
        (tmp_path / ".publication-allow").symlink_to(tmp_path.parent / ".publication-allow")
    else:
        (tmp_path / ".publication-allow").symlink_to(target)

    results = _run_publication_workflow_shell(tmp_path)

    assert results[0].returncode == 0
    assert results[1].returncode == 1
    assert results[2].returncode == 1


def test_publication_guard_actual_workflow_shell_rejects_invalid_local_policy(tmp_path):
    """Malformed local policy must fail closed; a permissive root policy is not used."""
    (tmp_path / "evidence.txt").write_text("clones/SYNTHETIC_ONLY\n")
    (tmp_path.parent / ".publication-allow").write_text(
        "evidence.txt:scratch-path # Reviewed root fallback that must not apply.\n"
    )
    (tmp_path / ".publication-allow").write_text("evidence.txt:scratch-path\n")

    results = _run_publication_workflow_shell(tmp_path)

    assert results[0].returncode == 0
    assert results[1].returncode == 1
    assert "ERROR: .publication-allow:" in results[1].stdout
    assert "allowed_hits=0" in results[1].stdout
    assert results[2].returncode == 1


def test_publication_staging_reuses_selected_local_or_root_policy(tmp_path, monkeypatch):
    scanner = load_scanner()
    prepare = importlib.import_module("scripts.prepare_publication")
    repo = tmp_path.parent
    monkeypatch.setattr(scanner, "REPO_ROOT", repo)
    monkeypatch.setattr(scanner, "DEFAULT_ROOT", tmp_path)
    root_policy = repo / ".publication-allow"
    fixture = "evidence.txt"
    content = "-----BEGIN PRIVATE KEY-----\nSYNTHETIC_TEST_MARKER"

    def stage_and_check() -> tuple[Path, Path]:
        selected = scanner.resolve_allowlist(tmp_path, None)
        staging = repo / "staging"
        shutil.copytree(tmp_path, staging)
        staged_policy = (
            staging / ".publication-allow"
            if selected == tmp_path / ".publication-allow"
            else selected
        )
        prepare.prepare_copy(staging, staged_policy)
        assert scanner.scan(staging, staged_policy) == 0
        return selected, staged_policy

    (tmp_path / fixture).write_text(content)
    root_policy.write_text("# Root policy intentionally does not approve the fixture.\n")
    (tmp_path / ".publication-allow").write_text(
        f"{fixture}:private-key # Reviewed synthetic incomplete-key fixture.\n"
    )
    selected, staged_policy = stage_and_check()
    assert selected == tmp_path / ".publication-allow"
    assert staged_policy == repo / "staging" / ".publication-allow"

    shutil.rmtree(repo / "staging")
    (tmp_path / ".publication-allow").unlink()
    root_policy.write_text(f"{fixture}:private-key # Reviewed synthetic fallback fixture.\n")
    selected, staged_policy = stage_and_check()
    assert selected == root_policy
    assert staged_policy == root_policy


def test_dangling_local_policy_never_falls_back_to_root_policy(tmp_path, monkeypatch):
    scanner = load_scanner()
    prepare = importlib.import_module("scripts.prepare_publication")
    repo = tmp_path.parent
    monkeypatch.setattr(scanner, "REPO_ROOT", repo)
    monkeypatch.setattr(scanner, "DEFAULT_ROOT", tmp_path)
    (tmp_path / "evidence.txt").write_text("Public content\n")
    (repo / ".publication-allow").write_text("# Root fallback policy.\n")
    (tmp_path / ".publication-allow").symlink_to("missing-policy")

    selected = scanner.resolve_allowlist(tmp_path, None)
    assert selected == tmp_path / ".publication-allow"
    assert scanner.scan(tmp_path) == 1
    with pytest.raises(ValueError, match="allowlist"):
        prepare.prepare_copy(tmp_path, selected)


@pytest.mark.parametrize(
    "result,expected",
    [
        ("success", "success"),
        ("failure", "failure"),
        ("cancelled", "failure"),
        ("skipped", "failure"),
    ],
)
@pytest.mark.parametrize("seal_result", ["success", "failure", "cancelled", "skipped"])
def test_gate_summary_enforces_publication_even_when_python_skips(
    tmp_path, result, expected, seal_result
):
    # Execute the actual Gate aggregation script; no duplication of its logic.
    workflow = (REPO / ".github/workflows/pr-00-gate.yml").read_text()
    block = workflow.split("      - name: Summarize results\n", 1)[1]
    block = block.split("        run: |\n", 1)[1].split("\n      - name:", 1)[0]
    script = "\n".join(line[10:] for line in block.splitlines())
    output = tmp_path / "output"
    env = {
        **os.environ,
        "GITHUB_OUTPUT": str(output),
        "DETECT_RESULT": "success",
        "PYTHON_RESULT": "skipped",
        "PUBLICATION_RESULT": result,
        "DELIVERY_SEAL_RESULT": seal_result,
    }
    subprocess.run(["bash", "-c", script], env=env, check=True, capture_output=True)
    # Failed publication remains a failure even when the seal is unavailable.
    # A passed publication cannot waive an unsuccessful generated-delivery seal.
    verdict = (
        expected
        if expected == "failure" or seal_result == "success"
        else {"failure": "failure", "cancelled": "error", "skipped": "pending"}[seal_result]
    )
    assert f"state={verdict}\n" in output.read_text()
    summary = yaml.safe_load(workflow)["jobs"]["summary"]
    assert {"detect", "python-ci", "publication-safety", "generated-delivery-seal"} <= set(
        summary["needs"]
    )
    assert summary["steps"][1]["env"]["PUBLICATION_RESULT"] == (
        "${{ needs.publication-safety.result || 'skipped' }}"
    )
    assert summary["steps"][1]["env"]["DELIVERY_SEAL_RESULT"] == (
        "${{ needs.generated-delivery-seal.result || 'skipped' }}"
    )


def test_unreadable_directory_fails_closed(tmp_path, monkeypatch, capsys):
    scanner = load_scanner()
    (tmp_path / "report.md").write_text("Public content\n")
    real_walk = Path.walk

    def walk_with_error(self, *, on_error=None, follow_symlinks=True):
        if self == tmp_path and on_error is not None:
            on_error(OSError(13, "Permission denied"))
            return iter(())
        return real_walk(self, on_error=on_error, follow_symlinks=follow_symlinks)

    monkeypatch.setattr(Path, "walk", walk_with_error)
    allowlist = tmp_path / "allowlist"
    result = scanner.scan(tmp_path, allowlist)
    output = capsys.readouterr().out
    assert result == 1
    assert "ERROR: research tree contains an unreadable directory" in output


@pytest.mark.parametrize("failed_name", ["a-unreadable.md", "z-unreadable.md"])
def test_unreadable_file_preserves_other_findings(tmp_path, monkeypatch, capsys, failed_name):
    scanner = load_scanner()
    (tmp_path / failed_name).write_text("Public content\n")
    (tmp_path / "report.md").write_text("Public introduction\nclones/PRIVATE_SENTINEL\n")
    (tmp_path / "second.md").write_text("localhost:8000 localhost:9000\n")
    real_read_bytes = Path.read_bytes

    def read_bytes_with_error(self):
        if self.name == failed_name:
            raise OSError(13, "PRIVATE_ERROR_SENTINEL")
        return real_read_bytes(self)

    monkeypatch.setattr(Path, "read_bytes", read_bytes_with_error)
    result = scanner.scan(tmp_path)
    captured = capsys.readouterr()
    output = captured.out
    assert result == 1
    assert f"ERROR: {failed_name}: cannot read file" in output
    assert "report.md:2: scratch-path (1 hit(s))" in output
    assert "second.md:1: internal-host (2 hit(s))" in output
    assert output.splitlines()[-1] == (
        "files_scanned=2 home-path=0 credential=0 private-key=0 "
        "scratch-path=1 internal-host=2 allowed_hits=0 errors=1"
    )
    assert "PRIVATE_SENTINEL" not in output + captured.err
    assert "PRIVATE_ERROR_SENTINEL" not in output + captured.err
    assert not captured.err


@pytest.mark.parametrize("explicit", [False, True])
@pytest.mark.parametrize("read_method", ["read_text", "read_bytes"])
def test_policy_read_failure_preserves_findings(
    tmp_path, monkeypatch, capsys, explicit, read_method
):
    scanner = load_scanner()
    (tmp_path / "report.md").write_text("Public introduction\nclones/example\n")
    policy = tmp_path.parent / "reviewed-policy" if explicit else allowlist_for(tmp_path)
    policy.write_text("# No exceptions.\n")
    original_read = getattr(Path, read_method)

    def fail_policy_read(self, *args, **kwargs):
        if self == policy:
            raise PermissionError("PRIVATE_ERROR_SENTINEL")
        return original_read(self, *args, **kwargs)

    monkeypatch.setattr(Path, read_method, fail_policy_read)

    result = scanner.scan(tmp_path, policy if explicit else None)
    captured = capsys.readouterr()

    assert result == 1
    error = "cannot read UTF-8 allowlist" if read_method == "read_text" else "cannot read file"
    assert f"ERROR: .publication-allow: {error}" in captured.out
    assert "report.md:2: scratch-path (1 hit(s))" in captured.out
    assert captured.out.splitlines()[-1] == (
        "files_scanned=1 home-path=0 credential=0 private-key=0 "
        "scratch-path=1 internal-host=0 allowed_hits=0 errors=1"
    )
    assert "PRIVATE_ERROR_SENTINEL" not in captured.out + captured.err
    assert not captured.err


@pytest.mark.parametrize("suffix", [".json", ".jsonl"])
@pytest.mark.parametrize(
    "encoded,rule",
    [
        (r"ghp\u005fSYNTHETIC_ONLY", "credential"),
        (r"\/Users\/example/file", "home-path"),
        (r"BEGIN RSA\u0020PRIVATE KEY", "private-key"),
        (r"clones\u002fRepo/file", "scratch-path"),
        (r"worker\u002elocal:8080", "internal-host"),
    ],
)
def test_encoded_json_strings_report_physical_location(tmp_path, suffix, encoded, rule):
    root = tmp_path / "research"
    root.mkdir()
    tmp_path = root
    path = tmp_path / ("report" + suffix)
    # Include a visible hit too: semantic scanning must not double-count it.
    line = r'{"visible": "ghp_VISIBLE", "nested": [{"' + encoded + r'": "' + encoded + r'"}]}'
    path.write_text("\n" + line + "\n")
    result = run_guard(tmp_path)
    assert result.returncode == 1
    expected = 3 if rule == "credential" else 2
    assert f"{path.name}:2: {rule} ({expected} hit(s))" in result.stdout
    assert "SYNTHETIC_ONLY" not in result.stdout + result.stderr
    allowlist_for(tmp_path).write_text(
        f"{path.name}:{rule} # Synthetic escaped fixture.\n"
        + (f"{path.name}:credential # Synthetic visible fixture.\n" if rule != "credential" else "")
    )
    assert run_guard(tmp_path).returncode == 0


def test_json_literal_escape_is_not_decoded_twice(tmp_path):
    (tmp_path / "safe.json").write_text(
        r'{"example": "ghp\\u005fEXAMPLE", "quote": "say \"hello\"", "n": 42}'
    )
    assert run_guard(tmp_path).returncode == 0


@pytest.mark.parametrize("suffix", [".json", ".jsonl"])
@pytest.mark.parametrize("malformed", [r'"bad\q"', '"unfinished'])
def test_allowlisted_findings_do_not_suppress_structured_errors(tmp_path, suffix, malformed):
    path = tmp_path / ("report" + suffix)
    path.write_text(r'{"example": "clones\/SYNTHETIC_ONLY", "invalid": ' + malformed + "\n")
    allowlist_for(tmp_path).write_text(
        f"{path.name}:scratch-path # Reviewed synthetic path example.\n"
    )

    result = run_guard(tmp_path)

    assert result.returncode == 1
    assert f"ERROR: {path.name}:1: invalid structured string" in result.stdout
    assert result.stdout.splitlines()[-1] == (
        "files_scanned=1 home-path=0 credential=0 private-key=0 "
        "scratch-path=0 internal-host=0 allowed_hits=1 errors=1"
    )
    assert "SYNTHETIC_ONLY" not in result.stdout + result.stderr
    assert not result.stderr


@pytest.mark.parametrize("suffix", [".json", ".jsonl"])
def test_invalid_json_string_does_not_hide_other_findings(tmp_path, suffix):
    path = tmp_path / ("report" + suffix)
    path.write_text(
        "\n"
        r'{"before": "clones\u002fexample", "invalid": "\q", '
        r'"after": "localhost\u003a8000", "raw": "scratchpad/example"}'
        "\n"
    )

    result = run_guard(tmp_path)

    assert result.returncode == 1
    assert f"ERROR: {path.name}:2: invalid structured string" in result.stdout
    assert f"{path.name}:2: scratch-path (2 hit(s))" in result.stdout
    assert f"{path.name}:2: internal-host (1 hit(s))" in result.stdout
    assert "files_scanned=1" in result.stdout
    assert "errors=1" in result.stdout
    assert "example" not in result.stdout + result.stderr
    assert not result.stderr


@pytest.mark.parametrize(
    "label",
    [
        "PRIVATE KEY",
        "ENCRYPTED PRIVATE KEY",
        "RSA PRIVATE KEY",
        "OPENSSH PRIVATE KEY",
        "EC PRIVATE KEY",
        "DSA PRIVATE KEY",
        "FUTURE PRIVATE KEY",
    ],
)
@pytest.mark.parametrize("suffix", [".txt", ".json", ".jsonl"])
def test_all_private_key_formats_are_rejected(tmp_path, label, suffix):
    import json

    content = f"-----BEGIN {label}-----\nSYNTHETIC_MATERIAL\n-----END {label}-----"
    if suffix != ".txt":
        content = json.dumps({"key": content}).replace("PRIVATE", r"PRIV\u0041TE")
    (tmp_path / ("evidence" + suffix)).write_text(content)
    result = run_guard(tmp_path)
    assert result.returncode == 1
    assert f"evidence{suffix}:1: private-key (1 hit(s))" in result.stdout
    assert "files_scanned=1" in result.stdout
    assert "SYNTHETIC_MATERIAL" not in result.stdout + result.stderr


@pytest.mark.parametrize("reason", [" # Reviewed synthetic fixture.", "", " # "])
def test_research_allowlist_contract_overrides_legacy(tmp_path, reason):
    (tmp_path / "fixture").write_text("ghp_SYNTHETIC\n")
    # The supported research-local policy wins, even when invalid; the legacy
    # policy must never silently rescue a missing justification.
    (tmp_path.parent / ".publication-allow").write_text("fixture:credential # Legacy fixture.\n")
    (tmp_path / ".publication-allow").write_text(f"fixture:credential{reason}\n")
    result = run_guard(tmp_path)
    assert "files_scanned=1" in result.stdout
    assert result.returncode == (0 if reason.strip() == "# Reviewed synthetic fixture." else 1)
    if result.returncode:
        assert "expected exact path:rule # reason" in result.stdout
    else:
        assert "allowed_hits=1" in result.stdout


@pytest.mark.parametrize("suffix", [".json", ".jsonl"])
@pytest.mark.parametrize("unfinished", ['"', '"Public text', '"trailing' + "\\", r'"escaped\"'])
def test_unterminated_json_string_fails_closed(tmp_path, suffix, unfinished):
    path = tmp_path / ("report" + suffix)
    path.write_text(unfinished)

    result = run_guard(tmp_path)

    assert result.returncode == 1
    assert f"ERROR: {path.name}:1: invalid structured string" in result.stdout
    assert "files_scanned=1" in result.stdout
    assert "errors=1" in result.stdout
    assert not result.stderr


@pytest.mark.parametrize("suffix", [".json", ".jsonl"])
def test_unterminated_json_preserves_findings_on_other_strings_and_lines(tmp_path, suffix):
    path = tmp_path / ("report" + suffix)
    path.write_text(
        r'{"earlier": "clones\/EXAMPLE", "unfinished": "localhost:8000'
        + "\n"
        + r'{"later": "scratchpad\/EXAMPLE"}'
        + "\n"
    )

    result = run_guard(tmp_path)

    assert result.returncode == 1
    assert f"{path.name}:1: scratch-path (1 hit(s))" in result.stdout
    assert f"{path.name}:1: internal-host (1 hit(s))" in result.stdout
    assert f"{path.name}:2: scratch-path (1 hit(s))" in result.stdout
    assert f"ERROR: {path.name}:1: invalid structured string" in result.stdout
    assert "scratch-path=2 internal-host=1" in result.stdout
    assert "errors=1" in result.stdout
    assert "EXAMPLE" not in result.stdout + result.stderr
    assert not result.stderr


def test_explicit_policy_overrides_research_local_policy(tmp_path):
    (tmp_path / "fixture").write_text("ghp_SYNTHETIC\n")
    (tmp_path / ".publication-allow").write_text("fixture:credential # Local fixture.\n")
    explicit = tmp_path.parent / "explicit-policy"
    explicit.write_text("# No exceptions.\n")
    result = run_guard(tmp_path, explicit)
    assert result.returncode == 1
    assert "fixture:1: credential" in result.stdout
    assert "allowed_hits=0" in result.stdout


def test_research_allowlist_is_scanned_once(tmp_path):
    (tmp_path / "fixture").write_text("Public content\n")
    (tmp_path / ".publication-allow").write_text("# ghp_SYNTHETIC\n")
    result = run_guard(tmp_path)
    assert result.returncode == 1
    assert result.stdout.count(".publication-allow:1: credential") == 1
    assert "credential=1" in result.stdout
    assert "files_scanned=1" in result.stdout


def test_policy_only_is_not_publication_content(tmp_path):
    (tmp_path / ".publication-allow").write_text("# No exceptions.\n")
    result = run_guard(tmp_path)
    assert result.returncode == 1
    assert "zero files scanned" in result.stdout


@pytest.mark.parametrize("has_report", [False, True])
def test_explicit_policy_parent_components_do_not_count_as_content(tmp_path, has_report):
    (tmp_path / "nested").mkdir()
    (tmp_path / ".publication-allow").write_text("# Reviewed policy.\n")
    if has_report:
        (tmp_path / "report.md").write_text("Public content\n")

    result = run_guard(tmp_path, tmp_path / "nested" / ".." / ".publication-allow")

    assert result.returncode == (0 if has_report else 1)
    assert f"files_scanned={int(has_report)}" in result.stdout
    if not has_report:
        assert "zero files scanned" in result.stdout


def test_dangling_research_policy_does_not_fall_back(tmp_path):
    (tmp_path / "fixture").write_text("ghp_SYNTHETIC\n")
    (tmp_path.parent / ".publication-allow").write_text("fixture:credential # Legacy fixture.\n")
    (tmp_path / ".publication-allow").symlink_to(tmp_path.parent / "missing-policy")
    result = run_guard(tmp_path)
    assert result.returncode == 1
    assert "symlinks are not allowed" in result.stdout
    assert "allowed_hits=0" in result.stdout


@pytest.mark.parametrize("nested", [False, True])
def test_custom_root_does_not_inherit_parent_exceptions(tmp_path, nested):
    root = tmp_path / "export" if nested else tmp_path
    root.mkdir(exist_ok=True)
    (root / "report.md").write_text("clones/example\n")
    parent_policy = root.parent / ".publication-allow"
    parent_policy.write_text("report.md:scratch-path # Reviewed for the parent tree only.\n")

    result = run_guard(root)

    assert result.returncode == 1
    assert "report.md:1: scratch-path (1 hit(s))" in result.stdout
    assert "allowed_hits=0" in result.stdout
    assert "errors=0" in result.stdout
    # The operator can still deliberately select a policy for an exported tree.
    assert run_guard(root, parent_policy).returncode == 0


@pytest.mark.parametrize("kind", ["valid", "pipe", "directory", "invalid-local", "linked-local"])
def test_canonical_root_retains_legacy_policy_validation(tmp_path, monkeypatch, capsys, kind):
    scanner = load_scanner()
    monkeypatch.setattr(scanner, "DEFAULT_ROOT", tmp_path)
    monkeypatch.setattr(scanner, "REPO_ROOT", tmp_path.parent)
    (tmp_path / "report.md").write_text("clones/example\n")
    legacy = tmp_path.parent / ".publication-allow"
    if kind == "pipe":
        os.mkfifo(legacy)
    elif kind == "directory":
        legacy.mkdir()
    else:
        legacy.write_text("report.md:scratch-path # Reviewed canonical research example.\n")
    if kind == "invalid-local":
        (tmp_path / ".publication-allow").write_text("report.md:scratch-path\n")
    elif kind == "linked-local":
        (tmp_path / ".publication-allow").symlink_to(tmp_path.parent / "missing-policy")

    result = scanner.scan(tmp_path)
    output = capsys.readouterr().out

    assert result == (0 if kind == "valid" else 1)
    assert "files_scanned=1" in output
    assert f"allowed_hits={int(kind == 'valid')}" in output
    if kind != "valid":
        assert "report.md:1: scratch-path (1 hit(s))" in output
        assert "ERROR: .publication-allow:" in output


def write_docx(path, paragraphs, *, member="word/document.xml"):
    import zipfile
    from xml.sax.saxutils import escape

    body = "".join(
        "<w:p>" + "".join("<w:r><w:t>" + escape(run) + "</w:t></w:r>" for run in runs) + "</w:p>"
        for runs in paragraphs
    )
    xml = (
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>'
        + body
        + "</w:body></w:document>"
    )
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(
            "word/document.xml",
            (
                xml
                if member == "word/document.xml"
                else '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>'
            ),
        )
        if member != "word/document.xml":
            archive.writestr(member, xml)


@pytest.mark.parametrize("unsafe", [False, True])
def test_large_xlsx_styles_are_fully_scanned(tmp_path, capsys, unsafe):
    import zipfile

    scanner = load_scanner()
    path = tmp_path / "report.xlsx"
    format_code = "scratchpad/SYNTHETIC" if unsafe else "0.00"
    xml = (
        '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        + " " * (10 * 1024 * 1024)
        + f'<numFmts count="1"><numFmt numFmtId="164" formatCode="{format_code}"/></numFmts>'
        + "</styleSheet>"
    )
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("xl/styles.xml", xml)
    original = path.read_bytes()

    assert scanner.scan(tmp_path) == int(unsafe)

    output = capsys.readouterr()
    assert "files_scanned=1" in output.out
    assert "errors=0" in output.out
    assert f"scratch-path={int(unsafe)}" in output.out
    if unsafe:
        assert "report.xlsx:1: scratch-path (1 hit(s))" in output.out
    assert "SYNTHETIC" not in output.out + output.err
    assert "xl/styles.xml" not in output.out + output.err
    assert not output.err
    assert path.read_bytes() == original


@pytest.mark.parametrize("suffix", [".xlsx", ".pptx", ".zip"])
@pytest.mark.parametrize(
    ("marker", "rule"),
    [
        ("/Users/SYNTHETIC/report", "home-path"),
        ("ghp_SYNTHETIC", "credential"),
        ("-----BEGIN RSA PRIVATE KEY-----", "private-key"),
        ("worker.local:8080/SYNTHETIC", "internal-host"),
        ("scratchpad/SYNTHETIC", "scratch-path"),
    ],
)
def test_deflated_xlsx_pptx_zip_member_markers_fail_guard(tmp_path, suffix, marker, rule):
    import zipfile
    from xml.sax.saxutils import escape

    path = tmp_path / ("report" + suffix)
    member = {
        ".xlsx": "xl/sharedStrings.xml",
        ".pptx": "ppt/slides/slide1.xml",
        ".zip": "private-member-SYNTHETIC.txt",
    }[suffix]

    def member_text(name):
        if suffix == ".zip":
            return marker
        # Real OOXML uses namespaced text runs. Indentation between runs must
        # not interrupt visible markers in shared/inline strings or paragraphs.
        if suffix == ".xlsx":
            runs = "\n    ".join(f"<r><t>{escape(char)}</t></r>" for char in marker)
            namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
            if name == "xl/sharedStrings.xml":
                return f'<sst xmlns="{namespace}"><si>\n    {runs}\n</si></sst>'
            return (
                f'<worksheet xmlns="{namespace}"><sheetData><row><c t="inlineStr">'
                f"<is>\n    {runs}\n</is></c></row></sheetData></worksheet>"
            )
        runs = "\n    ".join(f"<a:r><a:t>{escape(char)}</a:t></a:r>" for char in marker)
        root = "notes" if name.startswith("ppt/notesSlides/") else "sld"
        return (
            f'<p:{root} xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
            'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
            f"<p:cSld><p:spTree><p:sp><p:txBody><a:p>\n    {runs}\n</a:p>"
            f"</p:txBody></p:sp></p:spTree></p:cSld></p:{root}>"
        )

    text = member_text(member)
    if suffix != ".zip":
        assert not any(
            pattern.search(text.encode("utf-8")) for pattern in load_scanner().RULES.values()
        )
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(member, text)
    with zipfile.ZipFile(path) as archive:
        assert archive.namelist() == [member]
        assert archive.getinfo(member).compress_type == zipfile.ZIP_DEFLATED
        assert archive.read(member) == text.encode("utf-8")
    original = path.read_bytes()
    assert not any(pattern.search(original) for pattern in load_scanner().RULES.values())

    result = run_guard(tmp_path)

    assert result.returncode == 1
    assert f"{path.name}:1: {rule} (1 hit(s))" in result.stdout
    assert "errors=0" in result.stdout
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert member not in result.stdout + result.stderr
    assert not result.stderr
    assert result.stdout.splitlines() == [
        f"{path.name}:1: {rule} (1 hit(s))",
        "files_scanned=1 "
        + " ".join(f"{name}={int(name == rule)}" for name in load_scanner().RULES)
        + " allowed_hits=0 errors=0",
    ]
    assert path.read_bytes() == original

    second_member = {
        ".xlsx": "xl/worksheets/sheet1.xml",
        ".pptx": "ppt/notesSlides/notesSlide1.xml",
        ".zip": "second-private-member-SYNTHETIC.txt",
    }[suffix]
    with zipfile.ZipFile(path, "a", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(second_member, member_text(second_member))
    original = path.read_bytes()
    assert not any(pattern.search(original) for pattern in load_scanner().RULES.values())

    # Every member must be scanned, including worksheets and presentation notes.
    repeated = run_guard(tmp_path)
    assert repeated.returncode == 1
    assert repeated.stdout.splitlines() == [
        f"{path.name}:1: {rule} (2 hit(s))",
        "files_scanned=1 "
        + " ".join(f"{name}={2 * int(name == rule)}" for name in load_scanner().RULES)
        + " allowed_hits=0 errors=0",
    ]
    assert "SYNTHETIC" not in repeated.stdout + repeated.stderr
    assert member not in repeated.stdout + repeated.stderr
    assert second_member not in repeated.stdout + repeated.stderr
    assert not repeated.stderr
    assert path.read_bytes() == original

    # Package exceptions must use the outer path and rule, never member paths.
    allowlist_for(tmp_path).write_text(
        f"{path.name}:{rule} # Reviewed synthetic compressed fixture.\n"
    )
    allowed = run_guard(tmp_path)
    assert allowed.returncode == 0
    assert allowed.stdout.splitlines() == [
        "files_scanned=1 "
        + " ".join(f"{name}=0" for name in load_scanner().RULES)
        + " allowed_hits=2 errors=0",
    ]
    assert not allowed.stderr
    assert path.read_bytes() == original


@pytest.mark.parametrize(
    ("suffix", "member"),
    [
        (".xlsx", "xl/worksheets/sheet1.xml"),
        (".pptx", "ppt/notesSlides/notesSlide1.xml"),
        (".zip", "other.xml"),
    ],
)
@pytest.mark.parametrize("unsafe", [False, True])
def test_package_xml_references_and_split_text(tmp_path, suffix, member, unsafe):
    import zipfile

    text = "ghp_SYNTHETIC" if unsafe else "Public report"
    xml = "<root>" + "".join(f"<t>&#{ord(char)};</t>" for char in text) + "</root>"
    path = tmp_path / ("report" + suffix.upper())
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(member, xml)
        archive.writestr("public.txt", "Public report")
    result = run_guard(tmp_path)
    assert result.returncode == int(unsafe)
    assert f"credential={int(unsafe)}" in result.stdout
    assert "errors=0" in result.stdout
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert member not in result.stdout + result.stderr
    assert not result.stderr


@pytest.mark.parametrize("with_paragraph", [False, True])
def test_zip_xml_mixed_content_with_optional_text_unit(tmp_path, with_paragraph):
    import zipfile

    paragraph = "<a:p><a:r><a:t>Public text</a:t></a:r></a:p>" if with_paragraph else ""
    xml = (
        '<root xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        f"{paragraph}<path>&#47;Us<b>ers/SYNTHETIC/report</b></path></root>"
    )
    with zipfile.ZipFile(tmp_path / "report.zip", "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("custom.xml", xml)

    result = run_guard(tmp_path)

    assert result.returncode == 1
    assert "home-path=1" in result.stdout
    assert "errors=0" in result.stdout
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert not result.stderr


@pytest.mark.parametrize(
    ("suffix", "member", "root", "unit", "run"),
    [
        (".xlsx", "xl/sharedStrings.xml", "sst", "si", "r"),
        (".xlsx", "xl/worksheets/sheet1.xml", "worksheet", "is", "r"),
        (".pptx", "ppt/slides/slide1.xml", "sld", "a:p", "a:r"),
        (".pptx", "ppt/notesSlides/notesSlide1.xml", "notes", "a:p", "a:r"),
    ],
)
@pytest.mark.parametrize("same_unit", [False, True])
def test_formatted_ooxml_runs_preserve_text_boundaries(
    tmp_path, suffix, member, root, unit, run, same_unit
):
    import zipfile

    text_tag = "t" if suffix == ".xlsx" else "a:t"
    first = f"<{run}><{text_tag}>/Us</{text_tag}></{run}>"
    second = f"<{run}><{text_tag}>ers/SYNTHETIC/report</{text_tag}></{run}>"
    # Indentation is present inside one string, while independent strings can
    # be adjacent in a compact XML serialization.
    contents = f"{first}\n    {second}" if same_unit else f"{first}</{unit}><{unit}>{second}"
    namespace = "spreadsheetml" if suffix == ".xlsx" else "presentationml"
    xml = (
        f'<{root} xmlns="http://schemas.openxmlformats.org/{namespace}/2006/main" '
        'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        f"<{unit}>{contents}</{unit}></{root}>"
    )
    with zipfile.ZipFile(tmp_path / f"report{suffix}", "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(member, xml)

    result = run_guard(tmp_path)

    assert result.returncode == int(same_unit)
    assert f"home-path={int(same_unit)}" in result.stdout
    assert "errors=0" in result.stdout
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert not result.stderr


@pytest.mark.parametrize("suffix", [".xlsx", ".pptx", ".zip"])
@pytest.mark.parametrize(
    "kind",
    [
        "not-zip",
        "bad-xml",
        "entity",
        "size",
        "members",
        "total",
        "duplicate",
        "encrypted",
        "nested-name",
        "nested-bytes",
    ],
)
def test_packages_fail_closed_without_member_disclosure(
    tmp_path, capsys, monkeypatch, suffix, kind
):
    import io
    import zipfile

    scanner = load_scanner()
    path = tmp_path / ("report" + suffix)
    member = "private-member-SYNTHETIC.xml"
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        if kind == "nested-name":
            archive.writestr("private-SYNTHETIC.zip", "Public report")
        elif kind == "nested-bytes":
            nested = io.BytesIO()
            with zipfile.ZipFile(nested, "w") as inner:
                inner.writestr("note.txt", "Public report")
            archive.writestr("private-SYNTHETIC.bin", nested.getvalue())
        elif kind == "total":
            for name in ("total-a.xml", "total-b.xml"):
                archive.writestr(name, "<root>" + "A" * 4096 + "</root>")
            members = archive.infolist()
        else:
            archive.writestr(
                member,
                {
                    "bad-xml": "<SYNTHETIC",
                    "entity": '<!DOCTYPE x [<!ENTITY e "SYNTHETIC">]><x>&e;</x>',
                }.get(kind, "<root>Public report</root>"),
            )
    if kind == "not-zip":
        path.write_bytes(b"SYNTHETIC invalid zip")
    elif kind == "duplicate":
        with pytest.warns(UserWarning, match="Duplicate"), zipfile.ZipFile(path, "a") as archive:
            archive.writestr(member, "SYNTHETIC")
    elif kind == "encrypted":
        content = bytearray(path.read_bytes())
        # Mark both local and central headers as encrypted.
        content[6] |= 1
        content[content.index(b"PK\x01\x02") + 8] |= 1
        path.write_bytes(content)
    elif kind == "total":
        limit = path.stat().st_size + 1
        assert all(member.file_size < scanner.DOCX_MAX_MEMBER_BYTES for member in members)
        assert sum(member.file_size for member in members) > limit
        monkeypatch.setattr(scanner, "DOCX_MAX_TOTAL_BYTES", limit)
    elif kind in {"size", "members"}:
        monkeypatch.setattr(
            scanner,
            {
                "size": "DOCX_MAX_MEMBER_BYTES",
                "members": "DOCX_MAX_MEMBERS",
            }[kind],
            0 if kind == "members" else 1,
        )

    assert scanner.scan(tmp_path) == 1
    output = capsys.readouterr()
    assert f"ERROR: {path.name}: invalid or oversized package" in output.out
    assert "SYNTHETIC" not in output.out + output.err
    assert not output.err


@pytest.mark.parametrize("suffix", [".xlsx", ".pptx", ".zip"])
@pytest.mark.parametrize(
    "nested_format", ["zip", "empty-zip", "prefixed-zip", "gzip", "bzip2", "xz", "tar"]
)
def test_disguised_nested_archives_fail_closed_through_cli(tmp_path, suffix, nested_format):
    import bz2
    import gzip
    import io
    import lzma
    import tarfile
    import zipfile

    public_text = b"Public report"
    if nested_format in {"zip", "empty-zip", "prefixed-zip"}:
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            if nested_format != "empty-zip":
                archive.writestr("public.txt", public_text)
        payload = buffer.getvalue()
        if nested_format == "prefixed-zip":
            # An executable or other prefix can hide ZIP's opening signature.
            payload = b"Public prefix\n" + payload
    elif nested_format == "tar":
        buffer = io.BytesIO()
        with tarfile.open(fileobj=buffer, mode="w") as archive:
            member = tarfile.TarInfo("public.txt")
            member.size = len(public_text)
            archive.addfile(member, io.BytesIO(public_text))
        payload = buffer.getvalue()
    else:
        compress = {
            "gzip": gzip.compress,
            "bzip2": bz2.compress,
            "xz": lzma.compress,
        }[nested_format]
        payload = compress(public_text)

    path = tmp_path / f"a-report{suffix}"
    member_name = "private-SYNTHETIC.bin"
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(member_name, payload)
    original = path.read_bytes()
    (tmp_path / "z-report.md").write_text("Public report.\n")

    result = run_guard(tmp_path)

    assert result.returncode == 1
    assert result.stdout.splitlines() == [
        f"ERROR: {path.name}: invalid or oversized package",
        "files_scanned=2 home-path=0 credential=0 private-key=0 "
        "scratch-path=0 internal-host=0 allowed_hits=0 errors=1",
    ]
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert member_name not in result.stdout + result.stderr
    assert not result.stderr
    assert path.read_bytes() == original


@pytest.mark.parametrize(
    ("runs", "rule"),
    [
        (["/Us", "ers/SYNTHETIC/report"], "home-path"),
        (["gh", "p_SYNTHETIC"], "credential"),
        (["-----BEGIN RSA PRI", "VATE KEY-----SYNTHETIC"], "private-key"),
        (["worker.lo", "cal:8080/SYNTHETIC"], "internal-host"),
        (["scratch", "pad/SYNTHETIC"], "scratch-path"),
    ],
)
@pytest.mark.parametrize(
    "member", ["word/document.xml", "word/header1.xml", "word/footer1.xml", "word/footnotes.xml"]
)
def test_compressed_docx_visible_text_and_split_runs_fail(tmp_path, runs, rule, member):
    path = tmp_path / "report.docx"
    write_docx(path, [runs], member=member)
    scanner = load_scanner()
    assert not any(pattern.search(path.read_bytes()) for pattern in scanner.RULES.values())
    result = run_guard(tmp_path)
    assert result.returncode == 1
    assert "report.docx:" in result.stdout and rule in result.stdout
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert "errors=0" in result.stdout
    allowlist_for(tmp_path).write_text(f"report.docx:{rule} # Reviewed synthetic fixture.\n")
    assert run_guard(tmp_path).returncode == 0


def test_clean_compressed_docx_passes(tmp_path):
    write_docx(tmp_path / "report.docx", [["Public", " report"]])
    result = run_guard(tmp_path)
    assert result.returncode == 0 and "errors=0" in result.stdout


@pytest.mark.parametrize("hexadecimal", [False, True])
@pytest.mark.parametrize("unsafe", [False, True])
@pytest.mark.parametrize(
    "member", ["word/document.xml", "word/header1.xml", "word/footer1.xml", "word/footnotes.xml"]
)
def test_docx_numeric_character_references_are_decoded(tmp_path, member, unsafe, hexadecimal):
    import zipfile

    scanner = load_scanner()
    path = tmp_path / "report.docx"
    text = "ghp_SYNTHETIC" if unsafe else "Public report"
    references = "".join(
        f"&#x{ord(char):x};" if hexadecimal else f"&#{ord(char)};" for char in text
    )
    xml = (
        f'<w:document xmlns:w="{scanner.WORD_NS[1:-1]}"><w:p><w:r><w:t>'
        + references
        + "</w:t></w:r></w:p></w:document>"
    ).encode()
    assert not any(pattern.search(xml) for pattern in scanner.RULES.values())
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        if member != "word/document.xml":
            archive.writestr("word/document.xml", "<document/>")
        archive.writestr(member, xml)
    original = path.read_bytes()
    assert not any(pattern.search(original) for pattern in scanner.RULES.values())

    result = run_guard(tmp_path)

    assert result.returncode == int(unsafe)
    assert f"credential={int(unsafe)}" in result.stdout
    assert "errors=0" in result.stdout
    if unsafe:
        assert "report.docx:1: credential (1 hit(s))" in result.stdout
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert member not in result.stdout + result.stderr
    assert not result.stderr
    assert path.read_bytes() == original


def write_docx_word_paragraph_text(
    path,
    text,
    *,
    element="t",
    member="word/document.xml",
    namespace="http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    visible_control=False,
    compressed=True,
):
    """Build DOCX fixtures with w:t, w:instrText, or w:delText paragraph content."""
    import zipfile

    run = f"<w:r><w:{element}>{text}</w:{element}></w:r>"
    if element == "delText":
        run = f'<w:del w:id="1" w:author="reviewer">{run}</w:del>'
    if visible_control:
        body = f"<w:p><w:r><w:t>Public </w:t></w:r>{run}<w:r><w:t> report</w:t></w:r></w:p>"
    else:
        body = f"<w:p>{run}</w:p>"
    xml = f'<w:document xmlns:w="{namespace}"><w:body>{body}</w:body></w:document>'
    compression = zipfile.ZIP_DEFLATED if compressed else zipfile.ZIP_STORED
    with zipfile.ZipFile(path, "w", compression=compression) as archive:
        archive.writestr(
            "word/document.xml",
            xml if member == "word/document.xml" else f'<w:document xmlns:w="{namespace}"/>',
        )
        if member != "word/document.xml":
            archive.writestr(member, xml)


@pytest.mark.parametrize("hexadecimal", [False, True])
@pytest.mark.parametrize("unsafe", [False, True])
@pytest.mark.parametrize("element", ["t", "instrText", "delText"])
@pytest.mark.parametrize(
    "member", ["word/document.xml", "word/header1.xml", "word/footer1.xml", "word/footnotes.xml"]
)
def test_docx_decoded_field_and_revision_text(tmp_path, member, element, unsafe, hexadecimal):
    scanner = load_scanner()
    path = tmp_path / "report.docx"
    text = "/Users/SYNTHETIC/report" if unsafe else "Public report"
    references = "".join(
        f"&#x{ord(char):x};" if hexadecimal else f"&#{ord(char)};" for char in text
    )
    write_docx_word_paragraph_text(
        path,
        references,
        element=element,
        member=member,
    )
    original = path.read_bytes()
    assert not any(pattern.search(original) for pattern in scanner.RULES.values())

    result = run_guard(tmp_path)

    assert result.returncode == int(unsafe)
    expected = [
        f"files_scanned=1 home-path={int(unsafe)} credential=0 private-key=0 "
        "scratch-path=0 internal-host=0 allowed_hits=0 errors=0",
    ]
    if unsafe:
        expected.insert(0, "report.docx:1: home-path (1 hit(s))")
    assert result.stdout.splitlines() == expected
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert "/Users/" not in result.stdout + result.stderr
    assert member not in result.stdout + result.stderr
    assert "instrText" not in result.stdout + result.stderr
    assert "delText" not in result.stdout + result.stderr
    assert not result.stderr
    assert path.read_bytes() == original


@pytest.mark.parametrize(
    "namespace",
    [
        "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        "http://purl.oclc.org/ooxml/wordprocessingml/main",
    ],
)
@pytest.mark.parametrize("visible_control", [False, True])
@pytest.mark.parametrize("unsafe", [False, True])
@pytest.mark.parametrize("element", ["instrText", "delText"])
def test_docx_decoded_field_and_revision_text_strict_and_mixed_runs(
    tmp_path, namespace, visible_control, unsafe, element
):
    scanner = load_scanner()
    path = tmp_path / "report.docx"
    payload = "&#47;Users&#x2f;SYNTHETIC&#47;report" if unsafe else "Public&#32;report"
    write_docx_word_paragraph_text(
        path,
        payload,
        element=element,
        namespace=namespace,
        visible_control=visible_control,
    )
    original = path.read_bytes()
    assert not any(pattern.search(original) for pattern in scanner.RULES.values())

    result = run_guard(tmp_path)

    assert result.returncode == int(unsafe)
    expected = [
        f"files_scanned=1 home-path={int(unsafe)} credential=0 private-key=0 "
        "scratch-path=0 internal-host=0 allowed_hits=0 errors=0",
    ]
    if unsafe:
        expected.insert(0, "report.docx:1: home-path (1 hit(s))")
    assert result.stdout.splitlines() == expected
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert "/Users/" not in result.stdout + result.stderr
    assert "word/document.xml" not in result.stdout + result.stderr
    assert element not in result.stdout + result.stderr
    assert not result.stderr
    assert path.read_bytes() == original


@pytest.mark.parametrize("compressed", [False, True])
@pytest.mark.parametrize(
    "namespace",
    [
        "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        "http://purl.oclc.org/ooxml/wordprocessingml/main",
    ],
)
@pytest.mark.parametrize("element", ["instrText", "delText"])
def test_docx_field_and_revision_literal_marker_counts_once_across_layers(
    tmp_path, compressed, namespace, element
):
    """A literal marker in instrText/delText must count once across byte, member, and visible layers."""
    scanner = load_scanner()
    path = tmp_path / "report.docx"
    write_docx_word_paragraph_text(
        path,
        "/Users/SYNTHETIC/report",
        element=element,
        namespace=namespace,
        visible_control=True,
        compressed=compressed,
    )
    original = path.read_bytes()
    if not compressed:
        assert scanner.RULES["home-path"].search(original)
    member_lines: list[bytes] = []
    visible_lines = scanner.package_text_lines(original, docx=True, raw_lines=member_lines)
    assert any(scanner.RULES["home-path"].search(line) for line in member_lines)
    assert any(scanner.RULES["home-path"].search(line) for line in visible_lines)

    result = run_guard(tmp_path)

    assert result.returncode == 1
    assert result.stdout.splitlines() == [
        "report.docx:1: home-path (1 hit(s))",
        "files_scanned=1 home-path=1 credential=0 private-key=0 "
        "scratch-path=0 internal-host=0 allowed_hits=0 errors=0",
    ]
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert "/Users/" not in result.stdout + result.stderr
    assert "word/document.xml" not in result.stdout + result.stderr
    assert element not in result.stdout + result.stderr
    assert not result.stderr
    assert path.read_bytes() == original


@pytest.mark.parametrize("hexadecimal", [False, True])
@pytest.mark.parametrize(
    ("text", "rule"),
    [
        ("ghp_SYNTHETIC", "credential"),
        ("/Users/SYNTHETIC/report", "home-path"),
        ("Public report", None),
    ],
)
@pytest.mark.parametrize(
    "member",
    ["docProps/core.xml", "docProps/custom.xml", "customXml/item1.xml"],
)
def test_docx_metadata_and_custom_xml_references_are_decoded(
    tmp_path, member, text, rule, hexadecimal
):
    import zipfile

    scanner = load_scanner()
    path = tmp_path / "report.docx"
    references = "".join(
        f"&#x{ord(char):x};" if hexadecimal else f"&#{ord(char)};" for char in text
    )
    templates = {
        "docProps/core.xml": (
            '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/">'
            f"<dc:creator>{references}</dc:creator>"
            "</cp:coreProperties>"
        ),
        "docProps/custom.xml": (
            '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/custom-properties" '
            'xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">'
            '<property fmtid="{D5CDD505-2E9C-101B-9397-08002B2CF9AE}" pid="2" name="Author">'
            f"<vt:lpwstr>{references}</vt:lpwstr>"
            "</property></Properties>"
        ),
        "customXml/item1.xml": f'<custom xmlns="urn:example:custom"><note>{references}</note></custom>',
    }
    xml = templates[member].encode("utf-8")
    assert not any(pattern.search(xml) for pattern in scanner.RULES.values())
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("word/document.xml", "<document/>")
        archive.writestr(member, xml)
    original = path.read_bytes()
    assert not any(pattern.search(original) for pattern in scanner.RULES.values())

    result = run_guard(tmp_path)

    unsafe = rule is not None
    assert result.returncode == int(unsafe)
    assert "errors=0" in result.stdout
    if unsafe:
        assert f"report.docx:1: {rule} (1 hit(s))" in result.stdout
        assert f"{rule}=1" in result.stdout
    else:
        assert "credential=0" in result.stdout
        assert "home-path=0" in result.stdout
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert member not in result.stdout + result.stderr
    assert not result.stderr
    assert path.read_bytes() == original


@pytest.mark.parametrize("hexadecimal", [False, True])
@pytest.mark.parametrize(
    ("value", "rule"),
    [
        ("/Users/SYNTHETIC/report", "home-path"),
        ("ghp_SYNTHETIC", "credential"),
        ("https://example.com/public-report", None),
    ],
)
@pytest.mark.parametrize(
    "member",
    ["_rels/.rels", "word/_rels/document.xml.rels", "customXml/item1.xml"],
)
def test_docx_metadata_and_rels_attributes_are_decoded(tmp_path, member, value, rule, hexadecimal):
    import zipfile

    scanner = load_scanner()
    path = tmp_path / "report.docx"
    encoded = "".join(f"&#x{ord(char):x};" if hexadecimal else f"&#{ord(char)};" for char in value)
    if member.endswith(".rels"):
        xml_text = (
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" '
            'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink" '
            f'Target="{encoded}" TargetMode="External"/>'
            "</Relationships>"
        )
    else:
        xml_text = f'<custom xmlns="urn:example:custom"><note target="{encoded}"/></custom>'
    xml = xml_text.encode("utf-8")
    assert not any(pattern.search(xml) for pattern in scanner.RULES.values())
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("word/document.xml", "<document/>")
        archive.writestr(member, xml)
    original = path.read_bytes()
    assert not any(pattern.search(original) for pattern in scanner.RULES.values())

    result = run_guard(tmp_path)

    unsafe = rule is not None
    assert result.returncode == int(unsafe)
    assert "errors=0" in result.stdout
    if unsafe:
        assert f"report.docx:1: {rule} (1 hit(s))" in result.stdout
        assert f"{rule}=1" in result.stdout
    else:
        assert "credential=0" in result.stdout
        assert "home-path=0" in result.stdout
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert member not in result.stdout + result.stderr
    assert not result.stderr
    assert path.read_bytes() == original


@pytest.mark.parametrize("hexadecimal", [False, True])
@pytest.mark.parametrize(
    ("value", "rule"),
    [
        ("/Users/SYNTHETIC/report", "home-path"),
        ("ghp_SYNTHETIC", "credential"),
        ("Public tooltip", None),
    ],
)
@pytest.mark.parametrize(
    "namespace",
    [
        "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        "http://purl.oclc.org/ooxml/wordprocessingml/main",
    ],
)
def test_word_hyperlink_tooltip_decoding(tmp_path, namespace, value, rule, hexadecimal):
    import zipfile

    scanner = load_scanner()
    prepare = importlib.import_module("scripts.prepare_publication")
    path = tmp_path / "report.docx"
    encoded = "".join(f"&#x{ord(char):x};" if hexadecimal else f"&#{ord(char)};" for char in value)
    xml_text = (
        f'<w:document xmlns:w="{namespace}"><w:body><w:p>'
        f'<w:hyperlink w:tooltip="{encoded}">'
        "<w:r><w:t>Public label</w:t></w:r>"
        "</w:hyperlink></w:p></w:body></w:document>"
    )
    xml = xml_text.encode("utf-8")
    assert not any(pattern.search(xml) for pattern in scanner.RULES.values())
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("word/document.xml", xml)
    original = path.read_bytes()
    assert not any(pattern.search(original) for pattern in scanner.RULES.values())

    def assert_scan_output(result):
        unsafe = rule is not None
        assert result.returncode == int(unsafe)
        assert "errors=0" in result.stdout
        if unsafe:
            assert f"report.docx:1: {rule} (1 hit(s))" in result.stdout
            assert f"{rule}=1" in result.stdout
        else:
            assert "credential=0" in result.stdout
            assert "home-path=0" in result.stdout
        assert value not in result.stdout + result.stderr
        assert "SYNTHETIC" not in result.stdout + result.stderr
        assert "word/document.xml" not in result.stdout + result.stderr
        assert not result.stderr

    assert_scan_output(run_guard(tmp_path))
    assert path.read_bytes() == original

    staging = tmp_path.parent / "staging"
    shutil.copytree(tmp_path, staging)
    prepare.prepare_copy(staging)
    assert (staging / "report.docx").read_bytes() == original
    assert path.read_bytes() == original
    assert_scan_output(run_guard(staging))


def test_docx_custom_xml_attributes_are_scanned_independently(tmp_path):
    import zipfile

    path = tmp_path / "report.docx"
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("word/document.xml", "<document/>")
        archive.writestr(
            "customXml/item1.xml",
            '<custom xmlns="urn:example:custom">'
            '<item empty="" first="&#103;&#104;" second="&#112;_SYNTHETIC"/>'
            '<note prefix="&#103;&#104;">&#112;_SYNTHETIC</note>'
            "</custom>",
        )
    original = path.read_bytes()

    result = run_guard(tmp_path)

    assert result.returncode == 0
    assert "credential=0" in result.stdout and "errors=0" in result.stdout
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert not result.stderr
    assert path.read_bytes() == original


@pytest.mark.parametrize(
    ("value", "rule"),
    [
        ("ghp_SYNTHETIC", "credential"),
        ("Public tooltip", None),
    ],
)
def test_package_text_unit_descendant_attributes_are_decoded(tmp_path, value, rule):
    import zipfile

    scanner = load_scanner()
    path = tmp_path / "deck.pptx"
    encoded = "".join(f"&#{ord(char)};" for char in value)
    xml = (
        '<p:sld xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
        'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        "<a:p><a:r>"
        f'<a:rPr empty=""><a:hlinkClick tooltip="{encoded}"/></a:rPr>'
        "<a:t>Public slide</a:t>"
        "</a:r></a:p>"
        "</p:sld>"
    ).encode()
    assert not any(pattern.search(xml) for pattern in scanner.RULES.values())
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("ppt/slides/slide1.xml", xml)
    original = path.read_bytes()
    assert not any(pattern.search(original) for pattern in scanner.RULES.values())

    result = run_guard(tmp_path)

    unsafe = rule is not None
    assert result.returncode == int(unsafe)
    assert "errors=0" in result.stdout
    if unsafe:
        assert f"deck.pptx:1: {rule} (1 hit(s))" in result.stdout
        assert f"{rule}=1" in result.stdout
    else:
        assert "credential=0" in result.stdout
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert "ppt/slides/slide1.xml" not in result.stdout + result.stderr
    assert not result.stderr
    assert path.read_bytes() == original


@pytest.mark.parametrize(
    "member",
    ["docProps/core.xml", "docProps/custom.xml", "customXml/item1.xml"],
)
def test_docx_metadata_and_custom_xml_doctype_fails_closed(tmp_path, member):
    import zipfile

    path = tmp_path / "report.docx"
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("word/document.xml", "<document/>")
        archive.writestr(member, '<!DOCTYPE x [<!ENTITY e "SYNTHETIC">]><x>&e;</x>')
    original = path.read_bytes()

    result = run_guard(tmp_path)

    assert result.returncode == 1
    assert "ERROR: report.docx: invalid or oversized package" in result.stdout
    assert "errors=1" in result.stdout
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert member not in result.stdout + result.stderr
    assert not result.stderr
    assert path.read_bytes() == original


def test_docx_does_not_join_text_across_paragraphs(tmp_path):
    write_docx(tmp_path / "report.docx", [["gh"], ["p_SYNTHETIC"]])

    result = run_guard(tmp_path)

    assert result.returncode == 0
    assert "credential=0" in result.stdout and "errors=0" in result.stdout
    assert "SYNTHETIC" not in result.stdout + result.stderr


@pytest.mark.parametrize(
    "namespace",
    [
        "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        "http://purl.oclc.org/ooxml/wordprocessingml/main",
    ],
)
@pytest.mark.parametrize(
    ("before", "inside", "after", "hits"),
    [
        (["gh"], ["p_SYNTHETIC"], [], 0),
        (["gh"], ["Public text box"], ["p_SYNTHETIC"], 1),
        (["Public paragraph"], ["gh", "p_SYNTHETIC"], [], 1),
    ],
)
def test_docx_text_box_paragraphs_are_scanned_independently(
    tmp_path, namespace, before, inside, after, hits
):
    import zipfile

    def runs(parts):
        return "".join(f"<w:r><w:t>{part}</w:t></w:r>" for part in parts)

    path = tmp_path / "report.docx"
    xml = (
        f'<w:document xmlns:w="{namespace}" '
        'xmlns:v="urn:schemas-microsoft-com:vml"><w:body><w:p>'
        + runs(before)
        + "<w:r><w:pict><v:shape><v:textbox><w:txbxContent><w:p>"
        + runs(inside)
        + "</w:p></w:txbxContent></v:textbox></v:shape></w:pict></w:r>"
        + runs(after)
        + "</w:p></w:body></w:document>"
    )
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("word/document.xml", xml)
    original = path.read_bytes()
    assert not any(pattern.search(original) for pattern in load_scanner().RULES.values())

    result = run_guard(tmp_path)

    assert result.returncode == int(bool(hits))
    assert f"credential={hits}" in result.stdout
    assert "errors=0" in result.stdout
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert "word/document.xml" not in result.stdout + result.stderr
    assert not result.stderr
    assert path.read_bytes() == original


W_TRANSITIONAL = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W_STRICT = "http://purl.oclc.org/ooxml/wordprocessingml/main"
M_TRANSITIONAL = "http://schemas.openxmlformats.org/officeDocument/2006/math"
M_STRICT = "http://purl.oclc.org/ooxml/officeDocument/math"


def assert_docx_body_credentials(root, body, hits, *, word=W_TRANSITIONAL, math=M_TRANSITIONAL):
    """Run the guard on one DOCX body whose marker, if any, is split across elements."""
    import zipfile

    path = root / "report.docx"
    xml = (
        f'<w:document xmlns:w="{word}" xmlns:m="{math}" '
        'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        f"<w:body>{body}</w:body></w:document>"
    )
    assert not any(pattern.search(xml.encode()) for pattern in load_scanner().RULES.values())
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("word/document.xml", xml)

    result = run_guard(root)

    assert f"credential={hits}" in result.stdout
    assert "errors=0" in result.stdout
    assert result.returncode == int(bool(hits))
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert not result.stderr


@pytest.mark.parametrize(("word", "math"), [(W_TRANSITIONAL, M_TRANSITIONAL), (W_STRICT, M_STRICT)])
@pytest.mark.parametrize(
    "template",
    [
        "<w:p><m:oMath>{}{}</m:oMath></w:p>",
        "<w:p><m:oMathPara><m:oMath>{}{}</m:oMath></m:oMathPara></w:p>",
        # Equations directly in the body have no enclosing paragraph.
        "<m:oMathPara><m:oMath>{}{}</m:oMath></m:oMathPara>",
        "<m:oMath>{}{}</m:oMath>",
        # Word text and an inline equation are displayed side by side.
        "<w:p><w:r><w:t>gh</w:t></w:r><m:oMath><m:r><m:t>p_SYNTHETIC</m:t></m:r></m:oMath></w:p>",
        # An equation in a drawing nested in a paragraph counts once.
        "<w:p><w:r><a:p><m:oMath>{}{}</m:oMath></a:p></w:r></w:p>",
        "<w:p><m:oMath><m:f><m:num>{}{}</m:num><m:den><m:r><m:t>2</m:t></m:r></m:den></m:f></m:oMath></w:p>",
        # A script is read together with its base.
        "<w:p><m:oMath><m:sSub><m:e>{}</m:e><m:sub>{}</m:sub></m:sSub></m:oMath></w:p>",
        "<w:p><m:oMath><m:sSup><m:e>{}</m:e><m:sup>{}</m:sup></m:sSup></m:oMath></w:p>",
    ],
)
def test_docx_equation_runs_are_scanned(tmp_path, template, word, math):
    body = template.format("<m:r><m:t>gh</m:t></m:r>", "<m:r><m:t>p_SYNTHETIC</m:t></m:r>")
    assert_docx_body_credentials(tmp_path, body, 1, word=word, math=math)


@pytest.mark.parametrize(("word", "math"), [(W_TRANSITIONAL, M_TRANSITIONAL), (W_STRICT, M_STRICT)])
@pytest.mark.parametrize(
    "template",
    [
        "<w:p><m:oMath><m:f><m:num>{}</m:num><m:den>{}</m:den></m:f></m:oMath></w:p>",
        "<w:p><m:oMath>{}<m:f><m:num/><m:den/></m:f>{}</m:oMath></w:p>",
        "<w:p><m:oMath><m:eqArr><m:e>{}</m:e><m:e>{}</m:e></m:eqArr></m:oMath></w:p>",
        "<w:p><m:oMath><m:m><m:mr><m:e>{}</m:e><m:e>{}</m:e></m:mr></m:m></m:oMath></w:p>",
        "<w:p><m:oMathPara><m:oMath>{}</m:oMath><m:oMath>{}</m:oMath></m:oMathPara></w:p>",
        "<m:oMath>{}</m:oMath><m:oMath>{}</m:oMath>",
        # A limit is displayed on its own line below or above its base.
        "<w:p><m:oMath><m:limLow><m:e>{}</m:e><m:lim>{}</m:lim></m:limLow></m:oMath></w:p>",
        "<w:p><m:oMath><m:limUpp><m:e>{}</m:e><m:lim>{}</m:lim></m:limUpp></m:oMath></w:p>",
    ],
)
def test_docx_stacked_equation_parts_are_not_joined(tmp_path, template, word, math):
    body = template.format("<m:r><m:t>gh</m:t></m:r>", "<m:r><m:t>p_SYNTHETIC</m:t></m:r>")
    assert_docx_body_credentials(tmp_path, body, 0, word=word, math=math)


@pytest.mark.parametrize("word", [W_TRANSITIONAL, W_STRICT])
@pytest.mark.parametrize(
    "separator", ["<w:tab/>", "<w:ptab/>", "<w:br/>", '<w:br w:type="page"/>', "<w:cr/>"]
)
def test_docx_tabs_and_breaks_separate_text(tmp_path, separator, word):
    body = f"<w:p><w:r><w:t>gh</w:t>{separator}<w:t>p_SYNTHETIC</w:t></w:r></w:p>"
    assert_docx_body_credentials(tmp_path, body, 0, word=word)


def test_docx_drawing_line_break_separates_text(tmp_path):
    body = "<a:p><a:r><a:t>gh</a:t></a:r><a:br/><a:r><a:t>p_SYNTHETIC</a:t></a:r></a:p>"
    assert_docx_body_credentials(tmp_path, body, 0)


def test_docx_separators_and_tab_stops_do_not_hide_split_markers(tmp_path):
    scanner = load_scanner()
    body = (
        '<w:p><w:pPr><w:tabs><w:tab w:val="left" w:pos="720"/></w:tabs></w:pPr>'
        "<w:r><w:t>Key</w:t><w:tab/><w:t>gh</w:t></w:r><w:r><w:t>p_SYNTHETIC</w:t></w:r></w:p>"
    )
    assert_docx_body_credentials(tmp_path, body, 1)
    lines = scanner.docx_text_lines((tmp_path / "report.docx").read_bytes())
    assert b"Key\tghp_SYNTHETIC" in lines


@pytest.mark.parametrize("word", [W_TRANSITIONAL, W_STRICT])
@pytest.mark.parametrize("separator", ["<w:tab/>", "<w:br/>"])
@pytest.mark.parametrize("change", ["del", "moveFrom", "ins", "moveTo"])
def test_docx_tracked_separators_do_not_hide_markers(tmp_path, change, separator, word):
    """The marker is contiguous once the change is accepted (or rejected)."""
    body = (
        f'<w:p><w:r><w:t>gh</w:t></w:r><w:{change} w:id="1" w:author="reviewer">'
        f"<w:r>{separator}</w:r></w:{change}><w:r><w:t>p_SYNTHETIC</w:t></w:r></w:p>"
    )
    assert_docx_body_credentials(tmp_path, body, 1, word=word)


@pytest.mark.parametrize(
    "body",
    [
        # Kept text completes a marker whose other half is tracked as deleted.
        "<w:p><w:r><w:t>gh</w:t></w:r>"
        "<w:del><w:r><w:delText>p_SYNTHETIC</w:delText></w:r></w:del></w:p>",
        # Inserted and later deleted text is in neither the accepted nor rejected view.
        "<w:p><w:ins><w:del><w:r><w:delText>gh</w:delText></w:r>"
        "<w:r><w:delText>p_SYNTHETIC</w:delText></w:r></w:del></w:ins></w:p>",
        # A marker outside the change is present in every view but counts once.
        "<w:p><w:del><w:r><w:tab/></w:r></w:del>"
        "<w:r><w:t>gh</w:t></w:r><w:r><w:t>p_SYNTHETIC</w:t></w:r></w:p>",
    ],
)
def test_docx_tracked_text_is_still_scanned_once(tmp_path, body):
    assert_docx_body_credentials(tmp_path, body, 1)


@pytest.mark.parametrize("math", [M_TRANSITIONAL, M_STRICT])
@pytest.mark.parametrize(
    ("kind", "hits"), [("lin", 1), ("skw", 1), ("bar", 0), ("noBar", 0), (None, 0)]
)
def test_docx_fraction_is_scanned_as_displayed(tmp_path, kind, hits, math):
    import zipfile

    layout = f'<m:fPr><m:type m:val="{kind}"/></m:fPr>' if kind else ""
    xml = (
        f'<w:document xmlns:w="{W_TRANSITIONAL}" xmlns:m="{math}"><w:body><w:p><m:oMath><m:f>'
        f"{layout}<m:num><m:r><m:t>clones</m:t></m:r></m:num>"
        "<m:den><m:r><m:t>project</m:t></m:r></m:den></m:f></m:oMath></w:p></w:body></w:document>"
    )
    with zipfile.ZipFile(tmp_path / "report.docx", "w") as archive:
        archive.writestr("word/document.xml", xml)

    result = run_guard(tmp_path)

    assert f"scratch-path={hits}" in result.stdout
    assert "errors=0" in result.stdout
    assert result.returncode == hits


def test_compressed_docx_contiguous_marker_counts_once(tmp_path):
    """Joined w:t text must not also re-count the same marker from raw XML lines."""
    path = tmp_path / "report.docx"
    write_docx(path, [["ghp_SYNTHETIC"]])
    scanner = load_scanner()
    assert not any(pattern.search(path.read_bytes()) for pattern in scanner.RULES.values())
    result = run_guard(tmp_path)
    assert result.returncode == 1
    assert result.stdout.count("report.docx:") == 1
    assert "credential=1" in result.stdout
    assert "SYNTHETIC" not in result.stdout + result.stderr


@pytest.mark.parametrize(
    "kind", ["not-zip", "bad-xml", "entity", "size", "members", "total", "duplicate"]
)
def test_docx_fail_closed_without_xml_disclosure(tmp_path, capsys, monkeypatch, kind):
    import zipfile

    scanner = load_scanner()
    path = tmp_path / "report.docx"
    if kind == "not-zip":
        path.write_bytes(b"SYNTHETIC invalid zip")
    else:
        write_docx(path, [["Public report"]])
        if kind in {"bad-xml", "entity"}:
            with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
                archive.writestr(
                    "word/document.xml",
                    (
                        "<SYNTHETIC"
                        if kind == "bad-xml"
                        else '<!DOCTYPE x [<!ENTITY e "SYNTHETIC">]><x>&e;</x>'
                    ),
                )
        elif kind == "duplicate":
            with (
                pytest.warns(UserWarning, match="Duplicate"),
                zipfile.ZipFile(path, "a") as archive,
            ):
                archive.writestr("word/document.xml", "SYNTHETIC")
        else:
            monkeypatch.setattr(
                scanner,
                {
                    "size": "DOCX_MAX_MEMBER_BYTES",
                    "members": "DOCX_MAX_MEMBERS",
                    "total": "DOCX_MAX_TOTAL_BYTES",
                }[kind],
                0 if kind == "members" else 1,
            )
    assert scanner.scan(tmp_path) == 1
    output = capsys.readouterr().out
    assert "ERROR: report.docx: invalid or oversized package" in output
    assert "SYNTHETIC" not in output


@pytest.mark.parametrize(
    ("suffix", "member"),
    [
        *[
            (".docx", member)
            for member in (
                "word/document.xml",
                "word/header1.xml",
                "word/footer1.xml",
                "word/footnotes.xml",
                "docProps/core.xml",
                "customXml/item1.xml",
            )
        ],
        (".xlsx", "xl/sharedStrings.xml"),
        (".xlsx", "xl/worksheets/sheet1.xml"),
        (".pptx", "ppt/slides/slide1.xml"),
        (".pptx", "ppt/notesSlides/notesSlide1.xml"),
        *[
            (suffix, member)
            for suffix in (".xlsx", ".pptx", ".zip")
            for member in ("custom/metadata.xml", "_rels/.rels", "custom/links.RELS")
        ],
    ],
)
def test_malformed_package_part_is_not_allowlisted_and_scan_continues(tmp_path, suffix, member):
    import zipfile

    path = tmp_path / f"a-report{suffix}"
    main_member = {
        ".docx": "word/document.xml",
        ".xlsx": "xl/worksheets/sheet1.xml",
        ".pptx": "ppt/slides/slide1.xml",
        ".zip": "public.xml",
    }[suffix]
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        if member != main_member:
            archive.writestr(main_member, "<document/>")
        archive.writestr(member, '<broken hidden="ghp_SYNTHETIC"')
    allowlist_for(tmp_path).write_text(f"{path.name}:credential # Reviewed synthetic fixture.\n")
    (tmp_path / "z-report.md").write_text("Public introduction\nclones/SYNTHETIC\n")
    original = path.read_bytes()

    result = run_guard(tmp_path)

    assert result.returncode == 1
    assert set(result.stdout.splitlines()) == {
        f"ERROR: {path.name}: invalid or oversized package",
        "z-report.md:2: scratch-path (1 hit(s))",
        "files_scanned=2 home-path=0 credential=0 private-key=0 "
        "scratch-path=1 internal-host=0 allowed_hits=0 errors=1",
    }
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert member not in result.stdout + result.stderr
    assert not result.stderr
    assert path.read_bytes() == original


@pytest.mark.parametrize("suffix", [".docx", ".xlsx", ".pptx", ".zip"])
@pytest.mark.parametrize("limit", ["members", "member-bytes", "expanded-bytes"])
@pytest.mark.parametrize("overflow", [False, True])
def test_package_resource_limit_boundaries(tmp_path, capsys, monkeypatch, suffix, limit, overflow):
    import zipfile

    scanner = load_scanner()
    path = tmp_path / f"report{suffix}"
    write_docx(path, [["Public report"]])
    with zipfile.ZipFile(path, "a", compression=zipfile.ZIP_DEFLATED) as archive:
        # An auxiliary member must count toward both size budgets, even though
        # it contains no XML. Compression keeps the ZIP below either cap.
        archive.writestr("custom/data.bin", b"SYNTHETIC" * 1024)
        members = archive.infolist()
    setting, boundary = {
        "members": ("DOCX_MAX_MEMBERS", len(members)),
        "member-bytes": ("DOCX_MAX_MEMBER_BYTES", max(m.file_size for m in members)),
        "expanded-bytes": ("DOCX_MAX_TOTAL_BYTES", sum(m.file_size for m in members)),
    }[limit]
    if limit != "members":
        assert path.stat().st_size < boundary - 1
    monkeypatch.setattr(scanner, setting, boundary - int(overflow))
    original = path.read_bytes()

    assert scanner.scan(tmp_path) == int(overflow)

    output = capsys.readouterr().out
    if overflow:
        assert f"ERROR: {path.name}: invalid or oversized package" in output
    assert f"errors={int(overflow)}" in output
    assert "files_scanned=1" in output
    assert "SYNTHETIC" not in output
    assert "custom/data.bin" not in output
    assert path.read_bytes() == original


@pytest.mark.parametrize("suffix", [".docx", ".xlsx", ".pptx", ".zip"])
@pytest.mark.parametrize("overflow", [False, True])
def test_expanded_package_member_reads_are_bounded(tmp_path, capsys, monkeypatch, suffix, overflow):
    import zipfile

    scanner = load_scanner()
    path = tmp_path / f"report{suffix}"
    write_docx(path, [["Public report"]])
    with zipfile.ZipFile(path, "a", compression=zipfile.ZIP_DEFLATED) as archive:
        xml = archive.read("word/document.xml")
        for member in ("word/header1.xml", "word/footer1.xml", "word/footnotes.xml"):
            archive.writestr(member, xml)
        # The largest expanded member is not XML; it must obey the same cap.
        archive.writestr("custom/data.bin", b"Public data. " * 1024)
        members = archive.infolist()
    limit = max(member.file_size for member in members) - int(overflow)
    monkeypatch.setattr(scanner, "DOCX_MAX_MEMBER_BYTES", limit)
    original = path.read_bytes()
    real_read = zipfile.ZipExtFile.read
    reads = []

    def bounded_read(stream, size=-1):
        assert 0 <= size <= limit + 1, "Expanded package member read exceeded its budget"
        reads.append(stream.name)
        return real_read(stream, size)

    monkeypatch.setattr(zipfile.ZipExtFile, "read", bounded_read)

    assert scanner.scan(tmp_path) == int(overflow)

    output = capsys.readouterr()
    assert reads == [member.filename for member in members if member.file_size <= limit]
    assert f"errors={int(overflow)}" in output.out
    assert "files_scanned=1" in output.out
    if overflow:
        assert f"ERROR: {path.name}: invalid or oversized package" in output.out
    assert not output.err
    assert path.read_bytes() == original


@pytest.mark.parametrize("suffix", [".DOCX", ".XLSX", ".PPTX", ".ZIP"])
@pytest.mark.parametrize("overflow", [False, True])
def test_outer_package_read_is_bounded(tmp_path, capsys, monkeypatch, suffix, overflow):
    import io

    scanner = load_scanner()
    path = tmp_path / f"report{suffix}"
    write_docx(path, [["Public report"]])
    limit = path.stat().st_size
    if overflow:
        with path.open("ab") as stream:
            stream.write(b"\x00" * 64)
    original = path.read_bytes()
    monkeypatch.setattr(scanner, "DOCX_MAX_TOTAL_BYTES", limit)
    (tmp_path / "z-report.md").write_text("Public report.\n")
    real_open = Path.open
    bytes_read = 0

    class BudgetedInput(io.BytesIO):
        def read(self, size=-1):
            nonlocal bytes_read
            assert 0 <= size <= limit + 1 - bytes_read, "Package input read exceeded its budget"
            chunk = super().read(size)
            bytes_read += len(chunk)
            return chunk

    def budgeted_open(self, *args, **kwargs):
        if self == path:
            return BudgetedInput(original)
        return real_open(self, *args, **kwargs)

    with monkeypatch.context() as patch:
        patch.setattr(Path, "open", budgeted_open)
        assert scanner.scan(tmp_path) == int(overflow)

    output = capsys.readouterr()
    assert bytes_read <= limit + 1
    if not overflow:
        assert bytes_read == len(original)
    assert f"errors={int(overflow)}" in output.out
    assert "files_scanned=2" in output.out
    if overflow:
        assert f"ERROR: {path.name}: invalid or oversized package" in output.out
    assert not output.err
    assert path.read_bytes() == original


def test_strict_word_namespace_split_runs_are_guarded(tmp_path):
    import zipfile

    path = tmp_path / "report.docx"
    xml = '<w:document xmlns:w="http://purl.oclc.org/ooxml/wordprocessingml/main"><w:p><w:r><w:t>gh</w:t></w:r><w:r><w:t>p_SYNTHETIC</w:t></w:r></w:p></w:document>'
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("word/document.xml", xml)
    result = run_guard(tmp_path)
    assert result.returncode == 1
    assert "SYNTHETIC" not in result.stdout + result.stderr


@pytest.mark.parametrize("suffix", [".docx", ".xlsx", ".pptx", ".zip"])
@pytest.mark.parametrize("encoding", ["utf-16-le", "utf-16-be"])
def test_utf16_dtd_is_rejected_without_entity_expansion(tmp_path, capsys, suffix, encoding):
    import codecs
    import zipfile

    path = tmp_path / f"report{suffix}"
    xml = '<!DOCTYPE x [<!ENTITY e "SYNTHETIC">]><x>&e;</x>'
    bom = codecs.BOM_UTF16_LE if encoding == "utf-16-le" else codecs.BOM_UTF16_BE
    member = "word/document.xml" if suffix == ".docx" else "private-SYNTHETIC.xml"
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(member, bom + xml.encode(encoding))
    assert load_scanner().scan(tmp_path) == 1
    output = capsys.readouterr()
    assert f"ERROR: {path.name}: invalid or oversized package" in output.out
    assert "errors=1" in output.out
    assert "SYNTHETIC" not in output.out + output.err
    assert member not in output.out + output.err
    assert not output.err


@pytest.mark.parametrize("encoding", ["utf-16-le", "utf-16-be"])
@pytest.mark.parametrize(
    "member", ["word/document.xml", "word/header1.xml", "word/footer1.xml", "word/footnotes.xml"]
)
@pytest.mark.parametrize("unsafe", [False, True])
def test_utf16_docx_visible_text_is_decoded(tmp_path, encoding, member, unsafe):
    import codecs
    import zipfile

    scanner = load_scanner()
    path = tmp_path / "report.docx"
    write_docx(path, [["Public report"]])
    runs = ("scratch", "pad/SYNTHETIC") if unsafe else ("Public", " report")
    xml = (
        '<?xml version="1.0" encoding="UTF-16"?>'
        f'<w:document xmlns:w="{scanner.WORD_NS[1:-1]}"><w:body><w:p>'
        + "".join(f"<w:r><w:t>{run}</w:t></w:r>" for run in runs)
        + "</w:p></w:body></w:document>"
    )
    bom = codecs.BOM_UTF16_LE if encoding == "utf-16-le" else codecs.BOM_UTF16_BE
    # UTF-16 hides markers even in decompressed bytes; only parsed, joined text
    # exposes the unsafe marker. Clean UTF-16 must not be rejected wholesale.
    payload = bom + xml.encode(encoding)
    assert not any(pattern.search(payload) for pattern in scanner.RULES.values())
    with zipfile.ZipFile(path) as archive:
        parts = {part.filename: archive.read(part) for part in archive.infolist()}
    parts[member] = payload
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, content in parts.items():
            archive.writestr(name, content)
    original = path.read_bytes()
    assert not any(pattern.search(original) for pattern in scanner.RULES.values())

    result = run_guard(tmp_path)

    assert result.returncode == int(unsafe)
    assert f"scratch-path={int(unsafe)}" in result.stdout
    assert "errors=0" in result.stdout
    if unsafe:
        assert "report.docx:1: scratch-path (1 hit(s))" in result.stdout
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert member not in result.stdout + result.stderr
    assert not result.stderr
    assert path.read_bytes() == original


@pytest.mark.parametrize("encoding", ["utf-16-le", "utf-16-be"])
@pytest.mark.parametrize("strict", [False, True])
@pytest.mark.parametrize("unsafe", [False, True])
@pytest.mark.parametrize(
    ("suffix", "member", "root", "unit", "vocabulary"),
    [
        (".xlsx", "xl/sharedStrings.xml", "sst", "si", "spreadsheetml"),
        (".xlsx", "xl/worksheets/sheet1.xml", "worksheet", "is", "spreadsheetml"),
        (".pptx", "ppt/slides/slide1.xml", "sld", "p", "drawingml"),
        (".pptx", "ppt/notesSlides/notesSlide1.xml", "notes", "p", "drawingml"),
        (".zip", "private-SYNTHETIC.xml", "root", "p", "drawingml"),
    ],
)
def test_utf16_package_visible_text_is_decoded(
    tmp_path, encoding, strict, unsafe, suffix, member, root, unit, vocabulary
):
    import codecs
    import zipfile

    namespace = (
        f"http://purl.oclc.org/ooxml/{vocabulary}/main"
        if strict
        else f"http://schemas.openxmlformats.org/{vocabulary}/2006/main"
    )
    runs = ("scratch", "pad/SYNTHETIC") if unsafe else ("Public", " report")
    text = "\n    ".join(f"<r><t>{run}</t></r>" for run in runs)
    xml = (
        '<?xml version="1.0" encoding="UTF-16"?>'
        f'<{root} xmlns="{namespace}"><{unit}>\n    {text}\n</{unit}></{root}>'
    )
    bom = codecs.BOM_UTF16_LE if encoding == "utf-16-le" else codecs.BOM_UTF16_BE
    payload = bom + xml.encode(encoding)
    scanner = load_scanner()
    # Neither byte layer exposes the marker. The guard must decode XML and
    # join formatted runs, including strict OOXML and presentation notes.
    assert not any(pattern.search(payload) for pattern in scanner.RULES.values())
    path = tmp_path / f"report{suffix}"
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(member, payload)
    original = path.read_bytes()
    assert not any(pattern.search(original) for pattern in scanner.RULES.values())

    result = run_guard(tmp_path)

    assert result.returncode == int(unsafe)
    expected = [f"{path.name}:1: scratch-path (1 hit(s))"] if unsafe else []
    expected.append(
        "files_scanned=1 home-path=0 credential=0 private-key=0 "
        f"scratch-path={int(unsafe)} internal-host=0 allowed_hits=0 errors=0"
    )
    assert result.stdout.splitlines() == expected
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert member not in result.stdout + result.stderr
    assert not result.stderr
    assert path.read_bytes() == original


@pytest.mark.parametrize("suffix", [".docx", ".xlsx", ".pptx", ".zip"])
@pytest.mark.parametrize("location", ["zip-comment", "xml-attribute", "auxiliary"])
def test_packages_preserve_raw_byte_and_member_scans(tmp_path, suffix, location):
    import zipfile

    path = tmp_path / f"report{suffix}"
    member = {
        ".docx": "word/document.xml",
        ".xlsx": "xl/sharedStrings.xml",
        ".pptx": "ppt/slides/slide1.xml",
        ".zip": "public.xml",
    }[suffix]
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(member, "<root>Public report</root>")
    with zipfile.ZipFile(path, "a", compression=zipfile.ZIP_DEFLATED) as archive:
        if location == "zip-comment":
            archive.comment = b"ghp_SYNTHETIC"
        elif location == "xml-attribute":
            archive.writestr("custom/metadata.xml", '<x hidden="ghp_SYNTHETIC"/>')
        else:
            # Non-UTF-8 binary members still require a decompressed byte scan.
            archive.writestr("custom/data.bin", b"\xff\x00ghp_SYNTHETIC\x00\xfe")
    original = path.read_bytes()
    if location != "zip-comment":
        # Only decompression exposes these findings; visible XML omits attributes.
        assert not any(pattern.search(original) for pattern in load_scanner().RULES.values())
    result = run_guard(tmp_path)
    assert result.returncode == 1
    assert result.stdout.splitlines() == [
        f"{path.name}:1: credential (1 hit(s))",
        "files_scanned=1 home-path=0 credential=1 private-key=0 "
        "scratch-path=0 internal-host=0 allowed_hits=0 errors=0",
    ]
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert not result.stderr
    assert path.read_bytes() == original


@pytest.mark.parametrize("member", ["word/charts/chart1.xml", "word/diagrams/data1.xml"])
@pytest.mark.parametrize(
    "namespace",
    [
        "http://schemas.openxmlformats.org/drawingml/2006/main",
        "http://purl.oclc.org/ooxml/drawingml/main",
    ],
)
def test_docx_drawingml_split_text_is_scanned(tmp_path, member, namespace):
    import zipfile

    path = tmp_path / "report.docx"
    write_docx(path, [["Public report"]])
    with zipfile.ZipFile(path, "a", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(
            member,
            f'<a:root xmlns:a="{namespace}"><a:p><a:r><a:t>gh</a:t></a:r>'
            "<a:r><a:t>p_SYNTHETIC</a:t></a:r></a:p></a:root>",
        )
    result = run_guard(tmp_path)
    assert result.returncode == 1
    assert "credential=1" in result.stdout and "errors=0" in result.stdout
    assert "SYNTHETIC" not in result.stdout + result.stderr


@pytest.mark.parametrize("suffix", [".docx", ".xlsx", ".pptx", ".zip"])
def test_package_corrupt_auxiliary_member_fails_closed(tmp_path, suffix):
    import struct
    import zipfile

    path = tmp_path / f"a-report{suffix}"
    write_docx(path, [["Public report"]])
    with zipfile.ZipFile(path, "a", compression=zipfile.ZIP_STORED) as archive:
        archive.writestr("media/image.bin", b"SYNTHETIC image bytes")
        member = archive.getinfo("media/image.bin")
    content = bytearray(path.read_bytes())
    name_size, extra_size = struct.unpack_from("<HH", content, member.header_offset + 26)
    offset = member.header_offset + 30 + name_size + extra_size
    content[offset] ^= 1
    path.write_bytes(content)
    original = path.read_bytes()
    # The stored member still decompresses; CRC validation must reject it.
    with zipfile.ZipFile(path) as archive, pytest.raises(zipfile.BadZipFile, match="CRC"):
        archive.read(member)
    (tmp_path / "z-report.md").write_text("Public report.\n")

    result = run_guard(tmp_path)

    assert result.returncode == 1
    assert result.stdout.splitlines() == [
        f"ERROR: {path.name}: invalid or oversized package",
        "files_scanned=2 home-path=0 credential=0 private-key=0 "
        "scratch-path=0 internal-host=0 allowed_hits=0 errors=1",
    ]
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert member.filename not in result.stdout + result.stderr
    assert not result.stderr
    assert path.read_bytes() == original


@pytest.mark.parametrize(
    ("suffix", "kind"),
    [
        (".docx", "missing-document"),
        *[
            (suffix, kind)
            for suffix in (".docx", ".xlsx", ".pptx", ".zip")
            for kind in ("encrypted", "unsupported-compression")
        ],
    ],
)
def test_unreadable_package_structure_fails_closed_through_cli(tmp_path, suffix, kind):
    import struct
    import zipfile

    path = tmp_path / f"a-report{suffix}"
    member = {
        ".docx": "word/header1.xml" if kind == "missing-document" else "word/document.xml",
        ".xlsx": "xl/sharedStrings.xml",
        ".pptx": "ppt/slides/slide1.xml",
        ".zip": "private-SYNTHETIC.xml",
    }[suffix]
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(member, "<document>SYNTHETIC</document>")
    if kind != "missing-document":
        content = bytearray(path.read_bytes())
        central = content.index(b"PK\x01\x02")
        # Keep the local and central ZIP headers consistent. Bit 0 declares
        # encryption; compression method 99 is unsupported by zipfile.
        local_field, central_field, value = (6, 8, 1) if kind == "encrypted" else (8, 10, 99)
        for offset in (local_field, central + central_field):
            struct.pack_into("<H", content, offset, value)
        path.write_bytes(content)
    original = path.read_bytes()
    # Rule exceptions cannot authorize an unreadable package, even when every
    # rule has an explicit exception for this outer file.
    allowlist_for(tmp_path).write_text(
        "".join(
            f"{path.name}:{rule} # Reviewed synthetic fixture.\n" for rule in load_scanner().RULES
        )
    )
    (tmp_path / "z-report.md").write_text("Public report.\n")

    result = run_guard(tmp_path)

    assert result.returncode == 1
    assert result.stdout.splitlines() == [
        f"ERROR: {path.name}: invalid or oversized package",
        "files_scanned=2 home-path=0 credential=0 private-key=0 "
        "scratch-path=0 internal-host=0 allowed_hits=0 errors=1",
    ]
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert member not in result.stdout + result.stderr
    assert not result.stderr
    assert path.read_bytes() == original


@pytest.mark.parametrize("suffix", [".docx", ".xlsx", ".pptx", ".zip"])
@pytest.mark.parametrize("compression", ["deflate", "bzip2", "lzma"])
def test_corrupt_package_compression_continues_scanning_through_cli(tmp_path, suffix, compression):
    import lzma
    import struct
    import zipfile
    import zlib

    method, error = {
        "deflate": (zipfile.ZIP_DEFLATED, zlib.error),
        "bzip2": (zipfile.ZIP_BZIP2, OSError),
        "lzma": (zipfile.ZIP_LZMA, lzma.LZMAError),
    }[compression]
    member_name = {
        ".docx": "word/document.xml",
        ".xlsx": "xl/sharedStrings.xml",
        ".pptx": "ppt/slides/slide1.xml",
        ".zip": "private-SYNTHETIC.xml",
    }[suffix]
    path = tmp_path / ("a-report" + suffix)
    with zipfile.ZipFile(path, "w", compression=method) as archive:
        archive.writestr(member_name, "<document>SYNTHETIC</document>")
        member = archive.getinfo(member_name)
    content = bytearray(path.read_bytes())
    name_size, extra_size = struct.unpack_from("<HH", content, member.header_offset + 26)
    offset = member.header_offset + 30 + name_size + extra_size
    if compression == "lzma":
        # ZIP-LZMA stores a four-byte prefix before its filter properties.
        content[offset + 4] = 0xFF
    elif compression == "deflate":
        # Set the reserved DEFLATE block type to fail before ZIP CRC validation.
        content[offset] |= 0x07
    else:
        # Corrupt the BZip2 stream header, rather than its uncompressed payload.
        content[offset] = 0
    path.write_bytes(content)
    original = path.read_bytes()
    with zipfile.ZipFile(path) as archive, pytest.raises(error):
        archive.read(member_name)
    (tmp_path / "z-report.md").write_text("Public report.\n")

    result = run_guard(tmp_path)

    assert result.returncode == 1
    assert result.stdout.splitlines() == [
        f"ERROR: {path.name}: invalid or oversized package",
        "files_scanned=2 home-path=0 credential=0 private-key=0 "
        "scratch-path=0 internal-host=0 allowed_hits=0 errors=1",
    ]
    assert not result.stderr
    assert "SYNTHETIC" not in result.stdout + result.stderr
    assert member_name not in result.stdout + result.stderr
    assert path.read_bytes() == original
