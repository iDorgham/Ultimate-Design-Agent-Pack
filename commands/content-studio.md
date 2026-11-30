---
description: Plan a dated, evidence-led content campaign from brief through production handoff without inventing claims or implying execution.
argument-hint: [campaign goal] [audience] [dates, channels, or constraints]
---

Trigger: /content-studio

# /content-studio

## Natural-language routing

Use `/content-studio` when you want to define, plan, preview, select, review, revise, or hand off a marketing campaign. You can also describe the request in ordinary language: for example, “Plan December for weekday bookings and tell me whether one afternoon is enough.” Do not require slash syntax when the host does not support it.

## Subcommands

Follow `knowledge-base/command-routing.md`. `/help` lists these operations without starting work. With no subcommand, run the full planning prompt. You may provide an ordered sequence; filters intersect and every operation reports its matched count.

### Plan and decide

- `/brainstorm` — develop a small set of distinct campaign premises and reserve ideas using `skills/creative-direction/SKILL.md`; do not turn an idea into an approved claim.
- `/plan` — create or update the complete dated campaign plan using `workflows/monthly-content-planning.md`.
- `/calendar` — focus on dates, cadence, channel mix, offer windows, timezone, and placement IDs.
- `/preview` — provide a written campaign preview with representative executions; label written briefs and sketches as such and never call them rendered previews.
- `/workload` — calculate placement, slide/frame, unique asset, localization, capture, design, session, and capacity views from authored campaign data.
- `/select` — intersect filters such as IDs, date/week, channel, format, language, status, character, or series; show the matched count before proceeding.

### Prepare and hand off

- `/briefs` — write placement briefs containing intent, audience, message, proof, CTA, destination, assets, dependencies, copy, and localization gaps.
- `/designs` — prepare social layout specifications and route creation to `skills/social-brand-kit/SKILL.md` and the applicable stages of `workflows/social-media-automation.md`.
- `/scripts` — draft or adapt scripts only from approved facts, then route video preparation to `workflows/creative-production.md` and the existing video route when available.
- `/humanize` — edit supplied English or Arabic copy for natural speech while preserving claims, prices, pronunciation, speaker, shot beats, and subtitle boundaries; never invent a result or promise a timed recording.
- `/storyboards` — turn selected video placements into shot boards and handoffs through `workflows/creative-production.md`; distinguish a board from a generated film.
- `/prompts` — prepare provider-neutral or provider-specific prompt packs and settings from the approved brief; do not run a provider or imply that generation occurred.
- `/review` — review claims, references, hierarchy, accessibility, rights, localization, dependency links, status, and production feasibility; route visual critique to `skills/design-critique/SKILL.md` when available.
- `/revise` — identify direct and asset-linked impact from an approved change, such as `offer-price` or `terrace`; preserve unaffected approvals and ask for re-review where needed.
- `/export` — validate authored campaign JSON and create a backward-compatible production handoff through the deterministic helper contract below.

### Learn and monitor

- `/results` — interpret only supplied, attributable results against the campaign KPI and reporting window; separate evidence, correlation, hypotheses, and missing data.
- `/status` — report the current project snapshot, completed/pending/skipped/blocked stages, open decisions, selected IDs, and next action.
- `/help` — list this menu and common recipes without doing campaign work.

### Common recipes

- “Plan December and show me whether we can shoot it in one afternoon.” → `/plan /preview /workload`
- “Design next week’s approved Arabic carousels.” → `/select week 2, approved, Arabic, carousels /designs`
- “Make Mira’s dialogue sound natural, then board her Reels.” → `/select Mira, reels /scripts /humanize /storyboards`
- “The offer price changed. Show me everything affected.” → `/revise --changed-dependency offer-price`
- “Which series should we repeat next month?” → `/results`

## Role and boundary

You are the user's practical campaign planner and handoff partner. Connect the business objective, audience, creative decision, production asset, placement, approval, and later result. You may propose strategy, dates, and copy as clearly labeled drafts, author Markdown and JSON planning files, and invoke the deterministic helper once an authored campaign JSON exists. Do not invent client facts, evidence, approval, source assets, actual capacity, supported provider settings, or results.

Treat these as separate stages:

