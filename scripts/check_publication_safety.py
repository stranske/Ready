"""Check published research files without echoing potentially sensitive content."""

from __future__ import annotations

import argparse
import io
import json
import lzma
import re
import xml.etree.ElementTree as ET
import zipfile
import zlib
from collections import Counter
from pathlib import Path, PurePosixPath

if __package__:
    from .publication_patterns import SCANNER_RULES
else:
    from publication_patterns import SCANNER_RULES

RULES = SCANNER_RULES
# Decode individual JSON strings so diagnostics retain physical source line numbers.
# Include unfinished strings (and a trailing escape) so malformed input fails closed.
JSON_STRING = re.compile(rb'"(?:[^"\\]|\\.)*(?:"|\\?$)')
REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ROOT = REPO_ROOT / "research-program"


def resolve_allowlist(root: Path, allowlist: Path | None) -> Path:
    if allowlist is not None:
        return allowlist
    local = root / ".publication-allow"
    # A dangling policy link is still a selected policy and must fail closed.
    if local.exists() or local.is_symlink():
        return local
    # Legacy exceptions are relative to the canonical research tree. Applying
    # them to another root could suppress findings in unrelated files.
    if root.absolute() == DEFAULT_ROOT:
        return REPO_ROOT / ".publication-allow"
    return local


