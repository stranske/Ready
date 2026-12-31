# Issue #751 acceptance evidence

## Round 15 — issue #838 (premature close guard)

Machine regression encodes round-13 state: keepalive PR #756 `Python CI / python 3.13` **success** does **not** satisfy issue #751 while closed sync PR #746 Gate remains **fail** and there is no `<!-- sync-core/v1` comment on #746/#747.

```bash
pytest tests/test_issue_751_acceptance.py -m "not slow" -q --no-cov
```

Guard implementation: `scripts/issue_751_acceptance.py` (`issue_751_operational_acceptance_met`, `keepalive_ci_substitutes_for_sync_gate`).

---

## Round 14 (closer continuation) — 2026-12-09T19:55Z

Verified remaining `main`-branch state and open sync-PR state:

- `gh pr list --repo stranske/Ready --head sync/workflows-delivery --state open`: `no pull requests match your search in stranske/Ready` (only PR #756 is open on `stranske/Ready`).
- `gh api 'repos/stranske/Ready/contents/.github/workflows/publication-guard.yml?ref=main' --jq .content | base64 -d`: confirmed `python-version: '3.14'` is present on `main`.
- `gh api 'repos/stranske/Ready/contents/.github/workflows/ci-python-versions.env?ref=main' --jq .content | base64 -d`: confirmed `CI_PYTHON_VERSIONS=3.13,3.14` and `CI_PYTHON_VERSION=3.14` are present on `main`.

### Remaining operator-only tasks (left undone by coding agent)

- Dispatching `stranske/Workflows` `.github/workflows/maint-68-sync-consumer-repos.yml` (`phase=promote`, `repos=stranske/Ready`) outside the agent `gh` guard and recording a successor PR's `gh pr checks <pr> --repo stranske/Ready` and `<!-- sync-core/v1` comment cannot be performed by a coding agent (blocked by the orchestrator `gh` guard; only applicable if the owner chooses to dispatch a new consumer-sync PR now that PR #746 is closed/`superseded`).
- Verifying `Python CI / python 3.13` `SUCCESS` without `pin-conflict` on a newly promoted `sync/workflows-delivery` PR cannot be performed because no open `sync/workflows-delivery` PR exists.

---

## Round 13 — 2026-12-09T17:32Z

PR #746 **CLOSED** (`closedAt` `2026-12-09T10:19:08Z`, not merged). No open `sync/workflows-delivery` PR. No `<!-- sync-core/v1` classification comment on #746 or #747 (issue comments API; #747 only has duplicate-detection bot text referencing 3.14 vs 3.15 on #746).

### Task reconciliation (commits `abce0b0e`, this round)

- Added regression coverage tying `ci-python-versions.env` primary pin to `publication-guard.yml` and CI/Gate callers (`tests/test_ci_python_standard.py`, `tests/test_publication_guard_runtime.py`). **Does not** complete T1–T3 or A1/A3 on closed #746.
- Corrected PR #756 test plan: `gh pr checks 746` remains **fail** (Gate path classification); do not check that box until A1 is met on a live sync delivery PR. **#838:** `tests/test_issue_751_acceptance.py` guards against treating keepalive #756 CI as that completion.

### T3 / A3 — sync-core classification (#746 / #747)

**Verified not complete:** no sync-core classification comment; controller target for #746 remains **superseded** (no new round expected for closed #746).

### Local pytest (pin-conflict guards)

```text
pytest tests/test_publication_guard_runtime.py \
  tests/test_ci_python_standard.py::test_ci_python_versions_env_matches_workflow_callers \
  tests/test_ci_python_standard.py::test_ci_python_versions_env_detects_publication_guard_primary_break_and_revert \
  -m "not slow" -q --no-cov
# 5 passed (2026-12-09 round 13)
```

Deliberate-break probes in those tests fail on `CI_PYTHON_VERSION=3.15` / `publication-guard` `3.15` with AssertionError matching `3.15` vs `3.14`.

### PR #756 CI (does not substitute for A1 on #746)

`gh pr checks 756` — `Python CI / python 3.13` **pass** (run `48359789920` on head including regression tests).

### Operator unblock (unchanged)

Maint 68 **promote** for `stranske/Ready` must open a **new** sealed sync delivery PR; then A1/T2 on that PR and sync-core comment on #746 or #747 per acceptance text.

---

## Round 12 — 2026-12-09T16:33Z

PR #746 remains **CLOSED** (`closedAt` `2026-12-09T10:19:08Z`, not merged). Remote ref `sync/workflows-delivery` is **gone** (404). No open sync-labelled PR on `stranske/Ready` (only keepalive [#756](https://github.com/stranske/Ready/pull/756)). `origin/main` is `c8ce3560`; `de5ce289` (PR #749) is an ancestor of `origin/main`.

**Correction vs keepalive brief “CI green”:** [#756](https://github.com/stranske/Ready/pull/756) Gate **pass** (`gh pr checks 756`, run `48347375908`; Python CI skipped — docs-only). Closed [#746](https://github.com/stranske/Ready/pull/746) Gate **fail**, Python CI **skipping** — does **not** satisfy A1/T2.

### T1 — Refresh PR #746 head

| Step | Status |
|------|--------|
| `main` includes PR #749 merge `de5ce289` | verified (`merge-base --is-ancestor de5ce289 origin/main`) |
| Closed PR #746 head `886aa3ef` has `publication-guard.yml` pin `3.14` | verified (A2 command) |
| `sync/workflows-delivery` branch exists | **no** (ref 404) |
| `gh workflow run "Maint 68 Sync Consumer Repos" … -f phase=promote -f repos=stranske/Ready` | **refused** exit **77** (orchestrator gh guard; round 12) |
| Maint 68 runs (last 20 titles) naming `stranske/Ready` | **0** |
| Controller target `sync-core/targets/stranske_ready_746.json` | `disposition: superseded`, `terminal: superseded`, head `886aa3ef`, `last_round` `20261209T103107Z` |

**T1 not complete:** operator/sync-core **Maint 68 canary → promote** must open a **new** sealed delivery; closed #746 and deleted branch cannot be refreshed from this lane.

### T2 / A1 — `gh pr checks 746`

```
Gate / gate                           fail  Path classification failed
Python CI                             skipping
```

No `Python CI / python 3.13` SUCCESS — T2 log inspection **blocked**.

### A2 — `publication-guard.yml` on PR #746 head

Acceptance command on head OID `886aa3ef7564ab9eacf9c1ffca46427eb069bca4`:

```text
python-version: '3.14'
```

**A2 verified** (round 12).

### T3 / A3 — sync-core classification (#746 / #747)

- **No** `<!-- sync-core/v1` classification **comment** on GitHub #746 or #747 (issue + PR review comments, round 12).
- Controller target **superseded** — sync-core will not post a new round for #746.

**A3 not complete** (acceptance requires sync-core **comment** on #746 or #747).

### Operator unblock (unchanged)

1. Run `stranske/Workflows` Maint 68 **promote** for `stranske/Ready` (outside dispatched-agent gh guard).
2. On the **new** sealed sync delivery PR: `gh pr checks <pr>` until `Python CI / python 3.13` SUCCESS; Gate python 3.13 job log (T2).
3. Confirm sync-core posts classification **comment on #746 or #747** without `pin-conflict` or 3.15 vs 3.14 AssertionError (A3), or amend #751 acceptance to target the successor PR.

---

## Round 11 — 2026-12-09T16:18Z

PR #746 remains **CLOSED** (`closedAt` `2026-12-09T10:19:08Z`, not merged). Remote ref `sync/workflows-delivery` is **gone** (404). No open sync-labelled PR on `stranske/Ready`. `main` is `f5906c49`; `de5ce289` (PR #749) is an ancestor of `origin/main`.

**Correction vs keepalive brief “CI green”:** [#756](https://github.com/stranske/Ready/pull/756) Gate **pass** (`gh pr checks 756`, run `48340951474`; Python CI skipped). Closed [#746](https://github.com/stranske/Ready/pull/746) Gate **fail**, Python CI **skipping** — does **not** satisfy A1/T2.

### T1 — Refresh PR #746 head

| Step | Status |
|------|--------|
| `main` includes PR #749 merge `de5ce289` | verified (`merge-base --is-ancestor de5ce289 origin/main`) |
| Closed PR #746 head `886aa3ef` has `publication-guard.yml` pin `3.14` | verified (A2 command) |
| `sync/workflows-delivery` branch exists | **no** (ref 404) |
| `gh workflow run "Maint 68 Sync Consumer Repos" … -f phase=promote -f repos=stranske/Ready` | **refused** exit **77** (orchestrator gh guard; round 11) |
| Maint 68 runs (last 100 titles) naming `stranske/Ready` | **0** |
| Controller target `sync-core/targets/stranske_ready_746.json` | `disposition: superseded`, `terminal: superseded`, head `886aa3ef`, `last_round` `20261209T103107Z` |

**T1 not complete:** operator/sync-core **Maint 68 canary → promote** must open a **new** sealed delivery; closed #746 and deleted branch cannot be refreshed from this lane.

### T2 / A1 — `gh pr checks 746`

```
Gate / gate                           fail  Path classification failed
Python CI                             skipping
```

No `Python CI / python 3.13` SUCCESS — T2 log inspection **blocked**.

### A2 — `publication-guard.yml` on PR #746 head

Acceptance command on head OID `886aa3ef7564ab9eacf9c1ffca46427eb069bca4`:

```text
python-version: '3.14'
```

**A2 verified** (round 11).

### T3 / A3 — sync-core classification (#746 / #747)

- **No** `<!-- sync-core/v1` classification **comment** on GitHub #746 or #747 (issue comments API, round 11).
- Controller target **superseded** — sync-core will not post a new round for #746.

**A3 not complete** (acceptance requires sync-core **comment** on #746 or #747).

### Operator unblock (unchanged)

1. Run `stranske/Workflows` Maint 68 **promote** for `stranske/Ready` (outside dispatched-agent gh guard).
2. On the **new** sealed sync delivery PR: `gh pr checks <pr>` until `Python CI / python 3.13` SUCCESS; Gate python 3.13 job log (T2).
3. Confirm sync-core posts classification **comment on #746 or #747** without `pin-conflict` or 3.15 vs 3.14 AssertionError (A3), or amend #751 acceptance to target the successor PR.

---

## Round 10 — 2026-12-09T15:48Z

PR #746 remains **CLOSED** (`closedAt` `2026-12-09T10:19:08Z`, not merged). Remote ref `sync/workflows-delivery` is **gone** (404). No open sync delivery PR on `stranske/Ready` (only keepalive [#756](https://github.com/stranske/Ready/pull/756)). `main` still contains PR #749 merge `de5ce289` (`merge-base --is-ancestor` verified).

**Correction vs keepalive brief “CI green”:** [#756](https://github.com/stranske/Ready/pull/756) Gate **pass** (`gh pr checks 756`, run `48337772766`; Python CI skipped). Closed [#746](https://github.com/stranske/Ready/pull/746) Gate **fail**, Python CI **skipping** — does **not** satisfy A1/T2.

### T1 — Refresh PR #746 head

| Step | Status |
|------|--------|
| `main` includes PR #749 merge `de5ce289` | verified |
| Closed PR #746 head `886aa3ef` has `publication-guard.yml` pin `3.14` | verified (A2) |
| `sync/workflows-delivery` branch exists | **no** (ref 404) |
| `gh workflow run "Maint 68 Sync Consumer Repos" … -f phase=promote -f repos=stranske/Ready` | **refused** exit **77** (orchestrator gh guard; round 10) |
| Maint 68 runs (last 50 titles) naming `stranske/Ready` | **0** |
| Controller target `sync-core/targets/stranske_ready_746.json` | `disposition: superseded`, `terminal: superseded`, head `886aa3ef`, `last_round` `20261209T103107Z` |

**T1 not complete:** operator/sync-core **Maint 68 canary → promote** must open a **new** sealed delivery; closed #746 and deleted branch cannot be refreshed from this lane.

### T2 / A1 — `gh pr checks 746`

```
Gate / gate                           fail  Path classification failed
gate-summary                          fail  (run 48268593215)
Python CI                             skipping
```

No `Python CI / python 3.13` SUCCESS — T2 log inspection **blocked**.

### A2 — `publication-guard.yml` on PR #746 head

Head OID `886aa3ef7564ab9eacf9c1ffca46427eb069bca4`:

```text
python-version: '3.14'
```

**A2 verified** (round 10).

### T3 / A3 — sync-core classification (#746 / #747)

- **No** `<!-- sync-core/v1` classification **comment** on GitHub #746 or #747 (issue comments search, round 10).
- Controller target **superseded** — sync-core will not post a new round for #746.

**A3 not complete** (acceptance requires sync-core **comment** on #746 or #747).

### Operator unblock (unchanged)

1. Run `stranske/Workflows` Maint 68 **promote** for `stranske/Ready` (outside dispatched-agent gh guard).
2. On the **new** sealed sync delivery PR: `gh pr checks <pr>` until `Python CI / python 3.13` SUCCESS; Gate python 3.13 job log (T2).
3. Confirm sync-core posts classification **comment on #746 or #747** without `pin-conflict` or 3.15 vs 3.14 AssertionError (A3), or amend #751 acceptance to target the successor PR.

---

## Round 9 — 2026-12-09T15:32Z

PR #746 remains **CLOSED** (`closedAt` `2026-12-09T10:19:08Z`, not merged). Remote ref `sync/workflows-delivery` is **gone** (`GET .../git/ref/heads/sync/workflows-delivery` → 404). No open sync delivery PR on `stranske/Ready` (only keepalive [#756](https://github.com/stranske/Ready/pull/756)). `main` still contains PR #749 merge `de5ce289`.

**Correction vs keepalive brief “CI green”:** [#756](https://github.com/stranske/Ready/pull/756) Gate **pass** on docs-only head (`gh pr checks 756`, run `48325351676`; Python CI skipped). That does **not** satisfy A1/T2, which name **closed #746** and `Python CI / python 3.13`.

### T1 — Refresh PR #746 head

| Step | Status |
|------|--------|
| `main` includes PR #749 merge `de5ce289` | verified (`merge-base --is-ancestor de5ce289 origin/main`) |
| Closed PR #746 head `886aa3ef` has `publication-guard.yml` pin `3.14` | verified (A2 command) |
| `sync/workflows-delivery` branch exists for refresh | **no** (ref 404) |
| `gh workflow run "Maint 68 Sync Consumer Repos" … -f phase=promote -f repos=stranske/Ready` | **refused** exit **77** (orchestrator gh guard; round 9) |
| Maint 68 promote runs (last 50) naming `stranske/Ready` | **0** |
| Controller target `sync-core/targets/stranske_ready_746.json` | `disposition: superseded`, `terminal: superseded`, head `886aa3ef`, `last_round` `20261209T103107Z` |

**T1 not complete:** operator/sync-core **Maint 68 canary → promote** must open a **new** sealed delivery; closed #746 and deleted branch cannot be refreshed from this lane.

### T2 / A1 — `gh pr checks 746`

```
state=CLOSED head=886aa3ef
Gate / gate                           fail  Path classification failed
classify changed paths                fail  (run 48268593215)
generated delivery seal               fail
Python CI / python 3.13               (not listed — Gate Python CI skipped)
```

T2 green Gate / `python 3.13` log inspection **blocked**.

### A2 — `publication-guard.yml` on PR #746 head

Head OID `886aa3ef7564ab9eacf9c1ffca46427eb069bca4` — acceptance command output includes:

```text
python-version: '3.14'
```

**A2 verified** (round 9).

### T3 / A3 — sync-core classification (#746 / #747)

- **No** `<!-- sync-core/v1` classification **comment** on GitHub #746 or #747 (issue comments API, round 9; PR #746 issue comments: closer `delivery_disposition: superseded` only).
- Controller target terminal **superseded** — sync-core will not post a new round for #746.

**A3 not complete** (acceptance requires sync-core **comment** on #746 or #747).

### Operator unblock (unchanged)

1. Run `stranske/Workflows` Maint 68 **promote** for `stranske/Ready` (outside dispatched-agent gh guard).
2. On the **new** sealed sync delivery PR: `gh pr checks <pr>` until `Python CI / python 3.13` SUCCESS; Gate python 3.13 job log (T2).
3. Confirm sync-core posts classification **comment on #746 or #747** without `pin-conflict` or 3.15 vs 3.14 AssertionError (A3), or amend #751 acceptance to target the successor PR.

---

## Round 8 — 2026-12-09T14:35Z

PR #746 remains **CLOSED** (`closedAt` `2026-12-09T10:19:08Z`, not merged). No open sync delivery PR on `stranske/Ready` (sync-labelled / `chore: sync workflow` open PRs: **none**). `main` still contains PR #749 merge `de5ce289`.

**Correction vs keepalive brief “CI green”:** [#756](https://github.com/stranske/Ready/pull/756) Gate/CodeRabbit are **pass** on docs-only head (`gh pr checks 756`, run `48319240657`; Python CI skipped). That does **not** satisfy A1/T2, which name **closed #746** and `Python CI / python 3.13`.

### T1 — Refresh PR #746 head

| Step | Status |
|------|--------|
| `main` includes PR #749 merge `de5ce289` | verified (`merge-base --is-ancestor de5ce289 origin/main`) |
| Closed PR #746 head `886aa3ef` has `publication-guard.yml` pin `3.14` | verified (A2 command) |
| `gh workflow run "Maint 68 Sync Consumer Repos" … -f phase=promote -f repos=stranske/Ready` | **refused** exit **77** (orchestrator gh guard; round 8) |
| Maint 68 promote runs since PR #746 closed naming `stranske/Ready` | **none** (latest promote runs: Manager-Mosaic `48324992023` in progress, trip-planner fail `48297429343`, daily auto promote `48235358627` at `05:21Z` before #746 close `10:19Z`) |
| Controller target `sync-core/targets/stranske_ready_746.json` | unchanged: `disposition: superseded`, `terminal: superseded`, head `886aa3ef`, `last_round` `20261209T103107Z` |

**T1 not complete:** only operator/sync-core **Maint 68 canary → promote** can open a fresh sealed delivery; this lane cannot dispatch Maint 68. Closed #746 will not re-run Gate/Python CI.

### T2 / A1 — `gh pr checks 746`

```
state=CLOSED head=886aa3ef
Gate / gate                           fail  Path classification failed
classify changed paths                fail  (run 48268593215)
generated delivery seal               fail
Python CI / python 3.13               (not listed — Gate Python CI skipped)
```

T2 green Gate / `python 3.13` log inspection **blocked**.

### A2 — `publication-guard.yml` on PR #746 head

Head OID `886aa3ef7564ab9eacf9c1ffca46427eb069bca4` — acceptance command output includes:

```text
python-version: '3.14'
```

**A2 verified** (round 8).

### T3 / A3 — sync-core classification (#746 / #747)

- **No** `<!-- sync-core/v1` classification **comment** on GitHub #746 or #747 (issue comments API, round 8).
- #746 has closer `delivery_disposition: superseded` / `desired_tree_mismatch` comment (not sync-core/v1).
- #747 has duplicate-bot and opener/closer routing comments only.

**A3 not complete** (acceptance requires sync-core **comment** on #746 or #747).

### Operator unblock (unchanged)

1. Run `stranske/Workflows` Maint 68 **promote** for `stranske/Ready` (outside dispatched-agent gh guard).
2. On the **new** sealed sync delivery PR: `gh pr checks <pr>` until `Python CI / python 3.13` SUCCESS; Gate python 3.13 job log (T2).
3. Confirm sync-core posts classification **comment on #746 or #747** without `pin-conflict` or 3.15 vs 3.14 AssertionError (A3), or amend #751 if acceptance should target the successor PR.

---

## Round 7 — 2026-12-09T14:03Z

PR #746 remains **CLOSED** (`closedAt` `2026-12-09T10:19:08Z`, not merged). No open sync delivery PR on `stranske/Ready` (open sync-labelled PRs: **none**; keepalive [#756](https://github.com/stranske/Ready/pull/756) only). `main` still contains PR #749 merge `de5ce289`.

### T1 — Refresh PR #746 head

| Step | Status |
|------|--------|
| `main` includes PR #749 merge `de5ce289` | verified (`merge-base --is-ancestor de5ce289 origin/main`) |
| Closed PR #746 head `886aa3ef` has `publication-guard.yml` pin `3.14` | verified (`gh api` on head OID) |
| `gh workflow run "Maint 68 Sync Consumer Repos" … -f phase=promote -f repos=stranske/Ready` | **refused** exit **77** (orchestrator gh guard; round 7) |
| Recent Maint 68 promote runs (last 30) naming `stranske/Ready` | **none** |
| Controller target `sync-core/targets/stranske_ready_746.json` | `disposition: superseded`, `terminal: superseded`, head `886aa3ef`, `last_round` `20261209T103107Z` |

**T1 not complete:** sealed delivery requires operator/sync-core **Maint 68 canary → promote** for `stranske/Ready`; closed #746 will not re-run Gate/Python CI.

### T2 / A1 — `gh pr checks 746`

```
state=CLOSED head=886aa3ef
Gate / gate                           fail  Path classification failed
classify changed paths                fail  (run 48268593215)
generated delivery seal               fail
Python CI / python 3.13               (not listed — Gate Python CI job skipping)
```

T2 green Gate log inspection **blocked** (no SUCCESS on #746).

**Note:** Keepalive [#756](https://github.com/stranske/Ready/pull/756) Gate **pass** (`gh pr checks 756`, run `48300248553`; Python CI skipped — docs-only). This does **not** satisfy A1, which names #746 `Python CI / python 3.13`.

### A2 — `publication-guard.yml` on PR #746 head

Head OID `886aa3ef7564ab9eacf9c1ffca46427eb069bca4` — acceptance command output includes:

```text
python-version: '3.14'
```

**A2 verified** (round 7).

### T3 / A3 — sync-core classification (#746 / #747)

- **No** `<!-- sync-core/v1` classification **comment** on GitHub #746 or #747 (issue comments API + GraphQL PR comments, round 7).
- PR #746 has closer `delivery_disposition: superseded` comment from `stranske` (not sync-core/v1).
- Issue #747 duplicate-bot text references 3.14 vs 3.15 on #746 — **not** a sync-core classification comment.

**A3 not complete** on acceptance wording (requires sync-core **comment**, not controller disposition or bot duplicate text).

### Operator unblock (unchanged)

1. Run `stranske/Workflows` Maint 68 **promote** for `stranske/Ready` (outside dispatched-agent gh guard).
2. On the **new** sealed sync delivery PR: `gh pr checks <pr>` until `Python CI / python 3.13` SUCCESS; Gate python 3.13 job log (T2).
3. Confirm sync-core posts classification **comment on #746 or #747** without `pin-conflict` or 3.15 vs 3.14 AssertionError (A3), or amend #751 if acceptance should target the successor PR.

---

## Round 6 — 2026-12-09T12:16Z

PR #746 remains **CLOSED** (`closedAt` `2026-12-09T10:19:08Z`, not merged). No open `sync/workflows-delivery` PR on `stranske/Ready` (only keepalive [#756](https://github.com/stranske/Ready/pull/756)). `main` still contains PR #749 merge `de5ce289`.

### T1 — Refresh PR #746 head

| Step | Status |
|------|--------|
| `main` includes PR #749 merge `de5ce289` | verified (`merge-base --is-ancestor de5ce289 origin/main`) |
| Closed PR #746 head `886aa3ef` has `publication-guard.yml` pin `3.14` | verified (`gh api` on head OID) |
| `gh workflow run "Maint 68 Sync Consumer Repos" … -f phase=promote -f repos=stranske/Ready` | **refused** exit **77** (orchestrator gh guard; round 6) |
| Post-close sync-core target | `disposition: superseded`, `terminal: superseded`, head `886aa3ef` (`last_round` `20261209T103107Z`) |

**T1 not complete:** acceptance requires a Maint-68-regenerated sealed delivery; this lane cannot start Maint 68. Operator or sync-core must run **canary → promote** to open a **new** delivery PR (#746 will not re-run Gate/Python CI while closed).

### T2 / A1 — `gh pr checks 746`

```
state=CLOSED head=886aa3ef
Gate / gate                           fail  Path classification failed
classify changed paths                fail  (run 48268593215)
generated delivery seal               fail
Python CI / python 3.13               skipping
```

Green Gate / `python 3.13` log inspection **not applicable** (no SUCCESS on #746).

### A2 — `publication-guard.yml` on PR head

Head OID `886aa3ef7564ab9eacf9c1ffca46427eb069bca4`:

```text
python-version: '3.14'
```

### T3 / A3 — sync-core classification (#746 / #747)

- **No** `<!-- sync-core/v1` classification **comment** on GitHub #746 or #747 (GraphQL + REST comment search, round 6).
- Controller target for #746: **superseded** (no `pin-conflict` / 3.15 vs 3.14 AssertionError in disposition metadata).
- Issue #747 has unrelated duplicate-detection bot text referencing pin mismatch; it is **not** a sync-core classification comment.

**A3 not complete:** acceptance requires the named **comment on #746 or #747**, not controller-local disposition alone.

### Keepalive PR #756

`gh pr checks 756` — Gate **pass** (docs-only; Python CI skipped). Does **not** satisfy issue #751 named checks on closed #746.

### Operator unblock (unchanged)

1. Dispatch `stranske/Workflows` Maint 68 **promote** for `stranske/Ready` (or wait for scheduled promote).
2. On the **new** sealed sync delivery PR: `gh pr checks <pr>` until `Python CI / python 3.13` is SUCCESS; then Gate python 3.13 job log (T2).
3. Confirm sync-core posts classification **comment on #746 or #747** without `pin-conflict` or 3.15 vs 3.14 AssertionError (A3). Amend issue #751 if the acceptance target should move off closed #746.

---

## Round 5 — 2026-12-09T12:02Z

PR #746 remains **CLOSED** (`closedAt` `2026-12-09T10:19:08Z`). No open `sync/workflows-delivery` PR on `stranske/Ready`. `main` still contains PR #749 merge `de5ce289`.

### T1 — Refresh PR #746 head

| Step | Status |
|------|--------|
| `main` includes PR #749 merge `de5ce289` | verified (`git merge-base --is-ancestor de5ce289 origin/main`) |
| Closed PR #746 head `886aa3ef` has `publication-guard.yml` pin `3.14` | verified |
| `gh workflow run "Maint 68 Sync Consumer Repos" … -f phase=promote -f repos=stranske/Ready` | **refused** exit **77** (orchestrator gh guard; same as rounds 3–4) |
| Post-close sync-core target | `disposition: superseded`, `terminal: superseded`, head `886aa3ef` (`last_round` `20261209T103107Z`) |

**T1 not complete:** acceptance names a refreshed/regenerated Maint-68 delivery for #746; this lane cannot dispatch Maint 68. Operator or sync-core must run **canary → promote** to open a **new** sealed sync PR.

### T2 / A1 — `gh pr checks 746`

```
state=CLOSED head=886aa3ef
Gate / gate                           fail  Path classification failed
classify changed paths                fail  (run 48268593215)
generated delivery seal               fail
Python CI / python 3.13               skipping
```

Green Gate / python 3.13 log inspection **not applicable** (no SUCCESS on #746).

### A2 — `publication-guard.yml` on PR head

Head OID `886aa3ef7564ab9eacf9c1ffca46427eb069bca4`:

```text
python-version: '3.14'
```

### T3 / A3 — sync-core classification (#746 / #747)

- Still **no** `<!-- sync-core/v1` classification **comment** on GitHub #746 or #747 (issue comment API, this round).
- Controller target for #746: **superseded** (no `pin-conflict` / AssertionError in disposition metadata).
- Comments on #751 are closer-core triage only, not sync-core classification on #746/#747.

**A3 not complete:** acceptance requires the named **comment on #746 or #747**, not controller-local disposition alone.

### Keepalive PR

[#756](https://github.com/stranske/Ready/pull/756) — Gate **pass** on head (docs-only; Python CI skipped). **Does not satisfy** issue #751’s named checks on #746.

### Acceptance target and operator unblock

Issue #751 **still names closed sync PR #746** for T2/A1 (`gh pr checks 746` → `Python CI / python 3.13` SUCCESS) and **GitHub #746 or #747** for T3/A3 (sync-core classification **comment** on those threads). Green Gate on #756 does **not** substitute unless #751 is amended.

1. Dispatch `stranske/Workflows` Maint 68 **promote** for `stranske/Ready` (or wait for scheduled promote) to open a **new** sealed delivery PR (#746 will not re-run checks while closed).
2. On the **sync delivery PR** that carries the regenerated seal: run `gh pr checks <pr> --repo stranske/Ready` until `Python CI / python 3.13` is SUCCESS; then inspect the green python 3.13 job log (T2). Not met by success on #756 alone.
3. Confirm sync-core posts a classification **comment on stranske/Ready#746 or #747** containing neither `pin-conflict` nor the 3.15 vs 3.14 AssertionError (A3).

---

## Round 4 — 2026-12-09T11:47Z

PR #746 remains **CLOSED** (`closedAt` `2026-12-09T10:19:08Z`). No open `sync/workflows-delivery` PR on `stranske/Ready`. `main` is `dbddc359` and **contains** PR #749 merge `de5ce289`.

### T1 — Refresh PR #746 head

| Step | Status |
|------|--------|
| `main` includes PR #749 merge `de5ce289` | verified (`merge-base --is-ancestor de5ce289 origin/main`) |
| Closed PR #746 head `886aa3ef` has `publication-guard.yml` pin `3.14` | verified |
| `gh workflow run "Maint 68 Sync Consumer Repos" … -f phase=promote -f repos=stranske/Ready` | **refused** exit **77** (orchestrator gh guard; same message as round 3) |
| Post-close sync-core target | `disposition: superseded`, `terminal: superseded`, head `886aa3ef` (controller `sync-core/targets/stranske_ready_746.json`, `last_round` `20261209T103107Z`) |

**T1 not complete:** sealed delivery cannot be refreshed from this lane. Operator or sync-core must run **Maint 68 canary → promote** for `stranske/Ready` (or wait for the daily cycle) to open a **new** sealed delivery PR; closed #746 will not re-run Gate/Python CI.

### T2 / A1 — `gh pr checks 746`

```
state=CLOSED head=886aa3ef
Gate / gate                           fail  Path classification failed
classify changed paths                fail  (run 48268593215)
generated delivery seal               fail
Python CI / python 3.13               skipping
```

Green Gate / python 3.13 log inspection **not applicable**.

### A2 — `publication-guard.yml` on PR head

Head OID `886aa3ef7564ab9eacf9c1ffca46427eb069bca4`:

```text
python-version: '3.14'
```

### T3 / A3 — sync-core classification (#746 / #747)

- Still **no** `<!-- sync-core/v1` (or pin-conflict / AssertionError) **comment** on GitHub #746, #747, or #751 threads (API search this round).
- Controller target for #746 is **superseded** with empty reason list (no `pin-conflict`, no `3.15` vs `3.14` AssertionError in disposition metadata).
- Earlier classifier artifacts at sealed head `bfaee0e` included `pin-conflict` / python 3.13 AssertionError; they do not apply to the closed orphan head.

**A3 not complete on strict reading:** acceptance names a **GitHub comment**, not controller-local disposition.

### Keepalive PR

[#756](https://github.com/stranske/Ready/pull/756) — Gate **pass** on head `a0301e01` (run `48289648119`, docs-only; Python CI skipped).

### Operator unblock (historical — see Round 5 for explicit acceptance target)

1. Dispatch `stranske/Workflows` Maint 68 **promote** for `stranske/Ready` with valid Maint 71 canary evidence (or wait for scheduled promote).
2. Let Maint 71 seal the new delivery PR, then re-run `gh pr checks <new-sync-pr>` until `Python CI / python 3.13` is SUCCESS (issue #751 names **#746** specifically for A1; amend issue or treat successor PR only if scope changes).
3. Confirm sync-core posts a classification **comment on #746 or #747** without pin-conflict / 3.15 vs 3.14 AssertionError.

---

## Round 3 — 2026-12-09T11:15Z

PR #746 is **CLOSED** (not merged) since `2026-12-09T10:19:08Z`. Branch `sync/workflows-delivery` still points at `886aa3ef`; no open replacement sync PR exists.

### T1 — Refresh PR #746 head

| Step | Status |
|------|--------|
| `main` includes PR #749 merge `de5ce289` (merged `2026-12-09T06:06:49Z`) | verified |
| Closed PR #746 head `886aa3ef` has `publication-guard.yml` pin `3.14` | verified (orphan vs sealed delivery) |
| Dispatch `maint-68-sync-consumer-repos.yml` for Ready | **refused** — orchestrator `gh` guard exit 77 (production Maint 68 not startable from dispatched agents) |
| Maint 71 run `48279696319` (`2026-12-09T10:18Z`) | `stranske/Ready#746` → `stale_closed`, `next=close-or-refresh-delivery` |

**T1 not complete:** acceptance names a regenerated Maint-68 delivery, not a manual branch push. Operator must dispatch Maint 68 (canary → promote) for `stranske/Ready` to open/refresh a sealed sync PR; prior #746 cannot be re-gated while closed.

### T2 / A1 — `gh pr checks 746`

```
state=CLOSED head=886aa3ef
Gate / gate                           fail  Path classification failed
classify changed paths                fail  (last run 48268593215)
generated delivery seal               fail
Python CI / python 3.13               skipping
```

Green Gate / python 3.13 log inspection **not applicable** (no SUCCESS).

### A2 — `publication-guard.yml` on PR head

Exact acceptance command on closed head `886aa3ef7564ab9eacf9c1ffca46427eb069bca4`:

```text
python-version: '3.14'
```

### T3 / A3 — sync-core classification (#746 / #747)

- Still **no** `<!-- sync-core/v1` comment on GitHub issues/PR threads #746 or #747.
- Controller `sync-core/rounds.jsonl` round `2026-12-09T10:31:49Z`: `stranske/Ready#746` → disposition **`superseded`**, `reasons: []` (no `pin-conflict`, no `3.15` vs `3.14` AssertionError in classification reasons).
- Prior rounds at head `bfaee0e` carried `pin-conflict`; latest round does not.

**A3 not complete on strict reading:** acceptance requires the classification **comment** on #746/#747, not local rounds only.

### Keepalive PR

[#756](https://github.com/stranske/Ready/pull/756) (`cursor/issue-751`) — Gate green (docs-only); unrelated to sync PR #746 gate.

---

## Round 2 — 2026-12-09T10:22Z

Sync PR head: `886aa3ef` on `sync/workflows-delivery` (PR #746).

### T1 — Refresh PR #746 head

| Step | Status |
|------|--------|
| `main` includes PR #749 merge `de5ce289` (publication-guard 3.14) | verified |
| PR #746 head carries `python-version: '3.14'` on `publication-guard.yml` | verified (commit `886aa3ef`) |
| Dispatch `maint-68-sync-consumer-repos.yml` promote for Ready | **not run** — orchestrator `gh` guard blocks production Maint 68/71 dispatch from dispatched agents |
| Prior manual push to `sync/workflows-delivery` | done before this round; fixed pin but broke generated-delivery contract |

**Maint 71** (`stranske/Workflows` run `48279696319`, 2026-12-09T10:18Z): `stranske/Ready#746` → `stale_closed`, `desired_tree_mismatch`, `next=close-or-refresh-delivery`. PR body delivery record still seals `bfaee0ec`, not current head `886aa3ef`.

**Unblock:** operator or sync-core must run **Maint 68 promote** (or daily cycle) to regenerate/refresh the delivery from current `main`, then **Maint 71** seal — not another consumer-branch pin cherry-pick.

### T2 / A1 — `gh pr checks 746`

```
Gate / gate                           fail  Path classification failed
classify changed paths                fail  sealed_head_mismatch
generated delivery seal               fail  sealed_head_mismatch
Python CI / python 3.13               skipping (Gate failed first)
```

Latest Gate on head `886aa3ef`: run `48268593215` (2026-12-09T09:13Z). **Not SUCCESS.**

Earlier pin failure (head `bfaee0e`, run `48235545944`): `Python CI / python 3.13` **failure** — assert `['3.15']==['3.14']`.

### A2 — `publication-guard.yml` on PR head

Command (head OID `886aa3ef7564ab9eacf9c1ffca46427eb069bca4`):

```text
python-version: '3.14'
```

### T3 / A3 — sync-core classification (#746 / #747)

- No `<!-- sync-core/v1` **comment** on GitHub issues #746 or #747 yet.
- Controller-local latest round for `stranske/Ready#746` (sync-core `rounds.jsonl`, disposition **`seal-pending`**, owner `maint-71`):
  - `generated delivery seal: delivery_not_sealed (pipeline state)`
  - `classify changed paths: delivery_not_sealed (pipeline state)`
- **No** `pin-conflict` disposition and **no** `3.15` vs `3.14` AssertionError in latest-round reasons (prior rounds at head `bfaee0e` were `pin-conflict`).
- Issue #747 title records the original pin-conflict finding; that is not the “next round” comment the acceptance text names.

### Keepalive PR

Evidence PR: [#756](https://github.com/stranske/Ready/pull/756) (`cursor/issue-751`) — Gate green (docs-only).