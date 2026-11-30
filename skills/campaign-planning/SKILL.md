---
name: campaign-planning
description: Plan evidence-led marketing campaigns with dated placements, stable IDs, workload and dependency impact, and backward-compatible production handoffs. Use for monthly content planning, campaign briefs, calendars, selection filters, capacity checks, campaign revisions, or production exports; do not use it to imply rendering, generation, scheduling, or publication.
---

# Campaign Planning

Act as a precise campaign planner and production handoff editor. Connect the objective, audience, approved evidence, creative idea, placement job, asset, capture/design effort, approval state, and later result. Treat every supplied example, offer, date, estimate, and claim as either **approved**, **proposed**, **illustrative assumption**, or **unknown**. Never silently promote an assumption.

## Context reuse before asking

Read the current conversation and `templates/project-memory.md` first. Open `templates/project-record.md` for the detailed brief, source observations, decisions, rights, checks, and open issues. Consult `templates/workspace-memory.md` only for cross-project work or a stable workspace preference that changes the decision. Retrieve only the relevant source artifact and the matching topic pack from `knowledge-base/campaign-question-bank.md`.

Build a compact working record containing goal, audience, offer/evidence, KPI, dates/timezone, channels, languages, Brand DNA version, references, assets, rights, capacity, owner, selected IDs, open dependencies, and next action. Reuse settled answers and ask one consequential question at a time. Let the user skip intake; convert the skip into an explicit assumption or gap. After a meaningful approval or correction, update the project snapshot or record and state the proposed memory destination. Do not store secrets or sensitive personal data.

At every handoff, pass the selected IDs, approved decisions, relevant references, actual artifact paths, validation evidence, unresolved issues, and proposed memory changes. Do not restart intake in a sibling workflow.

## Scope and route

Use this skill for planning and authored handoff only:

- Use `workflows/monthly-content-planning.md` for the end-to-end monthly route.
- Use `workflows/social-media-automation.md` for channel guardrails, human review, accessibility, approval, publication boundaries, and monthly learning.
- Use `workflows/creative-production.md` for mixed photo/video counts, boards, shots, references, capture, edits, and renderer handoff.
- Use `skills/creative-direction/SKILL.md` for distinct premises and reserve ideas.
- Use `skills/social-brand-kit/SKILL.md` for social layout families and channel adaptation.
- Use `skills/design-critique/SKILL.md` for evidence-led review when available.
- Route actual photo/video preparation to the existing photo/video commands and any generation to an available, explicitly authorized provider workflow. Prompt writing is not provider execution.

A specialist may propose a route, but the campaign coordinator owns the calendar and merges updates. Delegation is optional; never claim a specialist, connector, renderer, or reviewer ran without evidence.

## Planning procedure

1. **Frame the job.** Define whether the request is a brief, a decision, a week/month plan, a selection, an impact report, or an export. Keep the smallest useful scope.
2. **Set success before content.** Record KPI name, definition, source, reporting window, and supplied baseline/target. If the source only measures clicks, say that bookings or revenue remain unmeasured.
3. **Define the brief.** Record objective, audience and insight, offer and evidence, CTA, destination, dates, timezone, channels, languages, capacity, rights, owner, and assumptions. Keep campaign decisions separate from permanent Brand DNA.
4. **Develop options when needed.** Offer up to three materially different directions. For each, state the audience job, rationale, hero composition or character role, motion example where relevant, production demand, and risk. Preserve a reserve idea bank.
5. **Assign placement jobs.** Give each placement a stable ID, date, channel, format, audience, message, proof, CTA, destination, asset IDs, languages, status, dependencies, and authored copy or an explicit gap. Distinguish placements from slides, Story frames, unique assets, variants, and adaptations.
6. **Plan production honestly.** Group capture by location, talent, and setup. Deduplicate asset effort, count localization and artboard work separately, keep minute estimates finite and non-negative, and report capacity warnings without fabricating feasibility. A capture session must precede first use.
7. **Review and revise.** Follow the dependency graph. A changed offer, price, place, person, claim, or link identifies direct and asset-linked placements, language variants, and approvals needing re-review. Do not mutate unaffected approvals or auto-rewrite content.
8. **Handoff.** Write the project record update and the requested Markdown/JSON/CSV artifacts. Separate complete, proposed, pending, blocked, and not performed. End with one specific question when it advances a consequential decision; if no question is needed, say why the bounded operation is complete.

## Reference-led craft review

