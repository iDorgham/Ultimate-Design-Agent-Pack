---
title: Monthly Content Planning
summary: Turn an approved campaign brief into a dated, capacity-aware calendar and production handoff.
applies-to:
  - Hermes Agent
  - Claude Code
  - OpenAI Codex
  - Cursor
---

# Monthly Content Planning

Use this workflow for a month or other dated campaign window. It produces an authored brief, calendar, placement briefs, workload, dependency impact, and backward-compatible production handoff. It does not render artwork, run Arabic layout checks, call a paid provider, schedule posts, publish, or import live results.

The campaign coordinator owns one calendar. Specialists may propose bounded changes, but the coordinator merges them and preserves stable IDs. Carry the goal, approved facts, references, rights, decisions, actual files, checks, and open issues in `templates/project-record.md`; keep the compact current state in `templates/project-memory.md`.

## 1. Reuse context and set the scope

Read the conversation and project snapshot first. Consult `templates/workspace-memory.md` only for a cross-project preference or capability that materially affects this campaign. Load only relevant packs from `knowledge-base/campaign-question-bank.md`; never run all twelve topics as an intake questionnaire.

Define the smallest useful scope: one decision, one week, a full month, a selected set of IDs, or a campaign export. Ask one consequential question at a time. Accept “you choose” and “skip this”; record the resulting assumption or gap. Keep illustrative restaurant, offer, date, budget, capacity, and scheduling examples clearly labeled until the user supplies or approves them.

## 2. Author the campaign brief

Start from `templates/campaign-brief.md`. Record:

- campaign ID/title, ISO date window, named timezone, languages, owner, channels, and campaign type (organic, paid, personal, or mixed);
- business objective and audience insight;
- offer, approved claims, evidence/source, unverified claims, CTA, destination, and rights;
- primary KPI with name, definition, source, reporting window, and optional supplied baseline/target;
- Brand DNA reference and campaign-specific exceptions;
- production capacity: shoot minutes, design minutes, sessions, location, talent, and constraints;
- assumptions and open decisions.

Do not merge campaign experiments into permanent Brand DNA. If a destination, claim, rights record, language, or measurement source is missing, keep it visibly pending.

## 3. Develop the creative route

If the brief is open-ended, use `skills/creative-direction/SKILL.md` to propose up to three distinct directions. Each direction needs a brand rationale, audience job, hero composition or character role, motion example where applicable, production demand, and risk. Keep a reserve idea bank. Use supplied references to describe observable hierarchy, density, typography, imagery, light, crop, and motion; record what should not be copied and preserve provenance/rights.

Use the supplied Leon Lin reference-led critique aspiration: observe first, compare against the brief, identify the generic or unsupported choice, and propose a concrete revision. Do not claim guaranteed percentile quality. Where social interaction or motion matters, use the supplied Emil Kowalski discipline as a review lens for hierarchy, timing, easing, transform origin, interruptibility, reduced-motion behavior, safe areas, and touch targets; do not make unverified claims about its source.

## 4. Build the dated calendar

Assign stable, safe IDs to ideas, placements, assets, sessions, references, and dependencies. For each placement, record:

- `id`, ISO `date`, channel, format (`image`, `carousel`, `reel`, `story`), title, purpose, audience, message, proof, CTA, destination;
- ordered `asset_ids`, languages, status (`draft`, `review`, `approved`, `blocked`), dependencies, and authored copy by language or an explicit pending localization.

Respect the named timezone, partial weeks, offer windows, channel cadence, dates with multiple placements, capture availability, approval states, and the rule that capture occurs before first use. Give each placement one job. Count placements separately from carousel slides, Story frames, unique images/videos, language variants, localized still artboards, and finished videos.

For the flagship acceptance pattern, an authored plan may contain 8 single-image placements, 4 three-image carousels, 4 distinct Reels, and 8 three-frame Story sequences: 24 placements, 44 still-image uses, and 4 finished-video uses. Treat that as a test pattern, not a client-approved fact.

## 5. Estimate workload and feasibility

Deduplicate capture and design effort by asset, then allocate capture sessions by location, talent, and setup while preserving publication order. Count setup demand honestly. Costs in this foundation are estimated minutes, never provider prices. Compare estimated shoot/design minutes and sessions with capacity and report warnings. An over-capacity plan is not silently marked feasible; offer a smaller mix as a labeled alternative and say what it preserves, defers, or drops.

Track symbolic dependencies such as `offer-price`, `terrace`, `chef`, a destination, a claim, or a rights approval. A change must identify direct placements, linked assets, affected languages, and approvals requiring re-review. Do not rewrite content or mutate unrelated approvals automatically.

