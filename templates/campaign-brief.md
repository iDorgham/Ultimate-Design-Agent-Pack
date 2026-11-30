---
title: Campaign Brief Template
summary: Human-authored campaign brief and source-of-truth checklist for monthly planning and deterministic export.
---

# Campaign Brief

Use this template to author the source brief before running `templates/plan-campaign.py`. Replace bracketed fields. Label each item as **approved**, **proposed**, **illustrative assumption**, or **unknown**. Do not treat this template as proof of creative quality, live provider behavior, rendering, publication, or results.

## Source-of-truth metadata

- **Schema version:** `1`
- **Campaign ID:** `[safe portable ID]`
- **Title:** `[campaign title]`
- **Status:** `[draft | review | approved | blocked]`
- **Owner:** `[person or role]`
- **Campaign type:** `[organic | paid | personal | mixed]`
- **Start date:** `[YYYY-MM-DD]`
- **End date:** `[YYYY-MM-DD]`
- **Timezone:** `[named timezone]`
- **Languages:** `[unique language tags, for example en, ar]`
- **Project snapshot:** `templates/project-memory.md`
- **Detailed record:** `templates/project-record.md`

## Brief

### Objective

- **Business objective:** `[what should change]`
- **Audience:** `[primary audience and context]`
- **Audience insight:** `[tension, need, belief, or behavior; cite the supplied source when available]`
- **Offer:** `[approved offer or explicitly pending offer]`
- **Approved claims:** `[claim → evidence/source → owner → validity window]`
- **Claims requiring verification:** `[claim and missing source]`
- **CTA:** `[desired action]`
- **Destination:** `[URL, booking path, or explicitly pending destination]`
- **Primary KPI:**
  - **Name:** `[metric]`
  - **Definition:** `[what counts]`
  - **Source:** `[system/file/person]`
  - **Reporting window:** `[dates or period]`
  - **Baseline:** `[supplied value or not supplied]`
  - **Target:** `[supplied value or not supplied]`
- **Measurement limits:** `[what cannot currently be attributed or observed]`

### Direction

- **Approved Brand DNA reference:** `[path/version or not supplied]`
- **Campaign-specific exceptions:** `[scope and approver, or none]`
- **Chosen direction:** `[name and rationale, or proposed]`
- **Reference observations:** `[source/path, directly inspected?, visible principle, confidence, rights/reuse limit]`
- **Do not copy:** `[specific protected expression or generic shortcut to avoid]`
- **Reserve ideas:** `[IDs and short premises]`

Use the supplied reference-led critique aspiration: describe what was actually observed, compare it against the brief, state what should not be copied, and name a specific revision/check. Do not assign a percentile or guarantee quality. Where motion or interaction matters, note timing, easing, transform origin, interruptibility, reduced-motion behavior, safe areas, and touch targets as intentional review criteria.

## Capacity, rights, and dependencies

### Capacity

- **Shoot minutes available:** `[finite non-negative number]`
- **Design minutes available:** `[finite non-negative number]`
- **Sessions:**

| Session ID | Date | Minutes | Location | Talent | Setup notes | Status |
|---|---|---:|---|---|---|---|
| `[session-id]` | `[YYYY-MM-DD]` | `[minutes]` | `[location]` | `[talent IDs]` | `[setup demand]` | `[proposed/approved]` |

- **Capacity trade-off if over limit:** `[reduce placements, variants, format, or defer; state what is preserved]`
- **Rights owner and evidence:** `[path or pending]`
- **Accessibility owner/check:** `[role and planned check]`
- **Localization owner/check:** `[role and planned check]`
- **Approval owner:** `[role]`
- **Publication owner:** `[role, if in scope; publication remains a separate authorized step]`

### Dependencies

Record symbolic IDs such as `offer-price`, `terrace`, `chef`, `destination`, `claim-menu`, or `rights-music`.

| Dependency ID | What may change | Source/owner | Current state | Re-review scope |
|---|---|---|---|---|
| `[dependency-id]` | `[price, place, person, claim, link, rights]` | `[source/owner]` | `[approved/pending]` | `[IDs/languages/approvals]` |

## References

The JSON `references` mapping preserves safe reference IDs and Markdown descriptions. Keep actual paths, provenance, direct-inspection status, observations, confidence, and reuse limits here or in the project record.