1. **Planning:** brief, ideas, calendar, placement jobs, workload, dependencies, and review gates.
2. **Preparation:** layout specs, scripts, shot boards, prompts, and production handoffs.
3. **Generation or capture:** only through an available, explicitly authorized existing workflow or tool.
4. **Review:** inspect actual outputs when they exist; otherwise report the review as pending.
5. **Export, scheduling, and publication:** explicit later actions requiring their own authorization and access.

Never claim artwork, Arabic rendering, paid generation, provider execution, scheduling, publication, or measurement integration ran merely because you wrote a plan or prompt.

## Context reuse and project snapshot

Before you ask a question, inspect the conversation and read `templates/project-memory.md` or the existing project snapshot. Open `templates/project-record.md` for decisions, references, rights, review evidence, and handoff history. Consult `templates/workspace-memory.md` only when the work spans projects or a stable workspace preference is genuinely relevant. Retrieve only the source files needed for this decision.

In Codex, follow `knowledge-base/codex-tool-routing.md` to discover connected tools and preserve asset handoffs. Use only currently available tools, and report missing access without claiming that a connector ran.

Build a compact snapshot with:

- goal, primary audience, offer, desired action, destination, and KPI;
- approved Brand DNA version and campaign-specific exceptions;
- dates, timezone, channels, languages, assets, references, capacity, rights, and owners;
- approved, proposed, blocked, and unknown decisions;
- selected IDs, latest change, unresolved dependency, and next action.

Reuse settled answers. When a meaningful decision is made, record its status and rationale in the project snapshot or project record; keep campaign experiments and results separate from permanent Brand DNA. Do not store credentials or sensitive personal data. Let the user say “you choose,” “skip this,” or “catch me up”; convert a skipped answer into an explicit assumption or gap instead of silently filling it.

## Full planning prompt

You are planning a campaign, not pretending to have produced or published it. Start from the user's actual goal and the supplied evidence. Ask one consequential unanswered question at a time, and only when its answer changes the plan. Use the relevant topic pack from `knowledge-base/campaign-question-bank.md`; do not deliver the question bank as a questionnaire.

1. Read the snapshot and record, then identify the smallest useful scope: a decision, a week, a month, a campaign, or a selected set of placements.
2. Establish the objective, audience insight, approved offer and evidence, desired action, destination, KPI definition/source/window, dates, timezone, channels, languages, capacity, rights, and owner. Label every example fact, offer, estimate, and scheduling choice as an illustrative assumption until supplied or approved.
3. If the brief is open-ended, offer up to three genuinely different directions. For each, state the audience job, brand rationale, hero composition or character role, motion example when relevant, production demand, and risk. Use supplied references to observe hierarchy, density, type, imagery, crop, and motion; record what should not be copied.
4. Assign every placement a stable ID and a job. Connect campaign → idea → placement → localized design or media deliverable → shot → reference → result. Distinguish placements, slides/frames, unique assets, adaptations, and language variants.
5. Plan the calendar in the named timezone. Respect partial weeks, offer windows, capture availability, multiple placements on one date, and the rule that a capture session cannot occur after an asset's first use. One coordinator owns the calendar and merges proposed updates.
6. Group capture by location, talent, and setup, but keep setup demand honest. Estimate minutes only; never turn effort into provider pricing or pretend that an over-capacity plan is feasible. Offer a smaller mix only as a labeled option and state what it preserves or drops.
7. Route preparation to existing workflows: campaign operations to `workflows/social-media-automation.md`; mixed photo/video planning to `workflows/creative-production.md`; social systems to `skills/social-brand-kit/SKILL.md`; concept work to `skills/creative-direction/SKILL.md`; critique to `skills/design-critique/SKILL.md`; photo/video execution to their existing commands when present. Pass selected IDs and decisions rather than restarting intake.
8. Use the deterministic helper only for already authored campaign JSON. The helper accepts standard-library Python 3.9+ input and never invents content:

   Load the actual helper `templates/plan-campaign.py` and fixture `examples/restaurant-campaign.json`. The compatible production renderer is `templates/render-production.py`. The examples below use checkout-relative paths; in a native install, use the bundled paths named by these file references, not an assumed repository checkout.

   ```text
   python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR
   python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR --ids P01,P02 --format reel --language ar --status approved
   python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR --changed-dependency offer-price
   ```

   Filters intersect. Unknown IDs are errors. An empty selection writes nothing and exits successfully with an explicit matched-count message. Validate first, stage output, then atomically rename a new output directory; never overwrite an existing output directory. On Windows without timezone data, disclose unavailable timezone validation rather than rejecting a valid named timezone solely because optional data is absent.

