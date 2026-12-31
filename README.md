# Ready — research home for the 2026-09 programme

This repository was the fleet's standby consumer. Since 2026-09-04 it is also the **home of the research programme**: the place where the programme's state is published, where its artifacts are read, and where the owner is reached.

## What lives here

| Path | What it is | Who writes it |
|---|---|---|
| `research-program/STATUS.md` | Live programme status: units done, queued, parked; capacity; open questions | The engine, every worker tick |
| `research-program/CHECKPOINT.md` | Append-only log of every claim, completion, question and repair | The engine |
| `research-program/QUESTIONS.md` | Parked questions, each with the default being followed in the owner's absence | The engine |
| `research-program/queue.jsonl` | The unit queue itself | The engine |
| `research-program/artifacts/dossiers/` | One verified dossier per fleet repo, each with a verification table, plus the fleet index and Word versions | Research units, verified adversarially |
| `research-program/artifacts/research/` | The research briefs, gap analysis, interoperability architecture, skill curriculum and programme plan | Research units |
| `research-program/artifacts/work-bundle/` | The redacted bundle prepared for the owner's work colleagues, the information request, and the answers that came back | Research units, redaction-checked |
| `research-program/artifacts/sweeps/` | Unblock sweeps: frozen issues repaired, stalled work re-routed | The recurring sweep |
| Issue [#553](https://github.com/stranske/Ready/issues/553) | The owner inbox. Commands: `answer <qid>: …`, `pause`, `resume`, `resume <unit>`, `stop phase <n>`, `note: …` | Owner and engine |

## The rule that matters if you are an agent working here

**Everything under `research-program/` is machine-owned.** It is a published mirror of a local engine directory, synchronised with deletion enabled: a file you add or edit there is silently removed or overwritten on the next tick. If something in that tree is wrong, the fix belongs upstream in the engine at `~/.codex/automations/research-program/`, not here. Do not hand-edit artifacts, and do not open pull requests against that tree.

Everything outside `research-program/` is ordinary repository code and is yours to change through the normal issue and pull-request flow.

## Why the artifacts deserve a guard

Two defect classes have already reached this tree and both are invisible on a casual read: a scan once printed token prefixes into a working file, and a batch of issue bodies carried a drafting agent's private working-directory paths, which made the issues unactionable. The work bundle in particular is prepared to be handed to colleagues, so a leaked path or credential fragment here is a real disclosure rather than an untidiness. That is what the publication guard exists to prevent.

Run `python scripts/check_publication_safety.py` with Python 3.13 or later (3.14 preferred) before
publishing. It scans bytes in every file under `research-program/`, including
binary files, and separately scans the selected allowlist exactly once. DOCX, XLSX,
PPTX and ZIP packages also receive bounded decompressed member scans, including
decoded XML text; other binary formats receive byte scans only. JSON and JSONL string
values and keys are also scanned after decoding escapes once, with findings
attributed to their physical source lines. Diagnostics contain
the relative file, line, and rule, never the matched content. Missing or empty
trees, unreadable entries, and symlinks fail the check. The final line reports
files scanned, unallowed hits for every rule (including zeros), allowed hits,
and errors. This mechanical check does not establish that proprietary content is
safe to publish.

The shared credential vocabulary also covers GitHub OAuth and app token families
(`gho_`, `ghs_`, `ghu_`, `ghr_`), Anthropic service-account keys
(`sk-svcacct-`), common Slack bot and app prefixes (`xoxb-`, `xoxp-`, `xoxa-`,
`xoxr-`, `xoxs-`), and AWS access key IDs (`AKIA` plus sixteen uppercase
alphanumerics). Those families use length-bounded scanner expressions and
matching full-value redaction so bare mentions such as `gho_` or `AKIA` in prose
do not match. A follow-up scan of the tracked `research-program/` tree with the
expanded patterns reported
`files_scanned=3706 home-path=0 credential=0 private-key=0 scratch-path=0
internal-host=0 allowed_hits=11 errors=0`.

For an intentional example, manage the policy in the upstream engine that
publishes `research-program/.publication-allow`; do not hand-edit that generated
mirror, because the next refresh overwrites it. Alternatively, keep reviewed
policy in the preserved repo-root `.publication-allow` fallback (when no local
policy is published) or pass an explicit `--allowlist` file. Entries name an exact
path relative to `research-program/`, in the
form `example.md:credential # Synthetic example reviewed for publication.` Each
entry needs a reason and one of `home-path`,
`credential`, `private-key`, `scratch-path`, or `internal-host`. Wildcards and
paths outside the research tree are rejected. An exception covers only that
file and rule; it does not suppress other rules or files. No findings are automatically allowlisted.

An explicit `--allowlist` path takes precedence. Otherwise the scanner uses
`<root>/.publication-allow` when present, then the repo-root `.publication-allow`
as a compatibility fallback only for the default `research-program/` root.
Custom scan roots require a local policy or an explicit `--allowlist`; they do
not inherit exceptions from their parent directory.
This repository retains that fallback outside the
machine-owned tree so publication refreshes preserve its reviewed policy. The
policies are never combined: an invalid or linked local policy fails rather than
falling back to a permissive parent policy. The selected policy is scanned for
findings but does not count as publication content; a policy-only tree fails the
zero-files check.

Preparation is an explicit operator step; CI also exercises it on a disposable
staging copy after the direct scanner pass. The preparation and staged scan use
the same selected policy as the direct scan: the local policy copied with the
research tree when present, otherwise the repo-root fallback. On a separate
staging copy, run `python scripts/prepare_publication.py --staging-root <staging-copy>
--allowlist <selected-policy>` followed by `python scripts/check_publication_safety.py
--root <staging-copy> --allowlist <selected-policy>`.
Publish only after both commands succeed. Preparation replaces private path,
credential and host references with explicit redaction markers. Local evidence
is preserved. Affected JSON and JSONL must remain parseable; ambiguous keys, invalid structured
data requiring redaction, unreadable files and links stop preparation. Clean
historical process captures retain their original bytes. Binary files remain intact
and must pass the guard. DOCX, XLSX, PPTX and ZIP packages retain their bytes during
preparation. The guard scans their top-level decompressed members and decoded XML
text, including spreadsheet shared strings and worksheets, slides and notes.
DOCX inspection joins visible Word paragraph runs, including headers, footers and
footnotes, decodes and scans attribute values on Word XML elements, and decodes and
scans package metadata and custom XML parts. Malformed
XML, invalid packages, encryption, duplicate members, nested archives and package
resource-limit violations fail closed without printing member names or package
text. Unsafe packages must be regenerated upstream; preparation never edits their
bytes. Other binary formats are byte-scanned only.
This export step is not a confidentiality review
and never substitutes for the guard. Correct the source or export policy when
a finding remains; subsequent publication must not restore it.

The Publication guard workflow runs on PRs and pushes to `main`. The required
Gate also calls it unconditionally, including for documentation-only changes;
a failed, cancelled, or skipped scan prevents a successful `Gate / gate` status.
Existing published findings must be removed or individually justified before
the guard can pass. `python -m pytest tests/test_publication_safety.py` tests the
scanner and Gate aggregation against synthetic trees without exposing real hits.

External exporters must install both scripts and their shared
`scripts/publication_patterns.py` module together, then explicitly run preparation
and the guard on the staging copy. This repository does not establish that an
external engine has that integration. Keep original evidence outside the staging
copy. Complete PEM private-key blocks (including PKCS#8, encrypted, RSA, OpenSSH,
EC and DSA forms) are removed in full; incomplete or mismatched blocks stop
preparation. Redaction markers identify local evidence references; they are not
repository paths to use for edits.

### Advisory programme status consistency check

Alongside the binding publication safety guard, run the read-only advisory check
`python scripts/check_programme_status.py` (optionally with `--root <snapshot-dir>`
or `--fail-on-advisories`) to verify consistency across the published
`research-program/` tree without modifying it or changing the publication gate.
It compares unit totals, unique unit ID membership in both directions, and per-ID
states between `research-program/queue.jsonl` and `research-program/STATUS.md`,
and checks done-unit artifact presence and `research-program/CHECKPOINT.md`
completion evidence.

Diagnostics report only safe unit IDs and relative paths. Known output exceptions
(`A-work-side-bundle` report withdrawn in `b93f48f7` at
`artifacts/work-bundle/00-RUN-REPORT.md` and `A-work-side-bundle-refresh` report
recorded under `logs/work-bundle/00-RUN-REPORT-2.md`) are distinguished explicitly
from unexpected missing artifacts. Unresolved engine-owned checkpoint gaps (including
the five known historical unfinished histories) remain visible as advisory findings
with explicit dispositions until the upstream engine appends matching completion
events to `CHECKPOINT.md`; queue/status divergence, duplicate IDs, paired status
swaps, or unexpected missing artifacts fail with a non-zero exit code.
`python -m pytest -q --no-cov tests/test_programme_status_consistency.py tests/test_prepare_publication.py`
exercises the consistency fixtures alongside publication preparation without
altering the repo-wide publication coverage gate.
