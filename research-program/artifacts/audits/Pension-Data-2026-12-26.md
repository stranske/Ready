Scorecard: 3 work / 0 partial / 0 broken / 0 fabricated / 0 not exercised of 3; journey: passes; surfaces unscored 0; closed-still-broken 0.
Forward half: separate review, see forward-status

**Tip:** `ebdbdb4066f88b8e1f2ec691e06c95e6a3c37252` (`fix: align pipe table cells to year columns when interior cells are blank (#1169)`). **Issues filed:** 0. **Phase 3 candidates:** 0.

## Run summary

Track D refill audit (dimensions 1–3 + scorecard). Canonical scorecard: `Code/Audits/Pension-Data/2026-12-26-SCORECARD.md`. Unit: `D-audit-Pension-Data--2026-12-26T01-53-36Z`.

### Phase 0 — scope

App code + contracts (`src/`, `tests/`, `apps/web`, `config/`). Exclude vendored/synced automation (`.github/` from Workflows, `scripts/langchain/**` bulk sync) from new defect filing unless live on tip. Dossier + `Code/Audits/Pension-Data/README.md` read; scope unchanged from 2026-11-24.

### Phase 1 — orient

- **LOC:** ~35k `src/` Python, ~46k `tests/` Python; pytest collect **2838** tests.
- **Delta since 2026-11-24:** 1 commit on `main` (#1169 parser pipe-table fix; squash also carries Workflows template sync).
- **Open implementation backlog:** [#1141](https://github.com/stranske/Pension-Data/issues/1141), [#1150](https://github.com/stranske/Pension-Data/issues/1150), [#1154](https://github.com/stranske/Pension-Data/issues/1154), [#1159](https://github.com/stranske/Pension-Data/issues/1159) (repo-review / adversarial follow-up); trackers [#343](https://github.com/stranske/Pension-Data/issues/343), [#542](https://github.com/stranske/Pension-Data/issues/542).
- **CI:** `ci.yml` on `main` **success** 2026-12-25 for #1169.

### Phase 1.5 — scorecard

Re-ran F1–F3 live probes. F1 varying-input: funded_ratio **0.784** (synthetic golden PDF) vs **0.768** (CalPERS excerpt) — same separation as 2026-11-24. OpenAPI surface inventory **unchanged** (7 paths). Primary journey (pilot → artifacts → analytics → workspace bundle) **passes**.

### Dimensions 1–3

See `Code/Audits/Pension-Data/2026-12-26-01-dimensions-1-3.md`. No verified defect met AGENT_ISSUE_FORMAT bar that was not already open on the tracker/repo-review queue.

### Phase 3 — adversarial disposal

**Phase 3 candidates:** 0 (no candidate list written).

### Delivery

No new `gh issue create` calls. Formatted agent-ready backlog unchanged aside from existing open issues above.

## Not performed: outside this offload's permissions

None.