# Scorecard — stranske/Workflows — 2026-12-31 — tip dff83611d069b8104d1c0a9c0c24eeab50e7c1dd
Scorecard: 4 work / 15 partial / 0 broken / 0 fabricated / 1 not exercised of 20; journey: partial — consumer sync PRs drained (0 open across 17 consumers), Maint 94 pin PRs (Manager-Mosaic#292, Deliverable-Render#274) remain open awaiting Monday auto-merge, and #6466 (f94df23f) awaits Thursday 05:00 UTC Maint 68 delivery; surfaces unscored 0; closed-still-broken 0

## 1. Purpose and core functions

| id | core function | entry point | expected outcome | source |
|---|---|---|---|---|
| 1 | A maintainer can compile the sync manifest and sees a plan, or a named error | `scripts/sync_manifest_compiler.py` | plan with copy and removal counts | contract |
| 2 | A producer repository can validate a run envelope and sees pass or the violation | `scripts/validate_run_contract.py`, `health-78-backplane-contract.yml` | verdict follows the content | contract |
| 3 | A maintainer can read the weekly metrics and health reports and sees what happened that week | `agents-weekly-metrics.yml`, `health-40-sweep.yml`, `health-86-repeated-failure-alert.yml` | figures for the week and valid health alerts | contract, inventory |
| 4 | A consumer receives a template change and sees it merged | Maint 68, 71, 82 | the managed files land | contract |
| 5 | A pull request author gets a Gate verdict that matches the checks | `pr-00-gate.yml`, `reusable-10-ci-python.yml` | green only if the checks passed | contract |
| 6 | An agent pull request is carried to completion by keepalive | `agents-keepalive-loop.yml`, `agents-keepalive-sweep.yml` | rounds until tasks are done, then stop | contract |
| 7 | A merged pull request gets a verifier verdict | `agents-verifier.yml` | PASS, CONCERNS or FAIL | contract |
| 8 | A failed check is repaired by autofix, or the author is told why not | `autofix.yml`, `agents-autofix-loop.yml` | a commit or a reason | contract |
| 9 | An issue author gets a correct format verdict | `.github/scripts/issue_format.py` | exit 0 only for a usable issue | contract |
| 10 | A reader repository gets a pull request that refreshes its pins | `maint-94-interop-refresh-pins.yml` | the pull request | contract |
| 11 | A maintainer can add a consumer and sees it verified | `list_registered_consumer_repos.py`, `maint-83-bootstrap-consumer.yml` | verified consumer setup | contract |
| 12 | An issue owner can label an issue and sees an agent pull request | `agents-63-issue-intake.yml`, `reusable-agents-issue-bridge.yml` | a pull request for that issue | README, inventory |
| 13 | A protected file change is stopped without approval | `agents-guard.yml` | blocked, then cleared by approval | README, inventory |
| 14 | The owner gets a weekly review of every repository and issues from it | `repo_review_*.py` | fresh packet, issues filed | README |
| 15 | A repository gets dependency and tool-version updates | `maint-52-sync-dev-versions.yml`, Renovate, `pr-46` | merged update pull requests | inventory |
| 16 | A repository gets its false documents found and repaired | `maint-48-docs-drift-audit.yml`, `maint-87-docs-drift-fix-agent.yml` | repair plan, issue or PR | inventory |
| 17 | Review comments from bots are answered or cleared | `agents-bot-comment-handler.yml` | no open bot thread left at merge | inventory |
| 18 | A product can install the shared packages and run the recipes | `packages/`, `maint-95-interop-recipes.yml` | outputs follow inputs | inventory |
| 19 | A maintainer gets releases | `maint-60-release.yml`, `maint-61-release-please.yml` | tagged release | inventory |
| 20 | A closer can use the portable operation fence | `scripts/closer_*.py` | claim held by one owner | inventory |

## 2. Live exercise results

| id | score | how exercised | evidence | varying-input check |
|---|---|---|---|---|
| 1 | WORKS | local CLI | `sync_manifest_compiler.py --manifest .github/sync-manifest.yml` → 247 copies, 67 removals (`sha256:962bd3eb...`) | `/dev/null` manifest exits 1 (`manifest version must be 1`); 54/54 tests pass |
| 2 | PARTIAL | local CLI + CI `health-78` | `health-78` runs green (`52875426499`) | `validate_run_contract.py --tracked-variables` accepts `"2024-02-30"` / `"2026-04-31"` with exit 0 (`#6769`) |
| 3 | PARTIAL | local CLI + JS tests + CI | `weekly-metrics-artifacts.test.js` 54/54 pass; `health-40-sweep` green Dec 30 (`52695776226`); `#6442`/`#6532` merged Dec 29 | `aggregate_agent_metrics.py` varies output on varied NDJSON inputs; `agents-weekly-metrics` awaits `2027-01-04` run; `health-86` misroutes `Maint 52` to Node tests (`#6767`) |
| 4 | PARTIAL | production fleet PRs + sync check | 0 open sync PRs across 17 consumers; `maint-68`/`maint-71` green Dec 30 | `Template`/`Manager-Mosaic` hold stale `model_selection_policy.json` (`#6768`); `#6466` awaits Thu 05:00 UTC wave |
| 5 | PARTIAL | production runs + Gate tests | `pr-00-gate` (`52888433443`), `health-44` (`52891221579`) green; 67/67 trigger/unreadable tests pass | `health-85` cancelled `2026-12-30T11:38Z` before `#6742` (`16:04Z`); `#6745` open |
| 6 | PARTIAL | production runs | `agents-keepalive-sweep` (`52886596579`), `agents-keepalive-loop` (`52889476459`) green | Post-Dec 30 fleet round-budget rate not re-counted |
| 7 | PARTIAL | production runs | `agents-verifier` (`52877120685`, `52875539553`) green | Post-`#6673` fleet refusal rate not re-counted |
| 8 | PARTIAL | production runs | `agents-autofix-loop` (`52889476479`), `autofix` (`52891222237`) green | Post-Dec 30 escalated commit rate not re-counted |
| 9 | WORKS | local CLI + CI | `issue_format.py` valid body → exit 0; `agents-issue-format-guard` green on `#6767`–`#6769` | `/dev/null` → exit 1 (`Missing required sections`) |
| 10 | PARTIAL | production PRs | `maint-94` (`52257773647`) succeeded | `Manager-Mosaic#292` and `Deliverable-Render#274` open and `CLEAN` awaiting Monday auto-merge |
| 11 | PARTIAL | local CLI + CI | `list_registered_consumer_repos.py` lists 17 repos; `maint-83` (`52240483926`) green | Live secrets/onboarding not re-executed |
| 12 | WORKS | production runs | `agents-63` (`52877739572`) green; `agents-auto-label.yml` retired (`#6424`) | Issues `#6745`, `#6754`, `#6756`, `#6762` produced PRs `#6747`, `#6755`, `#6757`, `#6765` |
| 13 | PARTIAL | production runs | `agents-guard` (`52891228684`) & fork publisher (`52891381018`) green | Structural bypasses noted Dec 27 not re-tested |
| 14 | WORKS | production issues | Active issue generation (`#6662`–`#6764`); `#6436`, `#6501`–`#6504` closed | Diverse issue streams generated |
| 15 | PARTIAL | production runs | `maint-52` (`52719492804`), `pr-46` (`52889476423`) green | Open `#6573` (`PR #6621`) for Renovate held Gate |
| 16 | PARTIAL | production runs + doc tests | `maint-87` (`52253990917`) green; 36/36 doc tests pass | Post-fix consumer filing not observed |
| 17 | PARTIAL | production runs | `agents-bot-comment-handler` (`52891221921`) green | Consumer fallback not re-measured |
| 18 | PARTIAL | local tests + CI | `maint-95` (`52729957415`) green; 51 package tests pass (`3` missing `pytest-regressions` locally) | `stranske_pdf_extract` remains scaffolded |
| 19 | PARTIAL | production runs | `maint-60` (`52879566215`, `1.70.11`) & `maint-61` (`52891153008`) green | Consumers still reference `@main`/commits |
| 20 | NOT EXERCISED | code check | Scripts present (`scripts/closer_*.py`) | No live workflow or production caller loads them |

## 3. Audit rounds on this repo
Prior canonical scorecards: 2026-09-23 through 2026-12-27 (`5 / 13 / 1 / 0 / 1 of 20`), Track D refills 2026-12-28 and 2026-12-29, and this round (`4 / 15 / 0 / 0 / 1 of 20`). Closed-still-broken cleared: `#6424` (`agents-auto-label.yml` removed), `#6437` (fixed on `main` via `#6466`), `#6442`/`#6532` (fixed on `main`).

## 4. Core function × audit matrix

| Function | On 2026-12-27 | On 2026-12-31 | What changed |
|---|---|---|---|
| 1 manifest | WORKS | WORKS | |
| 2 envelope | WORKS | PARTIAL | `tracked-variable/v1` calendar-date gap (`#6769`) |
| 3 metrics & health | BROKEN | PARTIAL | `#6442` + `#6532` (`#6610`) fixed weekly metrics on `main`; awaits Monday run; `health-86` `#6767` filed |
| 4 delivery | PARTIAL | PARTIAL | 0 open sync PRs; `#6768` filed on `model_selection_policy.json` |
| 5 Gate | PARTIAL | PARTIAL | `#6425`/`#6448`/`#6589`/`#6482`/`#6417`/`#6418` closed |
| 6–8 keepalive/verifier/autofix | PARTIAL | PARTIAL | `#6554`–`#6557`/`#6475`–`#6478` closed; fleet post-fix rates not re-measured |
| 9 issue format | PARTIAL | WORKS | `#6413`+`#6767`–`#6769` format guard green |
| 10 pin refresh | WORKS | PARTIAL | `Manager-Mosaic#292` and `Deliverable-Render#274` open awaiting Monday auto-merge |
| 11 new consumer | PARTIAL | PARTIAL | `#6435`/`#6455` closed |
| 12 issue intake | WORKS | WORKS | `#6424` retired `agents-auto-label.yml` |
| 13 guard | PARTIAL | PARTIAL | `#6559` closed |
| 14 repo review | WORKS | WORKS | `#6436`/`#6501`–`#6504`/`#6526` closed |
| 15–19 deps/docs/bots/pkgs/releases | PARTIAL | PARTIAL | `#6447`/`#6511`/`#6427` closed; `#6573` open |
| 20 portable fence | NOT EXERCISED | NOT EXERCISED | No live production caller |

## 5. Productivity verdict
All 54 issues from the 2026-12-27 audit (#6413–#6560) closed within 4 days, clearing the broken weekly-metrics condition in source (`#6442`/`#6532`) and draining all 17 consumer sync queues to zero open PRs ahead of Thursday's 05:00 UTC wave. Remaining partial scores reflect scheduled-run lag (weekly metrics Monday run, Maint 94 Monday auto-merge, Thursday Maint 68 delivery of `#6466`), unmeasured post-fix fleet rates on keepalive/verifier/autofix, and three newly verified wiring/contract gaps filed today (`#6767`, `#6768`, `#6769`).

## 6. Surface inventory and coverage
All surfaces in `Workflows-2026-12-31-surface-inventory.txt` (112 root workflows including `health-86-repeated-failure-alert.yml`, 29 template workflows, 17 actions, 217 Python scripts, 2 packages) mapped to CF1–CF20. Unscored: 0.

## 7. Environment notes
Read-only shallow clone at `dff83611d069b8104d1c0a9c0c24eeab50e7c1dd`; working tree untouched. Filed `#6767`, `#6768`, `#6769` via `gh issue create`.
