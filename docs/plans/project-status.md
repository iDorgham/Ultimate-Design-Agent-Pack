# Hermes Design Pack — continuation status

Updated 30 November 2026. This is a local development checkpoint, not a published or tagged release.

## Latest upstream updates

The checkout began at `9621be7` and was 18 commits behind `origin/main`. The remote was fetched and the local branch fast-forwarded to `18377e7` (30 November, 14:58 +02:00). The merged updates include pinned Arabic skill setup, a project-record validator, multi-client and user-scope installation, ownership/conflict tracking, safe uninstall and backup restoration, native packaging checks, and compatibility/lifecycle documentation.

All unfinished local photo/video work was preserved in the safety stash named `Manus resume safety snapshot 2026-11-30` before synchronization, then restored. A restore warning concerned a plan already supplied by upstream; content comparison confirmed no untracked source was lost. Line-ending normalization accounted for the remaining initial differences. The safety stash is retained. Private runtime history is ignored, and the existing `mine` scratch pointer is not included in the release package.

## Implemented locally

| Area | Delivered behavior |
|---|---|
| Campaign front door | [Content Studio](../../commands/content-studio.md) with planning, selection, preparation, review, revision, export, results interpretation, status, and help instructions. It remains a portable prompt convention, not automatically registered slash commands. |
| Specialist route | [Campaign Planning](../../skills/campaign-planning/SKILL.md) and the [monthly workflow](../../workflows/monthly-content-planning.md), connected to Design Studio and existing media/social routes. |
| Brief and memory | [Campaign brief](../../templates/campaign-brief.md), campaign-specific decision scope, shared project record, and selective [12-topic question library](../../knowledge-base/campaign-question-bank.md). |
| Deterministic helper | [Planner API and CLI](../reference/campaign-planner.md): authored JSON validation, dated calendar, placement briefs, intersecting filters, workload, language gaps, advisory dependency impact, and non-overwriting atomic export. |
| Production compatibility | Selected unique assets export to the unchanged standalone renderer. Actual shot documents and prompt batches were produced from the restaurant fixture; no images or videos were generated. |
| Packaging | Manifest, command menus, skill index, evaluation scenarios, native file references, prompt release checks, and a reusable UTF-8 QA runner are integrated. |

## Regressions and QA repairs

The freshly merged installer had two integration bugs: a stale summary referred to deleted `copied`/`skipped` variables, and optional Arabic setup received an argparse client list instead of an individual client. The summary now uses the installation report, Arabic setup dispatches once per selected client, and failed copying does not start optional third-party setup. Six focused regression tests cover dispatch, summary, skips, failures, and noninteractive behavior.

Four Windows test failures compared case-sensitive printed paths against the differently cased canonical path returned by Windows. Those assertions now use the platform's `os.path.normcase`; their original preservation, failure-reporting, and deduplication checks remain intact. Content Studio explicitly carries Codex tool-routing and local helper references for native packaging.

All commands now begin their prompt body with one explicit trigger, use a direct second-person role, and end with a specific question. Four unfinished media commands were completed with role, handoff, and honest execution boundaries. The escaped consolidated plan was normalized to valid Markdown with portable links. Source inventory checks exclude ignored Python bytecode.

A file named `hermes-cover.svg` was actually a PNG of GitHub's generic repository-card template. Its original bytes were preserved in the ignored QA backup, the valid branded SVG was restored, and the inaccurate cover/count embed was removed from README rather than publishing the generic template. No new visual artwork was created.

## Restaurant acceptance run

The [fictional December calendar](../examples/restaurant-december/01-calendar.csv), [workload](../examples/restaurant-december/03-workload.md), [offer-price impact](../examples/restaurant-december/04-impact.md), and [production handoff](../examples/restaurant-december/exports/handoff.md) are actual exported files.

- 24 placements: 8 image posts, 4 three-image carousels, 4 Reels, and 8 three-frame Story sequences.
- 44 still-image uses and 4 distinct video uses; 8 unique still assets and 4 unique video assets.
- 88 requested English/Arabic still-artboard uses. All 24 Arabic copy variants are explicitly pending; no Arabic artwork, shaping, or typography review is claimed.
- Estimated capture: 238 of 240 minutes in one assumed afternoon, leaving only a two-minute modeled margin. Estimated design: 326 of 360 minutes. These are fictional authored estimates, not evidence that a real shoot is feasible; contingency and language-production effort need review.
- An offer-price change identifies 14 affected placements and 7 approvals needing re-review, while preserving all authored statuses. A separate terrace impact run was also performed. Impact reporting does not rewrite scripts, layouts, shot plans, or approval states automatically.
- Business facts, copy, price, destination, dates, statuses, and effort are fictional fixture assumptions. The planning statuses are not real client approvals or language-specific approvals.

## Validation evidence

Pack/native packaging checks and prompt release contracts pass with zero errors. The integrated unit suite ran 76 tests: 74 passed and 2 environment-dependent checks were skipped. All 10 prompt-evaluation tests pass. The focused planner suite passes 23 tests, including the four final timezone/assumption boundary regressions. The full QA runner returned `QA: PASS` on this Windows desktop using Python 3.13. The Git index records `install.sh` as executable (`100755`); that does not substitute for a Unix runtime smoke test.

The skipped checks were the Unix wrapper (Bash could not find Python 3) and a real symlink escape test (Windows did not grant symlink creation privilege). Neither check is represented as passed. Other path-boundary and installer preservation tests ran.

The QA runner is `scripts/run_qa.py`; detailed UTF-8 logs are saved locally under ignored `release-artifacts/resume-qa/`. The checks do not execute paid generation, publish content, or install a third-party Arabic package.

## Open work and next milestone

The next implementation milestone is dedicated social layout production and Arabic/English script humanization, then actual rendered campaign previews and bounded production-role handoffs. Later work includes CSV results import, language-specific approval scope, constrained-shoot adaptation, and real provider/publishing integrations.

Live client discovery and invocation remain provisional. Unix wrapper execution is not verified on a Unix host. Arabic layout review, actual assets and rights, current external skill package sources, paid generation, and live analytics/publication have not been verified by this continuation. The MCP example remains illustrative rather than a production-ready server configuration. No release version or tag was selected; the source manifest remains at `1.1.1` until the release owner chooses a version.

## Repository decision

The existing remote is [iDorgham/Ultimate-Design-Agent-Pack](https://github.com/iDorgham/Ultimate-Design-Agent-Pack). The original project instructions request a repository named `hermes-ultimate-design-agent`. No duplicate repository is created and no new changes are pushed until the owner confirms which destination to use. The implementation and source package can be reviewed locally in the meantime.

The completed source changes are checkpointed in local Git before handoff. The safety stash remains available, and the unrelated scratch pointer is left untouched and untracked. No tag, GitHub repository, release, or deployment is created by this checkpoint.
