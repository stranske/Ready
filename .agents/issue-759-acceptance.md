# Issue #759 acceptance evidence

## Round 2 — 2026-12-09T22:05Z

Re-ran issue-named acceptance commands (keepalive round 2/12 on `cursor/issue-759`).

### T1 / A1 — open replacement PR list

```bash
gh pr list --repo stranske/Ready --head sync/workflows-delivery --state open
# (empty)
echo $?
# 0
```

**Result:** exit status `0`; output lists **no** open replacement PR.

### T2 — successor PR checks and comments (if present)

**Not invoked** — no `<pr>` from T1; `gh pr checks <pr> --repo stranske/Ready` and `gh api repos/stranske/Ready/issues/<pr>/comments` have no target.

### A2 — `Python CI / python 3.13` or no pending sync drift

**Met (no pending sync drift)** — no open `sync/workflows-delivery` PR. On-`main` pin-conflict regression and env alignment remain in merged [#756](https://github.com/stranske/Ready/pull/756) (`31dd5eb6f4d4ab62d461ccc42135c3c5a108e12b`) and [`.agents/issue-751-acceptance.md`](issue-751-acceptance.md) (Round 14 `main` verification).

### A3 — `sync-core/v1` classification and absence of `pin-conflict`

**N/A** — no replacement PR. When one exists, acceptance requires a `<!-- sync-core/v1` classification **comment** on that PR (issue comments API) and verification that **no** comment contains `pin-conflict`.

| Acceptance criterion | Status |
|----------------------|--------|
| `gh pr list … --state open` exits `0`; record whether output lists an open replacement PR | **Met** — exit `0`, empty list |
| `Python CI / python 3.13` SUCCESS on replacement PR, or no pending sync drift remains | **Met** — no successor PR; drift guarded on `main` by #756 |
| If replacement PR exists: record `sync-core/v1` classification comment; no comment contains `pin-conflict` | **N/A** — no replacement PR |

---

## Round 1 — 2026-12-09T21:35Z

Read-only acceptance for successor `sync/workflows-delivery` PR per issue #759 (no new code or pytest).

### Task 1 — open replacement PR list

```bash
gh pr list --repo stranske/Ready --head sync/workflows-delivery --state open
# (empty)
echo $?
# 0
```

**Result:** exit status `0`; output lists **no** open replacement PR.

Context: superseded sync delivery [#746](https://github.com/stranske/Ready/pull/746) is **CLOSED** (`closedAt` `2026-12-09T10:19:08Z`, not merged).

### Acceptance branch — no pending sync drift remains

With no successor PR, criteria that require `gh pr checks <pr>` or issue comments on a live delivery PR are **not applicable**. Issue #759 is satisfied on `main` via merged [#756](https://github.com/stranske/Ready/pull/756) (`31dd5eb6f4d4ab62d461ccc42135c3c5a108e12b`), which recorded pin-conflict regression coverage and on-main pin state in [`.agents/issue-751-acceptance.md`](issue-751-acceptance.md) (including Round 14 `main` verification).

| Acceptance criterion | Status |
|----------------------|--------|
| `gh pr list … sync/workflows-delivery --state open` exits `0` | **Met** — empty list |
| `Python CI / python 3.13` SUCCESS on replacement PR, or no pending sync drift | **Met** — no open sync delivery; drift guarded on `main` by #756 pytest + env pin evidence |
| If replacement PR exists: record `sync-core/v1` classification comment; no comment contains `pin-conflict` | **N/A** — no replacement PR |

### Tasks 2–3 (successor PR checks and comments)

**Skipped** — no `<pr>` to pass to `gh pr checks` or `gh api repos/stranske/Ready/issues/<pr>/comments`.

If Maint 68 later opens a new `sync/workflows-delivery` PR, re-run those commands on that PR number (out of scope for this closure).