## 6. Route preparation to existing workflows

Pass the authored brief, selected IDs, approved decisions, references, and open issues to the smallest relevant route:

| Need | Existing route | Handoff boundary |
|---|---|---|
| Channel guardrails, approval, publishing permissions, monthly learning | `workflows/social-media-automation.md` | Drafts and approvals remain distinct from scheduling/publication. |
| Mixed photo/video counts, references, shot boards, capture, edit, sound | `workflows/creative-production.md` | A board or prompt is not a generated film. |
| Concepts and recurring series | `skills/creative-direction/SKILL.md` | Ideas remain proposed until selected. |
| Social layout families and accessible art direction | `skills/social-brand-kit/SKILL.md` | Layout specs are not editable/rendered artwork unless evidenced. |
| Visual critique and handoff review | `skills/design-critique/SKILL.md` and `skills/design-handoff/SKILL.md` | Report actual review evidence and missing checks. |
| Photo/video execution | Existing photo/video commands when available | Do not claim capture, provider execution, or output inspection without evidence. |

For Arabic, keep artwork copy, captions, CTA, dialogue, subtitles, and alt text as separate authored outputs. Route to the pinned Arabic skill only when available and authorized; otherwise mark localization and rendered RTL/shaping checks pending. Never claim Arabic rendering ran.

## 7. Validate and export

The fixed source data contract is:

```text
schema_version: 1
campaign: {id, title, start_date, end_date, timezone, languages, brief, direction,
  objective, audience, offer, cta, destination, kpi, assumptions, capacity}
references: {reference_id: markdown description}
assets: [{id, type, title, purpose, format, shots, seconds?, edit?, session_id,
  capture_minutes, design_minutes, dependencies}]
placements: [{id, date, channel, format, title, purpose, audience, message, proof,
  cta, destination, asset_ids, languages, status, dependencies, copy?}]
```

Reject unsafe or duplicate IDs, path traversal, reserved Windows names, dangling references/assets/sessions, dates outside the campaign window, invalid statuses, non-finite or negative effort, malformed shot durations, language mismatches, contradictory counts, wrong asset types, unused non-reserve assets, and capture after first use. Multiple placements on one date are valid. On Windows without timezone data, disclose unavailable validation instead of rejecting a valid named timezone solely because optional timezone data is absent.

When the authored JSON exists, use only the standard-library helper and a new output directory:

```text
python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR
python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR --ids P01,P02 --format reel --language ar --status approved
python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR --changed-dependency offer-price
```

Filters intersect. Unknown IDs are errors. An empty selection writes nothing and exits successfully with an explicit matched-count message. The helper validates first, stages output, atomically renames a new directory, and never overwrites an existing output directory.

Expected outputs are:

1. `campaign.json` — the full authored source.
2. `00-campaign-brief.md` — objective, audience, offer, claim/evidence notes, KPI, assumptions, and approved Brand DNA reference when supplied.
3. `01-calendar.csv` — selected placements in date/ID order with language and approval state.
4. `02-placement-briefs.md` — intent, message/proof, CTA/destination, asset/dependency IDs, and copy/localization gaps.
5. `03-workload.json` and `03-workload.md` — format counts, still-image uses, finished-video uses, unique assets, localized still-artboard uses, deduplicated capture/design estimates, session allocation, and capacity warnings.
6. `04-impact.json` and `04-impact.md` when a changed dependency is supplied — affected placements/languages and approvals needing re-review; no automatic mutation.
7. `exports/production.json` — selected unique assets in the unchanged renderer's exact `brief`, `direction`, `references`, `deliverables`, `counts`, and `handoff` contract.
8. `exports/handoff.md` — selected count, actual paths, assumptions, production steps, missing localization, approval/rights/measurement limits, and pending follow-ups.

The written calendar and placement briefs are a campaign preview, not rendered previews. Preserve authored input and stable IDs. The unchanged standalone renderer must continue to accept `exports/production.json`.

## 8. Handoff and monthly learning

Update the project snapshot with the approved brief, selected IDs, last change, pending approvals, and next step. Update the project record with source facts, reference observations, decisions, actual artifact paths, checks, rights, and unresolved issues.

For `/results`, use only supplied or authorized connector data. Compare like-for-like windows, keep metric definitions and attribution visible, separate correlation from causation, and record missing evidence. Convert a finding into a hypothesis for the next brief, not a proven universal rule.

End with completed work, proposed work, pending/blocked work, validation, limitations, and one specific question when it advances the next decision. Do not claim artwork, Arabic rendering, generation, scheduling, publication, or live results integration ran.
