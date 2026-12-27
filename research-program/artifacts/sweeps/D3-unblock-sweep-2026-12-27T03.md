# Unblock sweep — preliminary

Covered initial inventory: Workflows, Travel-Plan-Permission, Trend_Model_Project, Portable-Alpha-Extension-Model, Counter_Risk, Manager-Database, Inv-Man-Intake, Pension-Data

Deferred: Ready, trip-planner, learning-management-system, Fine-Art-Archive, Doc-Lineage, Deliverable-Render, Manager-Mosaic, Manager-Diagnostics

| Repository | Frozen / repaired | Owner | Stalled / rerouted | Main | Ready | Priority / open |
|---|---:|---|---:|---|---:|---:|
| Workflows | 0 / 0 | see details | 0 / 0 | no Gate/CI among last 5 | 10 | 19/31 |
| Travel-Plan-Permission | 0 / 0 | see details | 0 / 0 | no Gate/CI among last 5 | 0 | 0/4 |
| Trend_Model_Project | 0 / 0 | see details | 0 / 0 | no Gate/CI among last 5 | 1 | 1/3 |
| Portable-Alpha-Extension-Model | 0 / 0 | see details | 0 / 0 | Gate Fork Status Publisher in_progress | 1 | 1/3 |
| Counter_Risk | 0 / 0 | see details | 0 / 0 | Agents Gate Followups queued | 0 | 0/2 |
| Manager-Database | 0 / 0 | see details | 0 / 0 | no Gate/CI among last 5 | 1 | 1/3 |
| Inv-Man-Intake | 0 / 0 | see details | 0 / 0 | no Gate/CI among last 5 | 0 | 0/2 |
| Pension-Data | 0 / 0 | see details | 0 / 0 | no Gate/CI among last 5 | 1 | 1/3 |

## Investigation notes
- Workflows #6258 (stale claim): [backlog] Collect pilot evidence for lock refresh age limit (#6136 criteria 3-4); latest comments: <!-- opener-core/v1 action=start target=stranske/Workflows#6258 agent=cursor mode=remote round=20261226T061445Z --> opener-core started cursor (remote: offload to hosted: load 27.5/20 (2 x 10 cores)) on this issue: attempt 1 of 2 if it runs (a start that never runs is not counted). Branch `cursor/issue-6258` created from `main`.  Option 1 (Invite) is enforced on issue events. PR creation is disabled by design so you are the PR author. Cursor only engages on human-authored PRs.  Please open the PR as the author so Cursor can work on it:  - Compare link: https://github.com/stranske/Workflows/compare/main...cursor/issue-6258?expand=1 - Suggested title: `Cursor bootstrap for #6258` - Assign to: stranske-automation-bot - Start command after opening the PR: `@cursor start` - Sug

## Not performed: outside this offload's permissions
Label edits, issue edits and pull requests are forbidden. Exact actions require individual adjudication.

## Qualification and remaining work

Initial inventory only. Workflows #6258 has an open referencing PR #6263, so its claim must not be released. Main results above are limited to the last five runs and do not establish the latest actual Gate or CI result where none is listed or a differently named workflow matched. The priority figures count all listed open issues, including trackers, and the ready figures implement the brief's literal label exclusions. Issue lists were capped at 60. No owner-blocked issues were found in this inventory. No label edits were indicated for the observed stale claim or stalled PRs.

The permitted investigation is incomplete: identify the latest actual Gate or CI for each repository, inspect any failed logs and file a new issue if a product defect is established. Review the capped issue lists for completeness. Do not treat the initial checkpoints as completed repository assessments.
