Scorecard: 5 work / 2 partial / 0 broken / 0 fabricated / 0 not exercised of 7; journey: passes (staged production ingest through manifest); surfaces unscored 0; closed-still-broken 0.

Issues filed: 2 — [#1139](https://github.com/stranske/Inv-Man-Intake/issues/1139), [#1140](https://github.com/stranske/Inv-Man-Intake/issues/1140).

## Run summary (2026-12-03, Track D)

- **Tip:** `9141d7bda4ac2571944e0cc03657690185349d3a` (one workflow-template sync since 2026-11-02 scorecard).
- **Trigger:** audit-refill — agent-ready open issues 0/2 threshold; scorecard 31d stale.
- **Phase 1 orient:** 1403 tests collected; CI `ci.yml` success on tip.
- **Phase 1.5 scorecard:** IMI-1–4,7 WORKS on staged production bundles; IMI-5 PARTIAL (null score when evidence insufficient, numeric when sufficient); IMI-6 PARTIAL (local queue artifact only); static SPA verified via CI Playwright, not driven locally. Varying-input: credit vs quant scores differ (`final_score` 0.742585 vs moved components in CLI probes).
- **Dimensions:** Dim-3 wiring found `run.json` envelope omits `facts.json` and `source/` from `artifact_refs` while manifest lists them; dim-3/docs drift on "four named artifacts."
- **Closed-still-broken:** 0. **REFUTED:** #693 — production credit-only scoring fixed; `test_ingest_score_numeric_for_two_supported_asset_classes` passes on tip.
- **Artifacts:** `Code/Audits/Inv-Man-Intake/2026-12-03-SCORECARD.md`, `2026-12-03-audit-run.md`, issue bodies under `2026-12-03-issue-bodies/`.
- **Format guard:** Agents Issue Format Guard **success** on open for #1139 and #1140 (2026-12-03T06:36:51Z / :53Z). `agents:formatted` label not yet applied at report time.
- **REFUTATION LINE:** REFUTED: https://github.com/stranske/Inv-Man-Intake/issues/693 — production scoring loads registry weights per extracted asset class; credit vs quant CLI probe yields distinct numeric scores on tip.