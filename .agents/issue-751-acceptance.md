# Issue #751 acceptance evidence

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