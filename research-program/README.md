# Research Program 2026-09 — how to restart or steer me

**Owner inbox (phone-friendly):** https://github.com/stranske/Ready/issues/553 — comment `answer <qid>: …`, `pause`, `resume`, `resume <unit>`, `stop phase <n>`, `note: …`.
**Live status:** https://github.com/stranske/Ready/blob/main/research-program/STATUS.md (rewritten every tick; mirror of this directory).

## What runs where
| Executor | Cadence | Trigger | Depends on |
|---|---|---|---|
| Codex automation `research-program` (Astra/high) | hourly :10 | Codex app (must be running) | ChatGPT Pro window |
| Claude scheduled task `research-program-worker` | 06:00, 12:00, 18:00 local | Claude desktop app (open, logged in) | Claude Max window |
| Orchestrator offloads (gemini/cursor/vibe) | called by either executor | dispatcher.py | their own pools |
| Stall detector `research-program` (checkin.py) | every 6 h | launchd `com.stranske.checkin-runner` | nothing else |
| Cloud routine "Research Program — inbox responder" | on inbox comment + daily 13:00 UTC | claude.ai (no local dependency) | Ready repo only |

All state is in this directory (local disk, not Dropbox): `queue.jsonl`, `CHECKPOINT.md`, `QUESTIONS.md`, `STATUS.md`, `state.json`, `artifacts/`. The engine is `program.py` (deterministic; run `python3 program.py --help`).

## If nothing has happened for a while
1. Open STATUS.md. If the last checkpoint is > 8 h old: the executors are not firing. Check (a) the Codex app is running, (b) the Claude desktop app is open and signed in (`~/Library/Logs/Claude/main.log` for `oauth failed`), (c) capacity: `~/.codex/handoff/capacity.json` agents' `state`.
2. Any Claude session (desktop, web, phone with a computer environment) can act as an executor: paste EXECUTOR_PROMPT.md and run it with `--executor claude`.
3. A dead unit: `python3 program.py release <id>` then let the next tick pick it up; its CHECKPOINT.md is in the unit's OUT directory.
4. Comment `pause` on the inbox to stop all executors; `resume` to continue.

## Program shape
Track A dossiers → A-verify → 00-INDEX → docx; Track B briefs R1–R7 → B2 gap analysis → B3 interop architecture → B4 issue bodies; Track C coverage matrix → curriculum + tool-literacy loop design; Track D demand-driven audits (`program.py refill-check`, every 12 hours). Plan: `Code/Projects/research-program-2026-09/`.

## 2026-09-04 readiness repair

The launchd driver runs one unit per invocation every 15 minutes, through the local
Orchestrator mirror. `[LOCAL_WORKSPACE]/` is now a durable directory under this engine, not a
temporary-session symlink. Phase stops are enforced at claim time. Offload process
status, dispatcher result status, and fresh output are all required for completion.
The inbox is paginated; mirror delivery is serialized and pending pushes retry on
subsequent ticks, including empty ticks. Audit identifiers are unique per round.

The 80% cross-provider allowance is a planning target, not an independently measured
aggregate-spend cap in this engine. Routing still uses Orchestrator capacity controls.

Audit completion now records each round’s newly filed issue URLs. Subsequent refill thresholds use that completed round, not cumulative intake history.

State replacement is atomic; maintenance/digest writers merge their own fields under a separate lock, and inbox consumers are serialized. Concurrent ticks retain owner pause/phase-stop commands.

## 2026-10-11 worker write boundary

Workers no longer run with this directory as their cwd. Each unit runs in `unitdirs/<unit>/` (links to
`artifacts/`, `[LOCAL_WORKSPACE]/`, `briefs/` and `OWNER_NOTES.md` inside it) and may write only there, in its
output directory under `artifacts/`, in `artifacts/proposals/`, in its own clone's working tree (not
`.git`) and in temp. Everything else here — `driver.py`, `program.py`, `tools/`, briefs, wrappers,
the queue, state, notes, the mirror — is read-only to workers. codex is held by its own sandbox,
cursor/gemini/vibe by a seatbelt profile (`dispatcher.offload(write_boundary=…)` in the Orchestrator).
The driver refreshes a unit's clone first with git hooks switched off.

A worker that wants to change the program writes a unified diff to `artifacts/proposals/<unit>.patch`.
Nothing applies it: STATUS lists live proposals (FYI) and they expire after 14 days. Apply one from an
interactive session. Proposals are never published to the mirror.

STATUS prints `Worker write boundary: on | BLOCKING n | OFF`. BLOCKING means the Orchestrator mirror
predates `write_boundary`; syncing the mirror clears it, and units wait as `not-ready` without burning
attempts. Kill switch: `RP_WORKER_BOUNDARY=0` restores the old cwd and wrapper exactly. Snapshot of the
pre-change directory: `~/.codex/backups/research-program-2026-10-11/`.

## 2026-12-24 forward reviews (owner: "Finish it")

`forward.py` adds two unit kinds that only the driver runs. `D5-forward-<Repo>` asks what a product should do next (dimensions 4 to 8 of the
repo-audit skill). The driver grades it with the skill's own `audit_gate.grade_files`, using two model families that did not write it, for at most three rounds.
Its one top recommendation is filed only if the dimension it comes from was graded substantial. `D6-check-<Repo>` runs when that issue closes: an agent that
did not build it uses it in the product. "No" reopens the issue once; a second "no", "not planned" or 60 days unbuilt drops it.
Orchestrator ONLY (owner, 2026-12-25); `forward.ORDER` is the list. One review at a time, 3 days apart, each product again after 90 days (14 if its review was refused or failed, once products never reviewed have had their turn), behind defect rounds. No step asks for a person.
See it: `python3 program.py forward-status` (also a line in STATUS.md). State: `forward-ledger.json`. Tests: `test_forward.py`.
Off switch: delete the `forward-check` call in `cmd_tick_prelude`. Undo: the `.bak-2026-12-24-forward-review` files. Plan: `Code/Audits/repo-audit-gate-2026-12/FINISH_PLAN.md`.