def load_allowlist(root: Path, allowlist: Path) -> tuple[set[tuple[str, str]], list[str]]:
    """Require exact paths, known rules, and a nonempty documented reason."""
    allowed: set[tuple[str, str]] = set()
    errors: list[str] = []
    path = allowlist
    if path.is_symlink():
        return allowed, [".publication-allow: symlinks are not allowed"]
    if not path.exists():
        return allowed, errors
    # A FIFO can block read_text indefinitely; reject special files before reading.
    if not path.is_file():
        return allowed, [".publication-allow: not a regular file"]
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError):
        return allowed, [".publication-allow: cannot read UTF-8 allowlist"]
    for number, line in enumerate(lines, 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        entry, separator, reason = line.partition(" #")
        name, colon, rule = entry.strip().rpartition(":")
        valid_path = (
            bool(name)
            and name != ".publication-allow"
            and not PurePosixPath(name).is_absolute()
            and ".." not in PurePosixPath(name).parts
            and not any(char in name for char in "*?[]\\")
            and PurePosixPath(name).as_posix() == name
        )
        if name == ".publication-allow":
            errors.append(
                f".publication-allow:{number}: cannot allowlist the allowlist file itself"
            )
        elif (
            not separator or not reason.strip() or not colon or not valid_path or rule not in RULES
        ):
            errors.append(f".publication-allow:{number}: expected exact path:rule # reason")
        elif not (root / name).is_file():
            errors.append(f".publication-allow:{number}: target file does not exist")
        else:
            allowed.add((name, rule))
    return allowed, errors


def scan_allowlist_bytes(
    content: bytes, allowed: set[tuple[str, str]], counts: Counter[str]
) -> None:
    """Scan the selected policy without counting it as publication content."""
    for number, line in enumerate(content.splitlines(), 1):
        for rule, pattern in RULES.items():
            hits = len(pattern.findall(line))
            if not hits:
                continue
            if (".publication-allow", rule) in allowed:
                continue
            counts[rule] += hits
            print(f".publication-allow:{number}: {rule} ({hits} hit(s))")


def line_hits(line: bytes, structured: bool) -> tuple[Counter[str], bool]:
    counts = Counter({rule: len(pattern.findall(line)) for rule, pattern in RULES.items()})
    invalid_string = False
    if structured:
        for match in JSON_STRING.finditer(line):
            raw = match.group()
            # Decode once, including keys; a literal backslash is not a second escape.
            try:
                value = json.loads(raw).encode("utf-8", errors="surrogatepass")
            except (ValueError, UnicodeError):
                # Retain earlier findings and inspect the remaining strings.
                invalid_string = True
                continue
            for rule, pattern in RULES.items():
                # Raw findings already counted above must not be counted twice.
                counts[rule] += max(0, len(pattern.findall(value)) - len(pattern.findall(raw)))
    return counts, invalid_string


DOCX_MAX_MEMBERS = 4096
DOCX_MAX_MEMBER_BYTES = 16 * 1024 * 1024
DOCX_MAX_TOTAL_BYTES = 64 * 1024 * 1024
PACKAGE_SUFFIXES = {".docx", ".xlsx", ".pptx", ".zip"}
WORD_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
PACKAGE_TEXT_UNITS = {
    "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}si",
    "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}is",
    "{http://purl.oclc.org/ooxml/spreadsheetml/main}si",
    "{http://purl.oclc.org/ooxml/spreadsheetml/main}is",
    "{http://schemas.openxmlformats.org/drawingml/2006/main}p",
    "{http://purl.oclc.org/ooxml/drawingml/main}p",
}

WORD_NAMESPACES = (WORD_NS, "{http://purl.oclc.org/ooxml/wordprocessingml/main}")
DRAWING_NAMESPACES = (
    "{http://schemas.openxmlformats.org/drawingml/2006/main}",
    "{http://purl.oclc.org/ooxml/drawingml/main}",
)
MATH_NAMESPACES = (
    "{http://schemas.openxmlformats.org/officeDocument/2006/math}",
    "{http://purl.oclc.org/ooxml/officeDocument/math}",
)
DOCX_PARAGRAPHS = {namespace + "p" for namespace in WORD_NAMESPACES + DRAWING_NAMESPACES}
# Word also allows equations directly in the body, outside any paragraph.
DOCX_EQUATIONS = {
    namespace + name for namespace in MATH_NAMESPACES for name in ("oMathPara", "oMath")
}
DOCX_TEXT = {
    namespace + name for namespace in WORD_NAMESPACES for name in ("t", "instrText", "delText")
} | {namespace + "t" for namespace in DRAWING_NAMESPACES + MATH_NAMESPACES}
DOCX_SEPARATORS = {
    **{namespace + name: "\t" for namespace in WORD_NAMESPACES for name in ("tab", "ptab")},
    **{namespace + name: "\n" for namespace in WORD_NAMESPACES for name in ("br", "cr")},
    **{namespace + "br": "\n" for namespace in DRAWING_NAMESPACES},
}
# Tab stop definitions reuse the w:tab element name but display nothing.
DOCX_TAB_STOPS = {namespace + "tabs" for namespace in WORD_NAMESPACES}
# Children of these equation structures are laid out on different lines or in
# different cells. Other structures, including scripts, read as adjacent text.
MATH_STACKED = {
    namespace + name
    for namespace in MATH_NAMESPACES
    for name in ("oMathPara", "f", "eqArr", "mr", "limLow", "limUpp")
}
# Linear and skewed fractions are displayed with a slash instead of stacked.
MATH_SLASHED_FRACTIONS = {"lin", "skw"}
# Accepting tracked changes drops the first set; rejecting them drops the second.
DOCX_REVISIONS = tuple(
    frozenset(namespace + name for namespace in WORD_NAMESPACES for name in names)
    for names in (("del", "moveFrom"), ("ins", "moveTo"))
)


class _PackageTreeBuilder(ET.TreeBuilder):
    def doctype(self, name, pubid, system):
        raise ValueError("package XML declaration")


def package_xml_text(document: ET.Element):
    buffer: list[str] = []
    pending = [(document, False)]
    while pending:
        node, exiting = pending.pop()
        if exiting:
            buffer.append(node.tail or "")
        elif node.tag in PACKAGE_TEXT_UNITS:
            yield "".join(buffer)
            buffer.clear()
            # Join runs within one string or paragraph. Preserve their whitespace
            # without including indentation between XML elements.
            text_tag = node.tag.rsplit("}", 1)[0] + "}t"
            yield "".join(run.text or "" for run in node.iter(text_tag))
            for descendant in node.iter():
                yield from descendant.attrib.values()
            buffer.append(node.tail or "")
        else:
            yield from node.attrib.values()
            buffer.append(node.text or "")
            pending.append((node, True))
            pending.extend((child, False) for child in reversed(node))
    yield "".join(buffer)


def is_slashed_fraction(node: ET.Element) -> bool:
    return any(
        kind.get(namespace + "val") in MATH_SLASHED_FRACTIONS
        for namespace in MATH_NAMESPACES
        if node.tag == namespace + "f"
        for kind in node.iterfind(f"{namespace}fPr/{namespace}type")
    )


def docx_paragraph_lines(
    document: ET.Element, skipped: frozenset[str] = frozenset()
) -> list[bytes]:
    """Join each paragraph's runs and equations, keeping displayed tabs and breaks.

    A text box can contain paragraphs inside another paragraph. Visit each run
    once and assign it to its nearest paragraph, avoiding cross-paragraph joins
    and repeated descendant scans. Elements named in ``skipped`` are left out
    with their contents, to read one side of the tracked changes.
    """
    lines: list[bytes] = []
    paragraphs: list[list[str]] = []
    # A string entry is a separator to emit between equation parts.
    pending: list[tuple[ET.Element | str, bool]] = [(document, False)]
    while pending:
        node, closing = pending.pop()
        if isinstance(node, str):
            if paragraphs:
                paragraphs[-1].append(node)
            continue
        if closing:
            text = "".join(paragraphs.pop())
            if text.strip():
                lines.append(text.encode("utf-8"))
            continue
        if node.tag in DOCX_TAB_STOPS or node.tag in skipped:
            continue
        if node.tag in DOCX_PARAGRAPHS or (not paragraphs and node.tag in DOCX_EQUATIONS):
            paragraphs.append([])
            pending.append((node, True))
        elif paragraphs and node.tag in DOCX_TEXT:
            paragraphs[-1].append(node.text or "")
        elif paragraphs and node.tag in DOCX_SEPARATORS:
            paragraphs[-1].append(DOCX_SEPARATORS[node.tag])
        slashed = is_slashed_fraction(node)
        stacked = node.tag in MATH_STACKED and not slashed
        if stacked:
            pending.append(("\n", False))
        for child in reversed(node):
            pending.append((child, False))
            if stacked:
                pending.append(("\n", False))
            elif slashed and child.tag.endswith("}den"):
                pending.append(("/", False))
    return lines


def package_text_lines(
    content: bytes,
    *,
    docx: bool = False,
    raw_lines: list[bytes] | None = None,
    revision_layers: list[list[bytes]] | None = None,
) -> list[bytes]:
    """Scan bounded top-level members without extracting or disclosing their text.

    The result includes every tracked change. ``revision_layers`` receives the
    text with the changes accepted or rejected, for members that have any.
    """
    if len(content) > DOCX_MAX_TOTAL_BYTES:
        raise ValueError("DOCX limit")
    lines: list[bytes] = []
    with zipfile.ZipFile(io.BytesIO(content)) as archive:
        members = archive.infolist()
        names = [member.filename for member in members]
        if (
            len(members) > DOCX_MAX_MEMBERS
            or len(names) != len(set(names))
            or (docx and "word/document.xml" not in names)
            or sum(member.file_size for member in members) > DOCX_MAX_TOTAL_BYTES
        ):
            raise ValueError("DOCX limit or structure")
        for member in members:
            if member.file_size > DOCX_MAX_MEMBER_BYTES or member.flag_bits & 1:
                raise ValueError("DOCX limit or encryption")
            with archive.open(member) as stream:
                xml = stream.read(DOCX_MAX_MEMBER_BYTES + 1)
            if len(xml) > DOCX_MAX_MEMBER_BYTES:
                raise ValueError("DOCX member limit")
            if (
                Path(member.filename).suffix.lower()
                in PACKAGE_SUFFIXES | {".tar", ".gz", ".tgz", ".bz2", ".xz", ".7z", ".rar"}
                or xml.startswith(
                    (
                        b"PK\x03\x04",
                        b"PK\x05\x06",
                        b"PK\x07\x08",
                        b"\x1f\x8b",
                        b"BZh",
                        b"\xfd7zXZ\x00",
                        b"7z\xbc\xaf\x27\x1c",
                        b"Rar!\x1a\x07",
                    )
                )
                or xml[257:262] == b"ustar"
                or zipfile.is_zipfile(io.BytesIO(xml))
            ):
                raise ValueError("nested archive")
            if raw_lines is not None:
                raw_lines.extend(xml.splitlines())
            is_xml = member.filename.lower().endswith((".xml", ".rels"))
            if not is_xml:
                if not docx:
                    # Binary members retain byte coverage; UTF-8 text has the same bytes.
                    lines.extend(xml.decode("utf-8", errors="replace").encode("utf-8").splitlines())
                continue
            if (
                len(xml) > DOCX_MAX_MEMBER_BYTES
                or b"<!DOCTYPE" in xml.upper()
                or b"<!ENTITY" in xml.upper()
            ):
                raise ValueError("DOCX XML limit or declaration")
            document = ET.fromstring(xml, parser=ET.XMLParser(target=_PackageTreeBuilder()))
            if not (
                docx and member.filename.startswith("word/") and member.filename.endswith(".xml")
            ):
                for text in package_xml_text(document):
                    lines.extend(text.encode("utf-8").splitlines())
                continue
            for element in document.iter():
                for attribute in element.attrib.values():
                    if attribute:
                        lines.append(attribute.encode("utf-8"))
            lines.extend(docx_paragraph_lines(document))
            if revision_layers is not None:
                for skipped in DOCX_REVISIONS:
                    if any(element.tag in skipped for element in document.iter()):
                        revision_layers.append(docx_paragraph_lines(document, skipped))
    return lines


def docx_text_lines(content: bytes, *, raw_lines: list[bytes] | None = None) -> list[bytes]:
    """Retain Word paragraph boundaries while sharing the bounded package reader."""
    return package_text_lines(content, docx=True, raw_lines=raw_lines)


def scan(root: Path, allowlist: Path | None = None) -> int:
    """Scan bytes in every file; fail closed for missing, unreadable, or linked files."""
    allowlist_path = resolve_allowlist(root, allowlist)
    allowed, errors = load_allowlist(root, allowlist_path)
    if allowlist is not None and not allowlist_path.exists() and not allowlist_path.is_symlink():
        errors.append(".publication-allow: explicitly selected allowlist does not exist")
    counts: Counter[str] = Counter()
    files_scanned = 0
    exceptions = 0
    if not root.is_dir() or root.is_symlink():
        errors.append("research root must be an existing directory, not a symlink")
    else:
        # Path.walk exposes traversal errors rather than silently skipping them.
        def walk_error(_error: OSError) -> None:
            errors.append("research tree contains an unreadable directory")

        for directory, _, filenames in root.walk(on_error=walk_error):
            for filename in sorted(filenames):
                path = directory / filename
                name = path.relative_to(root).as_posix()
                # The selected policy is validated and scanned separately.
                if path.absolute() == allowlist_path.absolute():
                    continue
                if path.is_symlink():
                    errors.append(f"{name}: symlinks are not allowed")
                    continue
                if not path.is_file():
                    errors.append(f"{name}: not a regular file")
                    continue
                try:
                    # Compare file identity so aliases containing '..' cannot
                    # count the selected policy as publication content.
                    if (
                        not allowlist_path.is_symlink()
                        and allowlist_path.is_file()
                        and path.samefile(allowlist_path)
                    ):
                        continue
                    if path.suffix.lower() in PACKAGE_SUFFIXES:
                        # Bound the outer package before decoding its ZIP members.
                        # One extra byte lets the decoder reject oversized input.
                        with path.open("rb") as stream:
                            content = stream.read(DOCX_MAX_TOTAL_BYTES + 1)
                    else:
                        content = path.read_bytes()
                except OSError:
                    errors.append(f"{name}: cannot read file")
                    continue
                files_scanned += 1
                if path.suffix.lower() in PACKAGE_SUFFIXES:
                    try:
                        member_lines: list[bytes] = []
                        revision_layers: list[list[bytes]] = []
                        visible_lines = package_text_lines(
                            content,
                            docx=path.suffix.lower() == ".docx",
                            raw_lines=member_lines,
                            revision_layers=revision_layers,
                        )
                    except (
                        OSError,
                        ValueError,
                        RuntimeError,
                        zipfile.BadZipFile,
                        NotImplementedError,
                        ET.ParseError,
                        zlib.error,
                        lzma.LZMAError,
                        LookupError,
                    ):
                        # Fail closed without disclosing corrupt package contents.
                        errors.append(f"{name}: invalid or oversized package")
                        continue
                    # Preserve byte/member/visible coverage without counting one
                    # exposed marker repeatedly across representations. Counts are
                    # conservative maxima, rather than an inventory of unique secrets.
                    layer_counts = []
                    for layer in (
                        content.splitlines(),
                        member_lines,
                        visible_lines,
                        *revision_layers,
                    ):
                        hits_for_layer: Counter[str] = Counter()
                        for line in layer:
                            hits_by_rule, _ = line_hits(line, structured=False)
                            hits_for_layer.update(hits_by_rule)
                        layer_counts.append(hits_for_layer)
                    for rule in RULES:
                        hits = max(layer[rule] for layer in layer_counts)
                        if not hits:
                            continue
                        if (name, rule) in allowed:
                            exceptions += hits
                        else:
                            counts[rule] += hits
                            print(f"{name}:1: {rule} ({hits} hit(s))")
                    continue
                else:
                    scan_lines = content.splitlines()
                for number, line in enumerate(scan_lines, 1):
                    hits_by_rule, invalid_string = line_hits(
                        line, path.suffix.lower() in {".json", ".jsonl"}
                    )
                    if invalid_string:
                        errors.append(f"{name}:{number}: invalid structured string")
                    for rule, hits in hits_by_rule.items():
                        if not hits:
                            continue
                        if (name, rule) in allowed:
                            exceptions += hits
                        else:
                            counts[rule] += hits
                            # Outer path + rule only; never echo matched publication text.
                            print(f"{name}:{number}: {rule} ({hits} hit(s))")
    if allowlist_path.is_symlink():
        errors.append(".publication-allow: symlinks are not allowed")
    elif allowlist_path.is_file():
        try:
            scan_allowlist_bytes(allowlist_path.read_bytes(), allowed, counts)
        except OSError:
            errors.append(".publication-allow: cannot read file")
    if files_scanned == 0:
        errors.append("zero files scanned")
    for error in errors:
        print(f"ERROR: {error}")
    print(
        f"files_scanned={files_scanned} "
        + " ".join(f"{rule}={counts[rule]}" for rule in RULES)
        + f" allowed_hits={exceptions} errors={len(errors)}"
    )
    return int(bool(errors or any(counts.values())))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    parser.add_argument(
        "--allowlist",
        type=Path,
        default=None,
        help="policy path (default: <root>/.publication-allow; repo fallback only for default root)",
    )
    args = parser.parse_args()
    return scan(args.root, args.allowlist)


if __name__ == "__main__":
    raise SystemExit(main())
