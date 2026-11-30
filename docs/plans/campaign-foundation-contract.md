# Campaign foundation — continuation contract

## Goal and boundary

Continue the next milestone identified in `consolidated-implementation.md`: connect the marketing brief, dated monthly calendar, placement briefs, workload, reusable intake questions, and a backward-compatible production export. Build on the existing Python 3.9+ file-based pack and the merged installer improvements. This is a planning and handoff milestone, not live generation, artwork rendering, publishing, or a results integration. Preserve the existing standalone photo/video renderer and pinned Arabic integration.

The coordinator accepts natural language; the deterministic helper validates and exports an already authored campaign. It does not invent strategy, dates, copy, evidence, approval, or source assets. One coordinator owns the calendar. All example business facts, offers, scheduling choices, and effort estimates are labeled illustrative assumptions rather than client-approved claims.

## Data contract

The campaign JSON has `schema_version: 1`, a `campaign` object, `references` mapping, `assets` array, and `placements` array.

- `campaign`: `id`, `title`, `start_date`, `end_date` (ISO dates), `timezone` (named timezone), `languages` (unique language tags), `brief` (Markdown string), `direction` (Markdown string), `objective`, `audience`, `offer`, `cta`, `destination`, `kpi` (object containing `name`, `definition`, `source`, `window`; optional baseline/target), `assumptions` (array), `capacity` (object containing `shoot_minutes`, `design_minutes`, `sessions` array). Each session contains `id`, `date`, `minutes`, `location`, `talent` (array).
- `references`: reference IDs mapped to Markdown descriptions, preserving the standalone renderer's reference shape.
- `assets`: production deliverables in the existing renderer's shape (`id`, `type` image/video, `title`, `purpose`, `format`, `shots`, plus video `seconds` and `edit`); each also has `session_id` (or null for no capture), `capture_minutes`, `design_minutes`, and `dependencies` (array of symbolic dependency IDs such as `offer-price`, `terrace`, `chef`). Costs are estimated minutes, never provider prices.
- `placements`: `id`, `date`, `channel`, `format` (`image`, `carousel`, `reel`, `story`), `title`, `purpose`, `audience`, `message`, `proof`, `cta`, `destination`, `asset_ids` (ordered), `languages`, `status` (`draft`, `review`, `approved`, `blocked`), and `dependencies`. Empty/missing claims or destinations must be explicitly represented, not silently approved. `copy` may be a mapping of language tags to authored text; missing localization is reported as pending.

IDs are safe portable path identifiers and case-insensitively unique within their domains. Reject path traversal, reserved Windows names, dangling asset/reference/session IDs, duplicate dates outside the campaign window, invalid statuses, non-finite or negative effort, language mismatches, malformed shot durations, and contradictory counts. Multiple placements on one date are legitimate. An image and Reel each reference one asset of the matching type; a carousel or Story references one or more image assets. Each asset must have at least one use or be reported as a reserve, not counted as scheduled production. Capture sessions must not occur after the first use of a captured asset.

## Helper interface and output

Create `templates/plan-campaign.py` with:

```text
python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR
python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR --ids P01,P02 --format reel --language ar --status approved
python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR --changed-dependency offer-price
```

Filters intersect. Unknown IDs are errors. An empty selection writes nothing and exits successfully with an explicit matched-count message. The helper never overwrites an existing output directory; validate first, stage output, then rename atomically. Preserve authored input and stable IDs. Use only the standard library. For timezone validation on Windows without a timezone database, disclose unavailable validation rather than reject a valid named timezone solely because optional timezone data is absent; document the behavior.

Outputs in a new directory:

