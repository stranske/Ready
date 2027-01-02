# Research Program 2026-09 — STATUS (generated 2027-01-02T17:36:53Z)

Units: 643 — done 618, failed 19, queued 2, superseded 4
Paused: False   Phase stops: []
Capacity (Orchestrator): codex=shed claude=shed cursor=shed gemini=shed vibe=shed muse=shed
Orchestrator evidence (30d): offload runs 0, bound to a research round 0, scored 0 (PASS 0, FAIL 0, infra 0) — no offload runs
Worker write boundary: on — each unit writes only unitdirs/<unit>/, its output directory, artifacts/proposals/, its own clone's working tree (not .git) and temp
Forward reviews: finished 2, passed 0; top ideas: working 2, in flight 0 (filed 0, being checked 0), dropped 1; next: none due
Claude conservation: off (weekly window available)
Owner inbox: https://github.com/stranske/Ready/issues/553

| id | track | phase | status | agent | executor | title | scorecard |
|---|---|---|---|---|---|---|---|
| readiness-dossier-consistency-20260904 | A | A | done | cursor | driver | Reconcile recovered dossier corrections into existing downstream artif |  |
| A-verify-Trend_Model_Project | A | A1 | done | cursor | driver | Verify dossier artifacts/dossiers/Trend_Model_Project.md against ../cl |  |
| A-verify-Workflows | A | A1 | done | cursor | driver | Verify dossier artifacts/dossiers/Workflows.md against ../[LOCAL_WORKSPACE]/Workf |  |
| A-verify-learning-management-system | A | A1 | done | cursor | driver | Verify dossier artifacts/dossiers/learning-management-system.md agains |  |
| A-verify-Collab-Admin | A | A1 | done | codex | claude | Verify dossier artifacts/dossiers/Collab-Admin.md against ../[LOCAL_WORKSPACE]/Co |  |
| A-verify-Counter_Risk | A | A1 | done | gemini | driver | Verify dossier artifacts/dossiers/Counter_Risk.md against ../[LOCAL_WORKSPACE]/Co |  |
| A-verify-Fine-Art-Archive | A | A1 | done | gemini | codex | Verify dossier artifacts/dossiers/Fine-Art-Archive.md against ../clone |  |
| A-verify-Inv-Man-Intake | A | A1 | done | gemini | driver | Verify dossier artifacts/dossiers/Inv-Man-Intake.md against ../[LOCAL_WORKSPACE]/ |  |
| A-verify-Manager-Database | A | A1 | done | gemini | driver | Verify dossier artifacts/dossiers/Manager-Database.md against ../clone |  |
| A-verify-Orchestrator | A | A1 | done | gemini | driver | Verify dossier artifacts/dossiers/Orchestrator.md against ../[LOCAL_WORKSPACE]/Or |  |
| A-verify-Pension-Data | A | A1 | done | cursor | driver | Verify dossier artifacts/dossiers/Pension-Data.md against ../[LOCAL_WORKSPACE]/Pe |  |
| A-verify-Portable-Alpha-Extension-Model | A | A1 | done | cursor | codex | Verify dossier artifacts/dossiers/Portable-Alpha-Extension-Model.md ag |  |
| A-verify-Template | A | A1 | done | gemini | driver | Verify dossier artifacts/dossiers/Template.md against ../[LOCAL_WORKSPACE]/Templa |  |
| A-verify-Travel-Plan-Permission | A | A1 | done | cursor | driver | Verify dossier artifacts/dossiers/Travel-Plan-Permission.md against .. |  |
| A-verify-trip-planner | A | A1 | done | cursor | driver | Verify dossier artifacts/dossiers/trip-planner.md against ../[LOCAL_WORKSPACE]/tr |  |
| A-dossier-index | A | A2 | done | cursor | driver | Fleet index and shared vocabulary from verified dossiers (needs >=12 v |  |
| A-personal-reuse-note | A | A2 | done | cursor | driver | Reuse note across personal repos (FAA, Reader, trip-planner) |  |
| A-memo-correction | A | A3 | done | cursor | driver | Correct cover-memo maturity labels against the audit ledger and open i |  |
| A-work-side-bundle | A | A3 | done | cursor | driver | Work-side bundle: redaction pass, cover memo, safety grep |  |
| A-work-side-bundle-refresh | A | A3 | done | cursor | driver | Refresh the work-side bundle with the three late dossiers and re-run t |  |
| A-dossier-docx | A | A3 | done | cursor | codex | Word versions of all verified dossiers (venv + python-docx) |  |
| B1-citefix-B3-interop-architecture | B | B1 | done | cursor | driver | Fix unreachable citations in B3-interop-architecture.md |  |
| B1-citefix-B7-PROGRAM-PLAN-v3 | B | B1 | done | cursor | driver | Fix unreachable citations in B7-PROGRAM-PLAN-v3.md |  |
| B1-citefix-R1-legal-decomposition | B | B1 | done | cursor | driver | Fix unreachable citations in R1-legal-decomposition.md |  |
| B1-citefix-R2-consultant-report-diffing | B | B1 | done | gemini | driver | Fix unreachable citations in R2-consultant-report-diffing.md |  |
| B1-citefix-R3-manager-mosaic-synthesis | B | B1 | done | gemini | driver | Fix unreachable citations in R3-manager-mosaic-synthesis.md |  |
| B1-citefix-R4-document-access-substrate | B | B1 | done | cursor | driver | Fix unreachable citations in R4-document-access-substrate.md |  |
| B1-citefix-R5-output-substrate | B | B1 | done | codex | codex | Fix unreachable citations in R5-output-substrate.md |  |
| B1-citefix-R6-public-corpora-and-synthetic-data | B | B1 | done | cursor | driver | Fix unreachable citations in R6-public-corpora-and-synthetic-data.md |  |
| B1-citefix-R7-trip-planning-core | B | B1 | done | cursor | driver | Fix unreachable citations in R7-trip-planning-core.md |  |
| R4-document-access | B | B1 | done | codex | driver | Brief R4: Backstop/MCP/SharePoint mirror substrate (adversarial) |  |
| R5-output-substrate | B | B1 | done | cursor | driver | Brief R5: robust no-install output surfaces |  |
| R1-legal-decomposition | B | B1 | done | codex | driver | Brief R1: legal fund-document decomposition and lineage |  |
| R2-consultant-report-diffing | B | B1 | done | codex | driver | Brief R2: consultant-report and periodic-communication diffing |  |
| R3-manager-mosaic | B | B1 | done | codex | driver | Brief R3: manager mosaic synthesis, discrepancy and thesis monitoring |  |
| R6-public-corpora | B | B1 | done | cursor | driver | Brief R6: public and synthetic corpora |  |
| R7-trip-planning-core | B | B1 | done | codex | driver | Brief R7: trip-planning core (transport, lodging, constraints) |  |
| B2-gap-analysis | B | B2 | done | codex | driver | Gap analysis and disposition of all candidates |  |
| B3-interop-architecture | B | B3 | done | codex | driver | Interoperability architecture, anchored on the work tools’ real field  |  |
| B4-issue-drafting | B | B4 | done | cursor | driver | Draft AGENT_ISSUE_FORMAT issue bodies from decisions |  |
| B5-work-env-issue-wave | B | B5 | done | cursor | driver | File the second wave of issues from the work-environment answers |  |
| B6-file-drafted-issues | B | B6 | done | cursor | driver | Verify, correct and file the B4-drafted issue bodies |  |
| B7-program-plan-v3 | B | B7 | done | codex | driver | Consolidated program plan v3 plus the progress-artifact specification |  |
| B7-program-plan-v3-default | B | B7 | done | codex | driver | Consolidated program plan v3 plus the progress-artifact specification |  |
| C-skill-curriculum | C | C1 | done | codex | driver | Skill curriculum + tool-literacy loop design (LMS-connected) |  |
| D2-issue-body-repair | D | D | done | cursor | driver | Repair issue bodies citing scratchpad paths and unblock the paused aut |  |
| D3-unblock-sweep-2026-09-04T21 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-05T05 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-05T13 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-05T21 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-06T06 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-06T14 | D | D | done | cursor | codex | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-06T22 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-07T06 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-07T14 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-07T22 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-08T07 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-08T15 | D | D | done | cursor | codex | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-08T23 | D | D | done | cursor | codex | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-09T07 | D | D | done | cursor | codex | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-09T15 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-09T23 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-10T07 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-10T15 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-10T23 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-11T08 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-11T16 | D | D | done | cursor | claude | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-12T00 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-12T08 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-12T16 | D | D | done | cursor | codex | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-13T00 | D | D | done | cursor | codex | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-13T08 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-13T16 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-13T20 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-14T01 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-14T09 | D | D | done | cursor | codex | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-14T17 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-15T01 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-15T09 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-15T17 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-16T02 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-16T10 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-16T18 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-17T02 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-17T10 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-17T18 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-18T03 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-18T11 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-18T19 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-19T03 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-19T11 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-19T19 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-20T04 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-20T12 | D | D | done | cursor | codex | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-20T20 | D | D | done | cursor | codex | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-21T04 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-21T12 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-21T20 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-22T04 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-22T12 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-22T20 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-23T04 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-23T13 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-23T21 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-24T05 | D | D | done | cursor | codex | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-24T13 | D | D | done | cursor | codex | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-24T21 | D | D | done | cursor | codex | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-25T05 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-25T13 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-25T21 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-26T05 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-26T13 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-26T21 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-27T06 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-27T14 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-27T22 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-28T06 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-28T14 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-28T22 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-29T06 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-29T14 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-29T23 | D | D | done | cursor | claude | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-30T07 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-30T15 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-09-30T23 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-01T07 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-01T15 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-01T23 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-02T08 | D | D | done | cursor | codex | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-02T16 | D | D | done | cursor | codex | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-03T00 | D | D | done | codex | codex | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-03T08 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-03T16 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-04T00 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-04T08 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-04T16 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-05T00 | D | D | done | codex |  | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-11T22 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-17T02 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-17T10 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-17T18 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-18T03 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-18T11 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-18T19 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-19T03 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-19T11 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-19T19 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-20T03 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-20T11 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-20T19 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-21T04 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-21T12 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-21T20 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-22T04 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-22T12 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-22T20 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-23T04 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-23T12 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-23T21 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-24T05 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-24T20 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-25T04 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-25T12 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-25T20 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-26T04 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-26T12 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-26T20 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-27T04 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-27T13 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-27T21 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-28T05 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-28T13 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-28T21 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-29T05 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-29T14 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-29T22 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-30T06 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-30T14 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-30T22 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-31T06 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-31T14 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-10-31T22 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-01T06 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-01T15 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-01T23 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-02T07 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-02T15 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-02T23 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-03T07 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-03T15 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-03T23 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-04T08 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-04T16 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-05T00 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-05T08 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-05T16 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-06T00 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-06T09 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-06T17 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-07T01 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-07T09 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-07T17 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-08T01 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-08T10 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-08T18 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-09T02 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-09T10 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-09T18 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-10T02 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-10T10 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-10T18 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-11T02 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-11T10 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-11T19 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-12T03 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-12T11 | D | D | failed | codex |  | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-12T19 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-13T03 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-13T11 | D | D | failed | cursor |  | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-13T19 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-14T03 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-14T12 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-14T20 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-15T04 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-15T12 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-15T20 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-16T04 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-16T12 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-16T20 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-17T04 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-17T12 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-17T20 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-18T04 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-18T12 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-18T20 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-19T05 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-19T13 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-19T21 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-20T05 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-20T13 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-20T21 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-21T05 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-21T13 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-21T21 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-22T05 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-22T13 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-22T22 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-23T06 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-23T14 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-23T22 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-24T06 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-24T14 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-24T22 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-25T06 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-25T15 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-25T23 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-26T07 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-26T15 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-26T23 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-27T07 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-27T15 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-27T23 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-28T07 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-28T16 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-29T00 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-29T08 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-29T16 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-30T00 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-30T08 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-11-30T16 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-01T00 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-01T09 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-01T17 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-02T01 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-02T09 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-02T17 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-03T01 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-03T09 | D | D | failed | codex |  | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-03T17 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-04T02 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-04T10 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-04T18 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-05T02 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-05T10 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-05T18 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-06T02 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-06T11 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-06T19 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-07T03 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-07T11 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-07T19 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-08T03 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-08T11 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-08T19 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-09T04 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-09T12 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-09T20 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-10T04 | D | D | failed | cursor |  | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-10T12 | D | D | failed | cursor |  | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-10T20 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-11T21 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-12T05 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-12T13 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-12T22 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-13T06 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-13T14 | D | D | failed | codex |  | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-13T22 | D | D | failed | codex |  | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-14T06 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-14T14 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-14T22 | D | D | failed | codex |  | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-15T06 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-15T14 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-15T23 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-16T07 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-16T15 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-16T23 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-17T07 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-17T15 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-18T00 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-18T08 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-18T16 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-19T00 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-19T08 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-19T16 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-20T00 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-20T08 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-20T16 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-21T01 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-21T09 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-21T17 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-22T01 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-22T09 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-22T17 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-23T02 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-23T10 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-23T18 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-24T02 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-24T10 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-24T18 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-25T02 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-25T11 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-25T19 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-26T03 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-26T11 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-26T19 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-27T03 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-27T12 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-27T20 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-28T04 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-28T12 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-28T20 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-29T05 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-29T13 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-29T21 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-30T05 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-30T13 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-30T21 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-31T05 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-31T13 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2026-12-31T22 | D | D | done | cursor | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2027-01-01T16 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2027-01-02T00 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2027-01-02T08 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-2027-01-02T16 | D | D | done | codex | driver | Unblock sweep: frozen issues, stalled agent PRs, red default branches |  |
| D3-unblock-sweep-pass2-20260913T2023 | D | D | done | cursor | driver | Unblock sweep pass 2: the seven repos the budgeted first pass deferred |  |
| D-audit-Counter_Risk--2026-09-07T04-47-32Z | D | D | done | codex | driver | Audit stranske/Counter_Risk and file issues (supply 2 <= 2) |  |
| D-audit-Counter_Risk--2026-09-08T17-11-36Z | D | D | done | codex | codex | Audit stranske/Counter_Risk and file issues (supply 1 <= 2) |  |
| D-audit-Counter_Risk--2026-09-09T05-14-45Z | D | D | done | codex | driver | Audit stranske/Counter_Risk and file issues (supply 1 <= 2) |  |
| D-audit-Counter_Risk--2026-09-09T17-29-35Z | D | D | done | codex | driver | Audit stranske/Counter_Risk and file issues (supply 2 <= 2) |  |
| D-audit-Counter_Risk--2026-09-10T17-45-12Z | D | D | done | codex | driver | Audit stranske/Counter_Risk and file issues (supply 1 <= 2) |  |
| D-audit-Counter_Risk--2026-09-13T18-41-41Z | D | D | done | codex | codex | Audit stranske/Counter_Risk and file issues (supply 1 <= 2) |  |
| D-audit-Counter_Risk--2026-09-14T06-49-49Z | D | D | superseded | codex |  | Audit stranske/Counter_Risk and file issues (supply 1 <= 2) |  |
| D-audit-Counter_Risk--2026-09-20T20-25-21Z | D | D | done | cursor | driver | Audit stranske/Counter_Risk and file issues (supply 2 <= 2) |  |
| D-audit-Counter_Risk--2026-09-21T20-41-04Z | D | D | done | cursor | driver | Audit stranske/Counter_Risk and file issues (supply 2 <= 3) |  |
| D-audit-Counter_Risk--2026-09-23T09-11-16Z | D | D | done | cursor | codex | Audit stranske/Counter_Risk and file issues (scorecard 2026-09-21 has  | 4W/1P/0B/0F of 7 |
| D-audit-Counter_Risk--2026-09-23T22-11-15Z | D | D | done | cursor |  | Audit stranske/Counter_Risk and file issues (scorecard 2026-09-23 has  |  |
| D-audit-Counter_Risk--2026-10-24T04-03-28Z | D | D | done | cursor | driver | Audit stranske/Counter_Risk and file issues (scorecard 2026-09-23 is 3 | 4W/1P/0B/0F of 7 |
| D-audit-Counter_Risk--2026-10-24T20-01-19Z | D | D | done | codex | driver | Audit stranske/Counter_Risk and file issues (scorecard 2026-10-24: cov | 2W/2P/0B/0F of 5 |
| D-audit-Counter_Risk--2026-10-25T08-11-10Z | D | D | done | cursor | driver | Audit stranske/Counter_Risk and file issues (scorecard 2026-10-24: cov | 4W/2P/0B/0F of 7 |
| D-audit-Counter_Risk--2026-11-25T04-28-16Z | D | D | done | cursor | driver | Audit stranske/Counter_Risk and file issues (scorecard 2026-10-25 is 3 | 6W/1P/0B/0F of 8 |
| D-audit-Counter_Risk--2026-11-25T16-43-03Z | D | D | done | cursor | driver | Audit stranske/Counter_Risk and file issues (scorecard 2026-11-25: cov | 6W/1P/0B/0F of 8 |
| D-audit-Counter_Risk--2026-11-26T04-50-05Z | D | D | done | cursor | driver | Audit stranske/Counter_Risk and file issues (scorecard 2026-11-25: cov | 6W/1P/0B/0F of 8 |
| D-audit-Counter_Risk--2026-12-27T02-08-52Z | D | D | done | cursor | driver | Audit stranske/Counter_Risk and file issues (scorecard 2026-11-26 is 3 | 6W/1P/0B/0F of 8 |
| D-audit-Counter_Risk--2026-12-27T14-14-24Z | D | D | done | cursor | driver | Audit stranske/Counter_Risk and file issues (scorecard 2026-11-26 is 3 | 6W/1P/0B/0F of 8 |
| D-audit-Counter_Risk--2026-12-28T02-23-16Z | D | D | done | cursor | driver | Audit stranske/Counter_Risk and file issues (scorecard 2026-12-27: cov | 6W/1P/0B/0F of 8 |
| D-audit-Counter_Risk--2026-12-28T14-33-32Z | D | D | done | cursor | driver | Audit stranske/Counter_Risk and file issues (scorecard 2026-12-28: cov | 6W/1P/0B/0F of 8 |
| D-audit-Counter_Risk--2026-12-29T02-35-34Z | D | D | done | cursor | driver | Audit stranske/Counter_Risk and file issues (scorecard 2026-12-28: cov | 6W/1P/0B/0F of 8 |
| D-audit-Counter_Risk--2026-12-29T14-44-22Z | D | D | done | cursor | driver | Audit stranske/Counter_Risk and file issues (scorecard 2026-12-28: cov | 6W/1P/0B/0F of 8 |
| D-audit-Counter_Risk--2026-12-30T02-53-13Z | D | D | done | cursor | driver | Audit stranske/Counter_Risk and file issues (scorecard 2026-12-28: cov | 6W/2P/0B/0F of 8 |
| D-audit-Deliverable-Render--2026-09-20T08-24-39Z | D | D | superseded | codex |  | Audit stranske/Deliverable-Render and file issues (supply 1 <= 2) |  |
| D-audit-Deliverable-Render--2026-09-20T20-25-18Z | D | D | done | cursor | driver | Audit stranske/Deliverable-Render and file issues (supply 1 <= 2) |  |
| D-audit-Deliverable-Render--2026-09-21T08-38-08Z | D | D | done | cursor | driver | Audit stranske/Deliverable-Render and file issues (supply 2 <= 2) |  |
| D-audit-Deliverable-Render--2026-09-21T20-41-01Z | D | D | done | cursor | driver | Audit stranske/Deliverable-Render and file issues (supply 1 <= 2) |  |
| D-audit-Deliverable-Render--2026-09-22T20-42-40Z | D | D | done | cursor | driver | Audit stranske/Deliverable-Render and file issues (supply 2 <= 2) |  |
| D-audit-Deliverable-Render--2026-09-23T09-11-14Z | D | D | done | cursor | driver | Audit stranske/Deliverable-Render and file issues (scorecard 2026-09-2 | 7W/0P/0B/0F of 7 |
| D-audit-Deliverable-Render--2026-09-23T22-11-12Z | D | D | done | cursor | driver | Audit stranske/Deliverable-Render and file issues (scorecard 2026-09-2 | 7W/0P/0B/0F of 7 |
| D-audit-Deliverable-Render--2026-09-24T01-13-07Z | D | D | done | cursor | driver | Audit stranske/Deliverable-Render and file issues (scorecard 2026-09-2 | 7W/0P/0B/0F of 7 |
| D-audit-Deliverable-Render--2026-10-25T08-11-07Z | D | D | done | codex | driver | Audit stranske/Deliverable-Render and file issues (scorecard 2026-09-2 | 7W/0P/0B/0F of 7 |
| D-audit-Deliverable-Render--2026-10-25T20-34-21Z | D | D | done | codex | driver | Audit stranske/Deliverable-Render and file issues (scorecard 2026-09-2 | 7W/0P/0B/0F of 7 |
| D-audit-Deliverable-Render--2026-11-25T04-28-12Z | D | D | done | cursor | driver | Audit stranske/Deliverable-Render and file issues (scorecard 2026-10-2 | 7W/0P/0B/0F of 7 |
| D-audit-Deliverable-Render--2026-12-26T01-53-31Z | D | D | done | cursor | driver | Audit stranske/Deliverable-Render and file issues (scorecard 2026-11-2 | 8W/0P/0B/0F of 8 |
| D-audit-Doc-Lineage--2026-09-19T20-12-10Z | D | D | done | codex | codex | Audit stranske/Doc-Lineage and file issues (supply 2 <= 2) |  |
| D-audit-Doc-Lineage--2026-09-23T09-11-20Z | D | D | done | cursor | driver | Audit stranske/Doc-Lineage and file issues (scorecard 2026-09-20 has n | 4W/1P/0B/0F of 5 |
| D-audit-Doc-Lineage--2026-09-23T22-11-18Z | D | D | done | cursor | driver | Audit stranske/Doc-Lineage and file issues (scorecard 2026-09-23 has n | 4W/1P/0B/0F of 5 |
| D-audit-Doc-Lineage--2026-09-24T01-13-13Z | D | D | done | cursor | driver | Audit stranske/Doc-Lineage and file issues (scorecard 2026-09-23 has n | 4W/1P/0B/0F of 5 |
| D-audit-Doc-Lineage--2026-10-25T08-11-13Z | D | D | done | codex | driver | Audit stranske/Doc-Lineage and file issues (scorecard 2026-09-24 is 31 | 6W/2P/0B/0F of 8 |
| D-audit-Doc-Lineage--2026-10-25T20-34-28Z | D | D | done | codex | driver | Audit stranske/Doc-Lineage and file issues (scorecard 2026-09-24 is 31 | 6W/2P/0B/0F of 8 |
| D-audit-Doc-Lineage--2026-11-25T04-28-19Z | D | D | done | cursor | driver | Audit stranske/Doc-Lineage and file issues (scorecard 2026-10-25 is 31 | 6W/2P/0B/0F of 8 |
| D-audit-Doc-Lineage--2026-12-26T01-53-38Z | D | D | done | cursor | driver | Audit stranske/Doc-Lineage and file issues (scorecard 2026-11-25 is 31 | 7W/3P/0B/0F of 10 |
| D-audit-Fine-Art-Archive--2026-09-05T04-00-31Z | D | D | done | codex | codex | Audit stranske/Fine-Art-Archive and file issues (supply 1 <= 2) |  |
| D-audit-Fine-Art-Archive--2026-09-06T04-25-53Z | D | D | done | codex | driver | Audit stranske/Fine-Art-Archive and file issues (supply 1 <= 3) |  |
| D-audit-Fine-Art-Archive--2026-09-23T09-11-19Z | D | D | done | cursor |  | Audit stranske/Fine-Art-Archive and file issues (scorecard 2026-09-20  |  |
| D-audit-Fine-Art-Archive--2026-09-23T22-11-18Z | D | D | done | cursor | claude | Audit stranske/Fine-Art-Archive and file issues (scorecard 2026-09-23  | 4W/1P/0B/0F of 5 |
| D-audit-Fine-Art-Archive--2026-10-24T04-03-31Z | D | D | failed | cursor |  | Audit stranske/Fine-Art-Archive and file issues (scorecard 2026-09-23  |  |
| D-audit-Fine-Art-Archive--2026-10-24T20-01-22Z | D | D | done | codex | driver | Audit stranske/Fine-Art-Archive and file issues (scorecard 2026-10-24: | 5W/0P/0B/0F of 5 |
| D-audit-Fine-Art-Archive--2026-10-25T08-11-13Z | D | D | done | codex | driver | Audit stranske/Fine-Art-Archive and file issues (scorecard 2026-10-24: | 5W/0P/0B/0F of 5 |
| D-audit-Fine-Art-Archive--2026-10-25T20-34-28Z | D | D | done | cursor | driver | Audit stranske/Fine-Art-Archive and file issues (scorecard 2026-10-24: | 5W/0P/0B/0F of 5 |
| D-audit-Fine-Art-Archive--2026-11-25T04-28-18Z | D | D | done | cursor | driver | Audit stranske/Fine-Art-Archive and file issues (scorecard 2026-10-25  | 5W/0P/0B/0F of 5 |
| D-audit-Fine-Art-Archive--2026-12-26T01-53-37Z | D | D | done | cursor | driver | Audit stranske/Fine-Art-Archive and file issues (scorecard 2026-11-25  | 9W/0P/0B/0F of 9 |
| D-audit-Inv-Man-Intake--2026-09-23T09-11-17Z | D | D | done | cursor | claude | Audit stranske/Inv-Man-Intake and file issues (scorecard 2026-09-20 ha | 5W/2P/0B/0F of 7 |
| D-audit-Inv-Man-Intake--2026-09-23T22-11-16Z | D | D | done | cursor | codex | Audit stranske/Inv-Man-Intake and file issues (scorecard 2026-09-23 ha | 5W/2P/0B/0F of 7 |
| D-audit-Inv-Man-Intake--2026-09-24T01-13-11Z | D | D | done | cursor | driver | Audit stranske/Inv-Man-Intake and file issues (scorecard 2026-09-23 ha | 5W/2P/0B/0F of 7 |
| D-audit-Inv-Man-Intake--2026-10-02T10-11-05Z | D | D | done | codex | codex | Audit stranske/Inv-Man-Intake and file issues (scorecard 2026-09-24: c | 5W/2P/0B/0F of 7 |
| D-audit-Inv-Man-Intake--2026-11-02T10-02-44Z | D | D | done | cursor | driver | Audit stranske/Inv-Man-Intake and file issues (scorecard 2026-10-02 is | 5W/2P/0B/0F of 7 |
| D-audit-Inv-Man-Intake--2026-12-03T06-33-19Z | D | D | done | cursor | driver | Audit stranske/Inv-Man-Intake and file issues (scorecard 2026-11-02 is | 5W/2P/0B/0F of 7 |
| D-audit-Manager-Database--2026-09-10T17-45-13Z | D | D | done | codex | driver | Audit stranske/Manager-Database and file issues (supply 0 <= 2) |  |
| D-audit-Manager-Database--2026-09-14T06-49-50Z | D | D | done | codex | codex | Audit stranske/Manager-Database and file issues (supply 2 <= 2) |  |
| D-audit-Manager-Database--2026-09-14T19-00-22Z | D | D | done | codex | codex | Audit stranske/Manager-Database and file issues (supply 2 <= 2) |  |
| D-audit-Manager-Database--2026-09-20T20-25-22Z | D | D | done | cursor | driver | Audit stranske/Manager-Database and file issues (supply 1 <= 2) |  |
| D-audit-Manager-Database--2026-09-21T20-41-04Z | D | D | done | cursor | codex | Audit stranske/Manager-Database and file issues (supply 1 <= 2) |  |
| D-audit-Manager-Database--2026-09-22T08-41-14Z | D | D | done | cursor | codex | Audit stranske/Manager-Database and file issues (supply 1 <= 2) |  |
| D-audit-Manager-Database--2026-09-22T20-42-44Z | D | D | done | cursor | codex | Audit stranske/Manager-Database and file issues (supply 1 <= 2) |  |
| D-audit-Manager-Database--2026-09-23T09-11-17Z | D | D | done | cursor | codex | Audit stranske/Manager-Database and file issues (scorecard 2026-09-22  | 8W/0P/0B/0F of 8 |
| D-audit-Manager-Database--2026-10-24T04-03-28Z | D | D | done | cursor | driver | Audit stranske/Manager-Database and file issues (scorecard 2026-09-23  | 8W/0P/0B/0F of 8 |
| D-audit-Manager-Database--2026-10-24T20-01-20Z | D | D | done | codex | driver | Audit stranske/Manager-Database and file issues (scorecard 2026-10-24: | 8W/0P/0B/0F of 8 |
| D-audit-Manager-Database--2026-10-25T08-11-11Z | D | D | done | cursor | driver | Audit stranske/Manager-Database and file issues (scorecard 2026-10-24: | 8W/0P/0B/0F of 8 |
| D-audit-Manager-Database--2026-11-25T04-28-16Z | D | D | done | cursor | driver | Audit stranske/Manager-Database and file issues (scorecard 2026-10-25  | 8W/0P/0B/0F of 8 |
| D-audit-Manager-Database--2026-12-26T01-53-35Z | D | D | done | cursor | driver | Audit stranske/Manager-Database and file issues (scorecard 2026-11-25  | 7W/1P/0B/0F of 8 |
| D-audit-Manager-Mosaic--2026-09-05T04-00-25Z | D | D | done | codex | driver | Audit stranske/Manager-Mosaic and file issues (supply 2 <= 2) |  |
| D-audit-Manager-Mosaic--2026-09-19T20-12-04Z | D | D | done | codex | codex | Audit stranske/Manager-Mosaic and file issues (supply 3 <= 3) |  |
| D-audit-Manager-Mosaic--2026-09-23T09-11-14Z | D | D | done | cursor | driver | Audit stranske/Manager-Mosaic and file issues (scorecard 2026-09-20 ha | 5W/1P/0B/0F of 6 |
| D-audit-Manager-Mosaic--2026-09-23T22-11-13Z | D | D | done | cursor | driver | Audit stranske/Manager-Mosaic and file issues (scorecard 2026-09-23 ha | 6W/0P/0B/0F of 6 |
| D-audit-Manager-Mosaic--2026-10-24T04-03-25Z | D | D | done | cursor | driver | Audit stranske/Manager-Mosaic and file issues (scorecard 2026-09-23 is | 7W/0P/0B/0F of 7 |
| D-audit-Manager-Mosaic--2026-10-24T20-01-15Z | D | D | done | cursor | driver | Audit stranske/Manager-Mosaic and file issues (scorecard 2026-10-24: c | 7W/0P/0B/0F of 7 |
| D-audit-Manager-Mosaic--2026-11-24T04-25-42Z | D | D | done | cursor | driver | Audit stranske/Manager-Mosaic and file issues (scorecard 2026-10-24 is | 7W/0P/0B/0F of 7 |
| D-audit-Manager-Mosaic--2026-12-25T01-46-24Z | D | D | done | cursor | driver | Audit stranske/Manager-Mosaic and file issues (scorecard 2026-11-24 is | 8W/0P/0B/0F of 9 |
| D-audit-Manager-Mosaic--2026-12-25T13-50-08Z | D | D | done | cursor | driver | Audit stranske/Manager-Mosaic and file issues (scorecard 2026-12-25: c | 9W/0P/0B/0F of 9 |
| D-audit-Pension-Data--2026-09-23T09-11-18Z | D | D | done | cursor | codex | Audit stranske/Pension-Data and file issues (scorecard 2026-09-20 has  | 2W/1P/0B/0F of 3 |
| D-audit-Pension-Data--2026-09-23T22-11-16Z | D | D | done | cursor | codex | Audit stranske/Pension-Data and file issues (scorecard 2026-09-23 has  | 3W/0P/0B/0F of 3 |
| D-audit-Pension-Data--2026-10-24T04-03-29Z | D | D | done | codex | driver | Audit stranske/Pension-Data and file issues (scorecard 2026-09-23 is 3 | 3W/0P/0B/0F of 3 |
| D-audit-Pension-Data--2026-11-24T04-25-45Z | D | D | done | cursor | driver | Audit stranske/Pension-Data and file issues (scorecard 2026-10-24 is 3 | 3W/0P/0B/0F of 3 |
| D-audit-Pension-Data--2026-12-25T01-46-29Z | D | D | done | cursor | driver | Audit stranske/Pension-Data and file issues (scorecard 2026-11-24 is 3 | 3W/0P/0B/0F of 3 |
| D-audit-Pension-Data--2026-12-25T13-50-13Z | D | D | done | cursor | driver | Audit stranske/Pension-Data and file issues (scorecard 2026-11-24 is 3 | 3W/0P/0B/0F of 3 |
| D-audit-Pension-Data--2026-12-26T01-53-36Z | D | D | done | cursor | driver | Audit stranske/Pension-Data and file issues (scorecard 2026-11-24 is 3 | 3W/0P/0B/0F of 3 |
| D-audit-Portable-Alpha-Extension-Model--2026-09-07T04-47-31Z | D | D | done | codex | codex | Audit stranske/Portable-Alpha-Extension-Model and file issues (supply  |  |
| D-audit-Portable-Alpha-Extension-Model--2026-09-07T17-01-44Z | D | D | done | codex | driver | Audit stranske/Portable-Alpha-Extension-Model and file issues (supply  |  |
| D-audit-Portable-Alpha-Extension-Model--2026-09-23T09-11-16Z | D | D | done | cursor | driver | Audit stranske/Portable-Alpha-Extension-Model and file issues (scoreca | 2W/1P/0B/0F of 6 |
| D-audit-Portable-Alpha-Extension-Model--2026-09-23T22-11-14Z | D | D | done | cursor | codex | Audit stranske/Portable-Alpha-Extension-Model and file issues (scoreca | 2W/1P/0B/0F of 6 |
| D-audit-Portable-Alpha-Extension-Model--2026-10-24T04-03-27Z | D | D | done | cursor | driver | Audit stranske/Portable-Alpha-Extension-Model and file issues (scoreca | 2W/4P/0B/0F of 6 |
| D-audit-Portable-Alpha-Extension-Model--2026-11-24T04-25-43Z | D | D | done | cursor | driver | Audit stranske/Portable-Alpha-Extension-Model and file issues (scoreca | 2W/4P/0B/0F of 6 |
| D-audit-Portable-Alpha-Extension-Model--2026-12-25T01-46-27Z | D | D | done | cursor | driver | Audit stranske/Portable-Alpha-Extension-Model and file issues (scoreca | 2W/4P/0B/0F of 6 |
| D-audit-Portable-Alpha-Extension-Model--2026-12-25T13-50-11Z | D | D | done | cursor | driver | Audit stranske/Portable-Alpha-Extension-Model and file issues (scoreca | 2W/4P/0B/0F of 6 |
| D-audit-Portable-Alpha-Extension-Model--2026-12-26T01-53-34Z | D | D | done | cursor | driver | Audit stranske/Portable-Alpha-Extension-Model and file issues (scoreca | 2W/4P/0B/0F of 6 |
| D-audit-Portable-Alpha-Extension-Model--2026-12-26T14-00-42Z | D | D | done | cursor | driver | Audit stranske/Portable-Alpha-Extension-Model and file issues (scoreca | 2W/4P/0B/0F of 6 |
| D-audit-Ready--2026-09-07T04-47-33Z | D | D | done | codex | driver | Audit stranske/Ready and file issues (supply 1 <= 2) |  |
| D-audit-Travel-Plan-Permission--2026-09-05T16-11-36Z | D | D | done | codex | codex | Audit stranske/Travel-Plan-Permission and file issues (supply 3 <= 3) |  |
| D-audit-Travel-Plan-Permission--2026-09-06T04-25-49Z | D | D | done | codex | driver | Audit stranske/Travel-Plan-Permission and file issues (supply 1 <= 2) |  |
| D-audit-Travel-Plan-Permission--2026-09-06T16-33-27Z | D | D | done | codex | driver | Audit stranske/Travel-Plan-Permission and file issues (supply 2 <= 2) |  |
| D-audit-Travel-Plan-Permission--2026-09-07T04-47-30Z | D | D | done | codex | codex | Audit stranske/Travel-Plan-Permission and file issues (supply 2 <= 3) |  |
| D-audit-Travel-Plan-Permission--2026-09-07T17-01-43Z | D | D | done | codex | claude | Audit stranske/Travel-Plan-Permission and file issues (supply 1 <= 2) |  |
| D-audit-Travel-Plan-Permission--2026-09-23T09-11-15Z | D | D | done | cursor | codex | Audit stranske/Travel-Plan-Permission and file issues (no scorecard) | 6W/1P/0B/0F of 7 |
| D-audit-Travel-Plan-Permission--2026-09-23T22-11-14Z | D | D | done | cursor | driver | Audit stranske/Travel-Plan-Permission and file issues (scorecard 2026- | 6W/1P/0B/0F of 7 |
| D-audit-Travel-Plan-Permission--2026-10-02T10-11-03Z | D | D | superseded | codex |  | Audit stranske/Travel-Plan-Permission and file issues (scorecard 2026- |  |
| D-audit-Travel-Plan-Permission--2026-10-02T22-12-13Z | D | D | done | codex | codex | Audit stranske/Travel-Plan-Permission and file issues (scorecard 2026- | 7W/1P/0B/0F of 8 |
| D-audit-Travel-Plan-Permission--2026-11-02T10-02-42Z | D | D | done | cursor | driver | Audit stranske/Travel-Plan-Permission and file issues (scorecard 2026- | 7W/1P/0B/0F of 8 |
| D-audit-Travel-Plan-Permission--2026-11-02T22-17-34Z | D | D | done | codex | driver | Audit stranske/Travel-Plan-Permission and file issues (scorecard 2026- | 5W/1P/0B/0F of 8 |
| D-audit-Travel-Plan-Permission--2026-11-03T10-30-10Z | D | D | done | codex | driver | Audit stranske/Travel-Plan-Permission and file issues (scorecard 2026- | 8W/1P/0B/0F of 9 |
| D-audit-Travel-Plan-Permission--2026-11-03T22-44-46Z | D | D | done | codex | driver | Audit stranske/Travel-Plan-Permission and file issues (scorecard 2026- | 8W/1P/0B/0F of 9 |
| D-audit-Travel-Plan-Permission--2026-11-04T10-55-57Z | D | D | done | cursor | driver | Audit stranske/Travel-Plan-Permission and file issues (scorecard 2026- | 8W/1P/0B/0F of 9 |
| D-audit-Travel-Plan-Permission--2026-12-05T07-28-59Z | D | D | failed | codex |  | Audit stranske/Travel-Plan-Permission and file issues (scorecard 2026- |  |
| D-audit-Travel-Plan-Permission--2026-12-05T19-34-56Z | D | D | done | cursor | driver | Audit stranske/Travel-Plan-Permission and file issues (scorecard 2026- | 9W/0P/0B/0F of 9 |
| D-audit-Trend_Model_Project--2026-09-19T08-08-54Z | D | D | done | codex | codex | Audit stranske/Trend_Model_Project and file issues (supply 2 <= 3) |  |
| D-audit-Trend_Model_Project--2026-09-19T20-12-05Z | D | D | superseded | codex |  | Audit stranske/Trend_Model_Project and file issues (supply 0 <= 2) |  |
| D-audit-Trend_Model_Project--2026-09-23T09-11-16Z | D | D | done | cursor | driver | Audit stranske/Trend_Model_Project and file issues (scorecard 2026-09- | 1W/2P/1B/0F of 4 |
| D-audit-Trend_Model_Project--2026-09-23T22-11-14Z | D | D | done | cursor | codex | Audit stranske/Trend_Model_Project and file issues (scorecard 2026-09- | 3W/1P/0B/0F of 4 |
| D-audit-Trend_Model_Project--2026-10-25T08-11-09Z | D | D | done | cursor | driver | Audit stranske/Trend_Model_Project and file issues (scorecard 2026-09- | 3W/1P/0B/0F of 4 |
| D-audit-Trend_Model_Project--2026-11-25T04-28-15Z | D | D | done | cursor | driver | Audit stranske/Trend_Model_Project and file issues (scorecard 2026-10- | 4W/0P/0B/0F of 4 |
| D-audit-Trend_Model_Project--2026-11-25T16-43-02Z | D | D | done | cursor | driver | Audit stranske/Trend_Model_Project and file issues (scorecard 2026-10- | 4W/0P/0B/0F of 4 |
| D-audit-Trend_Model_Project--2026-12-26T01-53-34Z | D | D | done | cursor | driver | Audit stranske/Trend_Model_Project and file issues (scorecard 2026-11- | 4W/0P/0B/0F of 4 |
| D-audit-Workflows--2026-09-23T09-11-15Z | D | D | done | codex | codex | Audit stranske/Workflows and file issues (scorecard 2026-09-20 has no  | 4W/0P/1B/0F of 7 |
| D-audit-Workflows--2026-09-23T22-11-13Z | D | D | done | cursor |  | Audit stranske/Workflows and file issues (scorecard 2026-09-23 has no  |  |
| D-audit-Workflows--2026-09-24T11-10-38Z | D | D | done | cursor | codex | Audit stranske/Workflows and file issues (scorecard 2026-09-24: 1 brok | 4W/0P/1B/0F of 7 |
| D-audit-Workflows--2026-09-24T23-11-20Z | D | D | done | cursor | codex | Audit stranske/Workflows and file issues (scorecard 2026-09-24: 1 brok | 4W/0P/1B/0F of 7 |
| D-audit-Workflows--2026-09-26T17-11-07Z | D | D | done | cursor | driver | Audit stranske/Workflows and file issues (scorecard 2026-09-24: 1 brok | 4W/0P/1B/0F of 7 |
| D-audit-Workflows--2026-09-27T05-11-48Z | D | D | done | cursor |  | Audit stranske/Workflows and file issues (scorecard 2026-09-26: 1 brok |  |
| D-audit-Workflows--2026-10-02T10-11-02Z | D | D | done | codex | claude | Audit stranske/Workflows and file issues (scorecard 2026-09-27: covera | 5W/0P/0B/0F of 7 |
| D-audit-Workflows--2026-11-02T10-02-41Z | D | D | done | cursor | driver | Audit stranske/Workflows and file issues (scorecard 2026-10-02 is 31d  | 5W/0P/0B/0F of 7 |
| D-audit-Workflows--2026-11-02T22-17-34Z | D | D | done | codex | driver | Audit stranske/Workflows and file issues (scorecard 2026-11-02: covera | 5W/0P/0B/0F of 7 |
| D-audit-Workflows--2026-11-03T10-30-09Z | D | D | done | cursor | driver | Audit stranske/Workflows and file issues (scorecard 2026-11-02: covera | 7W/0P/0B/0F of 7 |
| D-audit-Workflows--2026-12-04T06-48-01Z | D | D | done | cursor | driver | Audit stranske/Workflows and file issues (scorecard 2026-11-03 is 31d  | 7W/0P/0B/0F of 7 |
| D-audit-Workflows--2026-12-24T01-30-12Z | D | D | done | cursor | driver | Audit stranske/Workflows and file issues (scorecard 2026-12-23: covera | 5W/8P/0B/0F of 13 |
| D-audit-Workflows--2026-12-28T02-23-14Z | D | D | done | cursor | driver | Audit stranske/Workflows and file issues (scorecard 2026-12-27: 2 brok | 4W/13P/2B/0F of 20 |
| D-audit-Workflows--2026-12-28T14-33-29Z | D | D | done | cursor | driver | Audit stranske/Workflows and file issues (scorecard 2026-12-27: 1 brok | 6W/12P/1B/0F of 20 |
| D-audit-Workflows--2026-12-29T02-35-32Z | D | D | done | cursor | driver | Audit stranske/Workflows and file issues (scorecard 2026-12-27: 1 brok | 4W/6P/1B/0F of 11 |
| D-audit-Workflows--2026-12-29T14-44-20Z | D | D | done | cursor | driver | Audit stranske/Workflows and file issues (scorecard 2026-12-27: 1 brok | 4W/7P/0B/0F of 11 |
| D-audit-Workflows--2026-12-30T02-53-11Z | D | D | done | cursor | driver | Audit stranske/Workflows and file issues (scorecard 2026-12-27: 1 brok | 5W/13P/1B/0F of 20 |
| D-audit-Workflows--2026-12-30T15-04-06Z | D | D | done | cursor | driver | Audit stranske/Workflows and file issues (scorecard 2026-12-27: 1 brok | 5W/13P/1B/0F of 20 |
| D-audit-Workflows--2026-12-31T03-07-10Z | D | D | done | cursor | driver | Audit stranske/Workflows and file issues (scorecard 2026-12-27: 1 brok | 4W/15P/0B/0F of 20 |
| D-audit-Workflows--2026-12-31T15-13-27Z | D | D | done | cursor | driver | Audit stranske/Workflows and file issues (scorecard 2026-12-27: 1 brok | 5W/13P/1B/0F of 20 |
| D-audit-Workflows--2027-01-01T16-11-32Z | D | D | queued | codex |  | Audit stranske/Workflows and file issues (scorecard 2026-12-31: 1 brok |  |
| D-audit-learning-management-system--2026-09-05T04-00-30Z | D | D | done | codex | driver | Audit stranske/learning-management-system and file issues (supply 2 <= |  |
| D-audit-learning-management-system--2026-09-06T16-33-31Z | D | D | done | codex | driver | Audit stranske/learning-management-system and file issues (supply 1 <= |  |
| D-audit-learning-management-system--2026-09-08T05-06-08Z | D | D | done | codex | codex | Audit stranske/learning-management-system and file issues (supply 1 <= |  |
| D-audit-learning-management-system--2026-09-09T05-14-48Z | D | D | done | codex | driver | Audit stranske/learning-management-system and file issues (supply 1 <= |  |
| D-audit-learning-management-system--2026-09-10T05-35-47Z | D | D | done | codex | driver | Audit stranske/learning-management-system and file issues (supply 1 <= |  |
| D-audit-learning-management-system--2026-09-10T17-45-16Z | D | D | done | codex | driver | Audit stranske/learning-management-system and file issues (supply 2 <= |  |
| D-audit-learning-management-system--2026-09-20T08-24-44Z | D | D | done | codex | claude | Audit stranske/learning-management-system and file issues (supply 2 <= |  |
| D-audit-learning-management-system--2026-09-22T20-42-45Z | D | D | done | cursor | driver | Audit stranske/learning-management-system and file issues (supply 2 <= |  |
| D-audit-learning-management-system--2026-10-24T04-03-30Z | D | D | done | cursor | driver | Audit stranske/learning-management-system and file issues (scorecard 2 | 2W/5P/0B/0F of 7 |
| D-audit-learning-management-system--2026-10-24T20-01-21Z | D | D | done | codex | driver | Audit stranske/learning-management-system and file issues (scorecard 2 | 2W/5P/0B/0F of 7 |
| D-audit-learning-management-system--2026-10-25T08-11-12Z | D | D | done | cursor | driver | Audit stranske/learning-management-system and file issues (scorecard 2 | 2W/5P/0B/0F of 7 |
| D-audit-learning-management-system--2026-11-25T04-28-18Z | D | D | done | cursor | driver | Audit stranske/learning-management-system and file issues (scorecard 2 | 5W/2P/0B/0F of 7 |
| D-audit-learning-management-system--2026-12-26T01-53-37Z | D | D | done | cursor | driver | Audit stranske/learning-management-system and file issues (scorecard 2 | 5W/2P/0B/0F of 7 |
| D-audit-trip-planner--2026-09-07T04-47-34Z | D | D | done | codex | codex | Audit stranske/trip-planner and file issues (supply 2 <= 2) |  |
| D-audit-trip-planner--2026-10-02T10-11-06Z | D | D | done | codex | codex | Audit stranske/trip-planner and file issues (scorecard 2026-10-01: 1 p | 7W/1P/0B/0F of 8 |
| D-audit-trip-planner--2026-11-02T10-02-45Z | D | D | done | cursor | driver | Audit stranske/trip-planner and file issues (scorecard 2026-10-02 is 3 | 6W/1P/0B/0F of 8 |
| D-audit-trip-planner--2026-11-02T22-17-38Z | D | D | done | cursor | driver | Audit stranske/trip-planner and file issues (scorecard 2026-11-02: cov | 5W/3P/0B/0F of 8 |
| D-audit-trip-planner--2026-12-03T06-33-20Z | D | D | done | codex | driver | Audit stranske/trip-planner and file issues (scorecard 2026-11-02 is 3 | 7W/1P/0B/0F of 8 |
| D4-verify-merged-2026-09-05T01 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-06T01 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-07T01 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-08T01 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-09T01 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-10T01 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-11T01 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-12T01 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-13T01 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-14T02 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-15T02 | D | D | done | cursor | codex | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-16T02 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-17T02 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-18T02 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-19T02 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-20T03 | D | D | done | cursor | codex | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-20T20 | D | D | done | cursor | codex | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-21T03 | D | D | done | cursor | codex | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-22T03 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-23T03 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-24T03 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-25T03 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-26T03 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-27T03 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-28T04 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-29T04 | D | D | done | cursor | codex | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-09-30T04 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-01T04 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-02T04 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-03T04 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-04T04 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-05T04 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-17T18 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-18T18 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-19T18 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-20T18 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-21T18 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-22T19 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-23T19 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-24T20 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-25T20 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-26T20 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-27T20 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-28T20 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-29T20 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-30T20 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-10-31T21 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-01T21 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-02T21 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-03T21 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-04T21 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-05T21 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-06T21 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-07T21 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-08T22 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-09T22 | D | D | failed | codex |  | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-10T22 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-11T23 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-12T23 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-13T23 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-14T23 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-15T23 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-17T00 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-18T00 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-19T00 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-20T00 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-21T00 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-22T00 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-23T00 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-24T00 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-25T00 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-26T00 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-27T00 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-28T00 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-29T00 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-11-30T01 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-01T01 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-02T01 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-03T01 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-04T01 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-05T01 | D | D | failed | codex |  | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-06T02 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-07T02 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-08T02 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-09T02 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-10T02 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-11T21 | D | D | failed | codex |  | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-12T21 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-13T21 | D | D | failed | codex |  | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-14T21 | D | D | failed | codex |  | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-15T22 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-16T22 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-17T22 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-18T22 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-19T22 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-20T22 | D | D | failed | codex |  | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-21T23 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-22T23 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-23T23 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-24T23 | D | D | done | codex | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-25T23 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-26T23 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-27T23 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-28T23 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-29T23 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2026-12-31T00 | D | D | done | cursor | driver | Verify merged PRs against their issues' acceptance criteria |  |
| D4-verify-merged-2027-01-01T00 | D | D | queued | codex |  | Verify merged PRs against their issues' acceptance criteria |  |
| D5-forward-Orchestrator--2026-12-25T02-24-17Z | D | D | done | codex | driver | Forward review of stranske/Orchestrator: what it should do next, tried |  |
| D6-check-Orchestrator--2026-12-27T11-02-53Z | D | D | done | codex | driver | Use what stranske/Orchestrator/issues/2081 added to Orchestrator and s |  |
| D6-check-Orchestrator--2026-12-27T23-25-42Z | D | D | done | gemini | driver | Use what stranske/Orchestrator/issues/2081 added to Orchestrator and s |  |
| D6-check-Orchestrator--2026-12-28T23-56-13Z | D | D | failed | codex |  | Use what stranske/Orchestrator/issues/2191 added to Orchestrator and s |  |
| D6-check-Orchestrator--2026-12-29T06-04-21Z | D | D | failed | codex |  | Use what stranske/Orchestrator/issues/2191 added to Orchestrator and s |  |
| D6-check-Workflows--2026-12-29T12-09-24Z | D | D | failed | gemini |  | Use what stranske/Workflows/issues/6458 added to Workflows and say whe |  |
| D6-check-Workflows--2026-12-29T18-09-31Z | D | D | done | gemini | driver | Use what stranske/Workflows/issues/6458 added to Workflows and say whe |  |
| D5-forward-Counter_Risk--2026-12-24T21-33-22Z | D | D | done | cursor | driver | Forward review of stranske/Counter_Risk: what it should do next, tried |  |

## Last checkpoints

- 2027-01-02T00:22:46Z — D3-unblock-sweep-2027-01-02T00 — route — router picked codex from ['codex', 'cursor']
- 2027-01-02T00:22:46Z — D3-unblock-sweep-2027-01-02T00 — claimed by driver (agent codex)
- 2027-01-02T00:28:20Z — D3-unblock-sweep-2027-01-02T00 — done — codex produced 689 words at artifacts/sweeps/D3-unblock-sweep-2027-01-02T00.md in 179s
- 2027-01-02T02:20:36Z — mirror — FAILED — CalledProcessError; pending commits retained for next tick
- 2027-01-02T08:34:57Z — unblock — enqueued D3-unblock-sweep-2027-01-02T08
- 2027-01-02T08:37:20Z — D3-unblock-sweep-2027-01-02T08 — route — router picked codex from ['codex', 'cursor']
- 2027-01-02T08:37:20Z — D3-unblock-sweep-2027-01-02T08 — claimed by driver (agent codex)
- 2027-01-02T08:40:13Z — D3-unblock-sweep-2027-01-02T08 — done — codex produced 634 words at artifacts/sweeps/D3-unblock-sweep-2027-01-02T08.md in 119s
- 2027-01-02T16:38:16Z — unblock — enqueued D3-unblock-sweep-2027-01-02T16
- 2027-01-02T16:39:54Z — D3-unblock-sweep-2027-01-02T16 — route — router picked codex from ['codex', 'cursor']
- 2027-01-02T16:39:54Z — D3-unblock-sweep-2027-01-02T16 — claimed by driver (agent codex)
- 2027-01-02T16:43:36Z — D3-unblock-sweep-2027-01-02T16 — done — codex produced 709 words at artifacts/sweeps/D3-unblock-sweep-2027-01-02T16.md in 163s

## Proposed program changes (FYI; never applied automatically; expire after 14 days) — 3 live, 0 expired

- `artifacts/proposals/D6-check-Workflows--2026-12-29T12-09-24Z.patch` (4 d old, expires in 10 d): # Why: Workflows #6458 how_to_check says "Fewer than 3 waves: not decided, read again after the third."
- `artifacts/proposals/D6-check-Orchestrator--2026-12-29T06-04-21Z.patch` (4 d old, expires in 10 d): # Why: D6-check ideas whose how_to_check specifies an observational sample/window minimum
- `artifacts/proposals/D5-forward-Orchestrator--2026-12-25T02-24-17Z.patch` (9 d old, expires in 5 d): Why: forward.py:top_for runs issue_format.py with cwd=[LOCAL_WORKSPACE]/Workflows even when validating an issue filed for another r

## Questions


### q-B7-program-plan-v3 (2026-09-04T19:53:40Z) — unit B7-program-plan-v3
**Question:** Where should the manager-mosaic capability live: Manager-Database, Inv-Man-Intake, or a fourth new repo? (Orchestrator question q-f774f07b2a2d6ae7)
**Default being followed:** Inv-Man-Intake, because it already enforces document-and-page provenance and no new repo is needed; the drafted bodies stay unfiled under artifacts/issues/Manager-Mosaic/ until you decide.

### q-D3-unblock-sweep-2026-09-11T16 (2026-09-11T17:10:17Z) — unit D3-unblock-sweep-2026-09-11T16
**Question:** Track D's brief instructs this sweep to fix mechanical default-branch CI breaks in a pull request and to file issues for real defects, but the executor prompt for this role states 'Never touch other repos' code in this role (research and writing only; issue bodies are written as files, not filed).' Which governs for the unblock sweep? Two mechanical breaks (Ready, Fine-Art-Archive) have now been diagnosed but left unfixed on consecutive sweeps because no executor is permitted to drain them.
**Default being followed:** Follow the executor prompt: do not open PRs or file issues from this role; record the exact one-command fix and write issue bodies as files under artifacts/sweeps/ for a lane to apply.

### q-D3-unblock-sweep-2026-09-11T16 (2026-09-11T17:10:26Z) — unit D3-unblock-sweep-2026-09-11T16
**Question:** Track D brief says fix mechanical default-branch CI breaks in a PR and file issues for real defects; the executor prompt says never touch other repos code in this role (research and writing only, issue bodies written as files not filed). Which governs? Two mechanical breaks (Ready, Fine-Art-Archive) are now diagnosed-but-undrained across consecutive sweeps because no executor may fix them.
**Default being followed:** Follow the executor prompt: no PRs, no filed issues; record the exact one-command fix and write issue bodies as files for a lane to apply.

### ANSWERED 2026-09-13T20:43:28Z
All three open questions are answered from the owner's standing direction and closed: the mosaic has its own repo (created 2026-09-04), and mechanical default-branch fixes are authorized in a pull request without asking. The executor prompt now says so, so this class of question should not recur.

### q-D-audit-Inv-Man-Intake--2026-09-23T09-11-17Z (2026-09-23T11:06:44Z) — unit D-audit-Inv-Man-Intake--2026-09-23T09-11-17Z
**Question:** Inv-Man-Intake IMI-5: production scoring is deliberately disabled because 4 of 5 score components (performance_consistency 0.80, risk_adjusted_returns 0.78, operational_quality 0.69, transparency 0.74 in v1_smoke._score_components) are constants, and compute_score rejects missing components. How should production components be derived from submitted evidence — e.g. map Sharpe/volatility/drawdown/track-record completeness to 0..1, and either extract or explicitly drop operational_quality/team_experience/transparency (renormalizing weights)?
**Default being followed:** File no implementation issue; IMI-5 stays PARTIAL as a documented methodology gap; the 2026-09-23 candidate body is withdrawn because its Task 1 (reuse _score_components) would reintroduce fabricated production scores.

