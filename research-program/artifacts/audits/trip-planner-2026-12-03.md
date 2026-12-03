Scorecard: 7 work / 1 partial / 0 broken / 0 fabricated / 0 not exercised of 8; journey: passes — signup, create business trip, enter prices, submit to TPP, open approval packet and trigger print/export (browser canary + live TPP); surfaces unscored 0; closed-still-broken 0.

Issues filed: 3 — [#2099](https://github.com/stranske/trip-planner/issues/2099), [#2100](https://github.com/stranske/trip-planner/issues/2100), [#2101](https://github.com/stranske/trip-planner/issues/2101).

## Run summary (2026-12-03, Track D)

- **Tip:** `01e9b8aff8ccb214b07e2647d2933773a4888ba7` (`main`, +139 commits since 2026-11-02 `e9a53fa`, including #1965, #2036, #2046, #2049, #2055, #2056, #2057, #2068, #2073, #2074).
- **Trigger:** audit-refill — agent-ready open issues 0/2 threshold; scorecard 31d stale.
- **Phase 1 orient:** 3,219 pytest tests collected; CI `ci.yml` (`47015753262`) and `Cross-Repo Smoke` (`47015752360`) green on tip; 44 API paths (`+1`: `POST /api/planner/{trip_id}/in-trip-events`) and 9 UI routes (`frontend/src/router.tsx`).
- **Phase 1.5 scorecard & live exercise:**
  - `scripts/check_full_product_verification.py --live-tpp off --contract-report`: `WORKS 5, PARTIAL 2, BROKEN 0, FABRICATED 0 of 7` (TP3 now `WORKS`, TP4 `PARTIAL` fallback, TP7 `PARTIAL` in offline TestClient probe).
  - Live `Travel-Plan-Permission` verification (`--live-tpp auto` with `TPP_REPO_PATH` and `TPP_PORTAL_STATE_PATH` isolated): `local-leisure-journey PASS`, `local-business-journey PASS`, `live-tpp PASS` (including `POST /policy/sync`, `POST /proposal/submit`, `POST /proposal/refresh`, `POST /proposal/reoptimize`, `GET /proposal`).
  - Playwright browser canary (`scripts/run_two_trip_ui_canary.sh` in `/tmp/tp-live`): `2/2 passed` (`two-trip-canary.spec.ts` + `approval-packet-journey.spec.ts` driving Policy → Submit → `ApprovalPacket` → `window.print()`), bringing TP7 to `WORKS` and TP8 to `WORKS` across all 8 core functions.
  - Independent `TestClient` probes: TP3 `/scenarios/compare` moves with geography (Chicago 410 min / score 0.7904 vs Reykjavik 643 min / score 0.779) and entered prices (`$486` vs `$920`); TP4 `#1883` remains fixed (`Nov` omitted, saved dates not re-asked) and distinct prompts return distinct replies; new surface `POST /api/planner/{trip_id}/in-trip-events` returned `200 OK` and persisted `in_trip_revision` + `pending_decisions`.
- **Dimensions & UX:**
  - Frontend Vitest (`npm test -- --run` in `/tmp/tp-live`): `31/31 files, 273/273 tests passed`. Targeted pytest suites: `169 passed, 0 failed`.
  - Live Playwright UX inspection across all 6 tabs at 1280×900 desktop and 375×812 mobile: 0 horizontal overflow, 0 page errors; observed empty `Policy compliant` left card copy and unstacked `Approver portal details` form controls (#2101). Orchestrator `ux_review.py` was not present in workspace.
- **Closed-still-broken:** 0. Re-verified fixed on tip: `#1883`, `#1964`, `#2033`, `#2034`, `#2041`, `#2042`, `#2043`, `#2071`, `#2072`.
- **Filed issues & format guard:**
  - [#2099](https://github.com/stranske/trip-planner/issues/2099) (`[P1] check_full_product_verification.py --live-tpp auto crashes on local status poll when TPP is not configured`) — `Agents Issue Format Guard` run `47056788218` **success**.
  - [#2100](https://github.com/stranske/trip-planner/issues/2100) (`[P2] _started_tpp_service writes portal state inside TPP_REPO_PATH instead of an isolated temp directory`) — `Agents Issue Format Guard` run `47056792139` **success**.
  - [#2101](https://github.com/stranske/trip-planner/issues/2101) (`[P2] Policy tab hides compliant summary copy and leaves Approver portal details inputs unstacked`) — `Agents Issue Format Guard` run `47056796055` **success**.
- **Artifacts & logs:**
  - `Code/Audits/trip-planner/2026-12-03-{audit-run,00-repo-map,SCORECARD,AUDIT_REPORT,verification-log}.md`, `2026-12-03-issue-bodies/`, `2026-12-03-assets/` (surface inventories + Playwright screenshots `ux-desktop-policy.png`, `ux-desktop-packet.png`, `ux-mobile-policy.png`).
  - `Code/Audits/AUDIT_LEDGER.md`, `Code/Audits/trip-planner/README.md`, and `~/.codex/orchestrator/measurement/intake-2026-09-04.log` updated.