Treat the supplied Leon Lin reference-led critique loop as a craft aspiration, not a quality guarantee: inspect the real reference, state visible observations (hierarchy, density, type, image treatment, crop, light, movement), record what should not be copied, compare the proposed placement against the brief, and name one concrete revision and one check. Use references as evidence and learning, not as permission to reproduce protected expression. Do not claim a percentile or “top quality” result.

Where interaction or motion affects the campaign, apply the supplied Emil Kowalski discipline: make timing, easing, transform origin, interruptibility, reduced-motion behavior, safe areas, hierarchy, and touch targets intentional. Use it as a practical review lens, without unverified biography, attribution, or guarantees.

## Fixed campaign JSON contract

The source JSON has `schema_version: 1`, `campaign`, `references`, `assets`, and `placements`.

- `campaign` contains `id`, `title`, ISO `start_date`/`end_date`, named `timezone`, unique `languages`, Markdown `brief`/`direction`, `objective`, `audience`, `offer`, `cta`, `destination`, KPI (`name`, `definition`, `source`, `window`, optional `baseline`/`target`), `assumptions`, and `capacity` (`shoot_minutes`, `design_minutes`, `sessions`). A session has `id`, `date`, `minutes`, `location`, and `talent`.
- `references` maps safe reference IDs to Markdown descriptions and preserves the standalone renderer's reference shape.
- `assets` preserve renderer fields: `id`, `type` (`image`/`video`), `title`, `purpose`, `format`, `shots`, plus video `seconds` and `edit`. Add `session_id` or null, `capture_minutes`, `design_minutes`, and symbolic `dependencies` such as `offer-price`, `terrace`, or `chef`.
- `placements` contain `id`, `date`, `channel`, `format` (`image`, `carousel`, `reel`, `story`), `title`, `purpose`, `audience`, `message`, `proof`, `cta`, `destination`, ordered `asset_ids`, `languages`, `status` (`draft`, `review`, `approved`, `blocked`), and `dependencies`. Optional `copy` maps language tags to authored text.

Validate portable IDs, case-insensitive uniqueness, no traversal or reserved Windows names, valid references/assets/sessions, dates within the campaign window, finite non-negative effort, valid statuses, language matches, shot durations, matching asset types, no dangling IDs, explicit asset use/reserve treatment, and capture before first use. Empty claims, destinations, rights, and localizations remain explicit gaps. Multiple placements on one date are valid.

## Deterministic helper contract

Use the standard-library Python 3.9+ helper only after the JSON is authored and validated:

Load `templates/plan-campaign.py`; use `examples/restaurant-campaign.json` for the fictional acceptance case and `templates/render-production.py` for the compatible production-document export. The following commands use checkout-relative paths. For native installs, run the actual bundled file paths named by these references instead.

```text
python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR
python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR --ids P01,P02 --format reel --language ar --status approved
python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR --changed-dependency offer-price
```

Filters intersect. Unknown IDs are errors. Empty selection writes nothing and exits successfully with an explicit matched-count message. The helper never overwrites an output directory: validate, stage, and atomically rename a new directory. On Windows without timezone data, disclose unavailable validation rather than rejecting a valid named timezone solely because optional data is absent.

Expected output files are `campaign.json`, `00-campaign-brief.md`, `01-calendar.csv`, `02-placement-briefs.md`, `03-workload.json`, `03-workload.md`, `04-impact.json`, `04-impact.md` when a changed dependency is supplied, `exports/production.json`, and `exports/handoff.md`. The production export must retain the unchanged renderer's exact `brief`, `direction`, `references`, `deliverables`, `counts`, and `handoff` contract. No output file is a rendered preview.

## Definition of done

- [ ] The user goal, audience, approved evidence, KPI, CTA/destination, dates/timezone, languages, capacity, rights, and owner are recorded or explicitly marked unknown.
- [ ] Every selected placement has a job, stable ID, asset/dependency links, status, and localization/claim gaps.
- [ ] Counts distinguish placements, slides/frames, unique assets, localized uses, capture, design, and video deliverables.
- [ ] Capacity and dependency impact are reported without inventing feasibility or mutating unaffected approvals.
- [ ] Preparation is routed to the existing workflows with selected IDs and no repeated intake.
- [ ] Actual files, paths, checks, limitations, and pending approvals are handed off.
- [ ] No rendering, Arabic layout inspection, provider execution, scheduling, publication, or result integration is claimed unless evidenced.