| Reference ID | Description and actual path | Directly inspected? | Observation | Confidence | Rights/reuse limit |
|---|---|---|---|---|---|
| `[ref-id]` | `[description/path]` | `[yes/no]` | `[visible principle]` | `[high/medium/low]` | `[limit]` |

## Assets

Each asset preserves the standalone renderer shape and adds planning fields. `session_id` may be null for an asset requiring no capture. A non-reserve asset must have at least one placement use.

| Asset ID | Type | Title | Purpose | Format | Session ID | Capture min | Design min | Dependencies | Reserve/use |
|---|---|---|---|---|---|---:|---:|---|---|
| `[asset-id]` | `[image/video]` | `[title]` | `[job]` | `[ratio/format]` | `[session/null]` | `[min]` | `[min]` | `[IDs]` | `[use/reserve]` |

For each asset, author the renderer-compatible `shots` content. For video also author `seconds` and `edit`. Preserve all selected shots and needed references in the production export. A shot description is a plan, not evidence that it was captured or generated.

## Placements

Each placement receives a stable safe ID and one job. Multiple placements on one date are valid. Record missing claims, destinations, rights, copy, and localization explicitly.

| ID | Date | Channel | Format | Title | Purpose | Audience | Message | Proof | CTA | Destination | Asset IDs | Languages | Status | Dependencies |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `[P01]` | `[YYYY-MM-DD]` | `[channel]` | `[image/carousel/reel/story]` | `[title]` | `[job]` | `[segment]` | `[message]` | `[evidence or pending]` | `[CTA]` | `[destination/pending]` | `[ordered IDs]` | `[tags]` | `[draft/review/approved/blocked]` | `[IDs]` |

### Language copy and localization ledger

Keep artwork copy, caption, CTA, dialogue, subtitles, and alt text as separate authored outputs. Missing localization is pending; do not claim final Arabic or RTL artwork.

| Placement ID | Language | Artwork copy | Caption | CTA | Dialogue | Subtitles | Alt text | Reviewer | State |
|---|---|---|---|---|---|---|---|---|---|
| `[P01]` | `[en/ar]` | `[text/pending]` | `[text/pending]` | `[text/pending]` | `[text/not applicable]` | `[text/not applicable]` | `[text/pending]` | `[role]` | `[draft/review/approved/pending]` |

## Assumptions and open decisions

| ID | Assumption or question | Type | Source/owner | Impact if wrong | Decision by |
|---|---|---|---|---|---|
| `[A01]` | `[text]` | `[illustrative assumption/open decision]` | `[source/owner]` | `[placements/assets/capacity]` | `[date/role]` |

## Export and handoff checklist

The authored JSON must have:

- `schema_version: 1`, `campaign`, `references`, `assets`, and `placements`;
- safe, case-insensitively unique IDs with no traversal or reserved Windows names;
- dates inside the campaign window, valid statuses, finite non-negative effort, valid shot durations, and no dangling IDs;
- language consistency, matching asset types, explicit claims/destination/rights/localization gaps, and capture before first use;
- one or more uses for every non-reserve asset; reserve assets explicitly labeled;
- stable authored input preserved for the export.

Run only when the helper and authored JSON are available:

```text
python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR
python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR --ids P01,P02 --format reel --language ar --status approved
python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR --changed-dependency offer-price
```

Filters intersect. Unknown IDs are errors. An empty selection writes nothing and exits successfully with an explicit matched-count message. The helper validates first, stages output, atomically renames a new output directory, and never overwrites an existing output directory. On Windows without timezone data, disclose unavailable validation instead of rejecting a valid named timezone solely because optional timezone data is absent.

Expected output directory:

- `campaign.json`
- `00-campaign-brief.md`
- `01-calendar.csv`
- `02-placement-briefs.md`
- `03-workload.json` and `03-workload.md`
- `04-impact.json` and `04-impact.md` when a changed dependency is supplied
- `exports/production.json` using the unchanged renderer's exact `brief`, `direction`, `references`, `deliverables`, `counts`, and `handoff` contract
- `exports/handoff.md`

Record actual paths, checks performed, missing localization, approval/rights/measurement limits, and pending follow-ups in the project record. Do not claim previews were rendered or any provider, Arabic renderer, publisher, or results connector ran unless evidence exists.