1. `campaign.json`: full authored source.
2. `00-campaign-brief.md`: objective, audience, offer, claim/evidence notes, KPI definition/source/window, assumptions, approved Brand DNA reference when supplied.
3. `01-calendar.csv`: selected placements in date/ID order; includes language and approval state.
4. `02-placement-briefs.md`: selected IDs, intent, message/proof, CTA/destination, asset and dependency IDs, copy/localization gaps.
5. `03-workload.json` and `03-workload.md`: placements by format, still-image uses, finished-video uses, unique image/video assets, localized still-artboard uses, capture and design estimates deduplicated by asset, session allocation and capacity warnings. Over-capacity warnings do not fabricate feasibility.
6. `04-impact.json` and `04-impact.md`: when a changed dependency is supplied, show affected placements via direct or asset dependencies, affected language variants, and approvals needing re-review. Do not mutate authored approvals or unaffected items; do not pretend to revise content automatically.
7. `exports/production.json`: selected unique assets projected to the existing renderer's exact `brief`, `direction`, `references`, `deliverables`, `counts`, and `handoff` contract. Use only needed references and retain all selected shots.
8. `exports/handoff.md`: selected count, actual output paths, assumptions, production steps, missing localization, approval/rights/measurement limits, and pending follow-ups.

No rendered previews are claimed. The calendar and placement briefs are a written campaign preview. The existing `render-production.py` accepts the production export without modification.

## Acceptance fixture and checks

Create `examples/restaurant-campaign.json` for December 2026 in Cairo, with an explicitly fictional restaurant and assumed capacity, offer and destination. Author 8 image placements, 4 three-image carousels, 4 distinct Reels, and 8 three-frame Story sequences: exactly 24 placements, 44 still-image uses, and 4 finished-video uses. Provide English and Arabic language variant bookkeeping without claiming final localized artwork. Four video assets are distinct authored production deliverables. Group chef capture into one afternoon, count setup demand honestly, and report feasibility as estimated. Terrace and offer-price dependencies allow impact reports to identify affected items while leaving unrelated approvals unchanged.

Add `tests/test_campaign.py` covering counts, deduplication, filters/intersection, empty selection with no writes, unknown IDs, dates, durations, dangling IDs, unsafe IDs, effort validation, capacity warnings, approvals, dependency impact and language propagation, existing-output preservation, and rendering the production export through the unchanged standalone renderer. An authored fixture is not proof of creative quality or live provider behavior.

## Agent-facing assets

Create `/content-studio`, `skills/campaign-planning/SKILL.md`, `workflows/monthly-content-planning.md`, `knowledge-base/campaign-question-bank.md`, and `templates/campaign-brief.md`. The command supports the planned menu from the consolidated plan, clearly distinguishing operational planning instructions from Python helper features. Preparation commands route to the existing photo/video/social workflows; live results/generation/publication remain explicit tool-dependent steps. No fake command registration or auto-execution claims.

Create 12 topic packs: goals and KPIs; audience and insight; Brand DNA; offer and evidence; channels and cadence; art direction and ideas; social layouts; photography and characters; video and performance; Arabic and localization; production capacity and rights; review, revisions and results. Each reusable question records the decision resolved, when to skip it, and memory destination. The 70% reusable/30% original target describes library usage, not a forced quota in every conversation. Ask one consequential unanswered question at a time.

All commands include natural-language routing, project snapshot, optional workspace memory, `## Subcommands`, `/help`, `knowledge-base/command-routing.md`, a clear trigger, direct second-person instructions, and a final specific user question. All specialist skills include context reuse and project record handoff. Incorporate Leon Lin's reference-led critique loop as a craft aspiration, not guaranteed percentile quality, and Emil Kowalski's tooling/micro-interaction discipline where relevant. Preserve supplied sources without redundant searching.

## Integration and release boundary

Register actual files in MANIFEST, README menus, skill index, scenario coverage, and coordinator routing. Normalize the escaped consolidated plan to valid Markdown and portable relative links without dropping its requirements. Run pack/native packaging checks, unit and evaluation suites, representative installer dry runs, JSON syntax checks, command trigger/question checks, and Git executable-mode check. Keep transient task history, private scratch notes, and safety backups out of the release. Record limitations, especially untested client discovery, Unix execution, Arabic rendering, paid generation, and external publication. Keep a safety stash until all local edits are verified.