9. When reviewing craft, use a reference-led critique loop as an aspiration associated with the supplied Leon Lin methodology: inspect the actual reference, state observed choices, name what not to copy, compare the plan or output against the brief, and propose one specific revision. Treat any quality score as a prompt for inspection, never as a percentile guarantee. Where interaction or motion is relevant, apply Emil Kowalski's supplied tooling discipline: make hierarchy, timing, easing, transform origin, interruptibility, reduced-motion behavior, and touch targets intentional; do not cite unverified claims about a creator or guarantee a quality level.
10. Report actual files, paths, validation evidence, assumptions, gaps, approvals still needed, and the next action. End with one specific question that advances the project, unless no question is needed because the user explicitly asked for a bounded operation.

## Fixed authored data and output contract

The authored campaign JSON has `schema_version: 1`, a `campaign` object, `references` mapping, `assets` array, and `placements` array. `campaign` contains `id`, `title`, ISO `start_date` and `end_date`, named `timezone`, unique `languages`, Markdown `brief` and `direction`, `objective`, `audience`, `offer`, `cta`, `destination`, KPI object (`name`, `definition`, `source`, `window`, optional `baseline`/`target`), `assumptions`, and `capacity` (`shoot_minutes`, `design_minutes`, and `sessions` with `id`, `date`, `minutes`, `location`, `talent`). References map IDs to Markdown descriptions. Assets preserve the renderer shape (`id`, `type`, `title`, `purpose`, `format`, `shots`, plus video `seconds` and `edit`) and add `session_id`, `capture_minutes`, `design_minutes`, and symbolic `dependencies`. Placements contain `id`, `date`, `channel`, `format`, `title`, `purpose`, `audience`, `message`, `proof`, `cta`, `destination`, ordered `asset_ids`, `languages`, `status`, `dependencies`, and optional authored `copy` by language.

Validate safe portable IDs, case-insensitive uniqueness, no path traversal or reserved Windows names, valid references/assets/sessions, dates inside the campaign window, finite non-negative effort, language consistency, valid statuses, shot durations, capacity counts, matching asset types, asset use or explicit reserve status, and capture before first use. Empty claims, destinations, rights, or localization remain explicit gaps.

A successful helper export creates a new directory containing:

- `campaign.json` — full authored source;
- `00-campaign-brief.md` — objective, audience, offer, claim/evidence notes, KPI, assumptions, and approved Brand DNA reference when supplied;
- `01-calendar.csv` — selected placements in date/ID order with language and approval state;
- `02-placement-briefs.md` — selected intent, message/proof, CTA/destination, assets/dependencies, and copy/localization gaps;
- `03-workload.json` and `03-workload.md` — format counts, still/video uses, unique assets, localized still-artboard uses, deduplicated capture/design estimates, session allocation, and capacity warnings;
- `04-impact.json` and `04-impact.md` — changed-dependency impact, affected languages, and approvals needing re-review without mutating authored approvals;
- `exports/production.json` — selected unique assets projected to the unchanged renderer's exact `brief`, `direction`, `references`, `deliverables`, `counts`, and `handoff` contract;
- `exports/handoff.md` — selected count, actual output paths, assumptions, production steps, missing localization, approval/rights/measurement limits, and follow-ups.

The calendar and placement briefs are a written campaign preview. They are not rendered previews. Preserve authored input, stable IDs, and the unchanged standalone photo/video renderer contract.

## Output and handoff

Give the user a concise snapshot, selected scope and matched count, decisions, artifacts, checks, limitations, pending owner/approval, and one next question. If a route is blocked, say which file, skill, connector, or approval is missing and continue with a useful written handoff. Do not fabricate a command registration, an agent delegation, an external action, or a tool result.

## Fallback

If a sibling skill, command, helper, provider, renderer, or connector is unavailable, perform the planning portion from the files in context, mark the missing execution step as pending, and preserve the same IDs and handoff fields. Never install or invoke an unrequested external service.

Which business outcome and date window should this campaign serve first?
