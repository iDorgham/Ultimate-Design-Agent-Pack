# Campaign planner reference

`templates/plan-campaign.py` is a deterministic Python 3.9+ validator and export helper for an **already authored** campaign JSON. It connects a marketing brief, dated calendar, placement briefs, effort estimates, localization bookkeeping and a backward-compatible production export. It does not invent strategy, dates, copy, evidence, assets, approvals or provider results.

The helper uses only the Python standard library. It does not generate images or videos and it does not contact a provider, analytics system or publishing platform.

## CLI

Run from the pack root and always choose a new output directory:

```text
python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR
python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR --ids P01,P02 --format reel --language ar --status approved
python templates/plan-campaign.py CAMPAIGN_JSON OUTPUT_DIR --changed-dependency offer-price
```

Filters intersect. `--ids` is a comma-separated list of placement IDs and unknown IDs are errors. `--format` accepts `image`, `carousel`, `reel` or `story`. `--status` accepts `draft`, `review`, `approved` or `blocked`. `--language` matches a requested language in `placements[].languages`; it does not silently translate or require a copy entry. `--changed-dependency` creates the advisory impact report for a safe dependency ID.

If validation succeeds but no placement matches, the command prints:

```text
Matched placements: 0; no files written.
```

No output directory is created in that case. A non-empty selection is validated and staged in a sibling temporary directory, then renamed into place. An existing output directory is rejected and is never overwritten. Authored IDs and the input source are preserved; `campaign.json` is a deterministic JSON representation of the full source.

If a Windows runtime lacks optional timezone data, the helper discloses that named-timezone validation is unavailable and accepts the timezone rather than rejecting a valid named timezone solely because that optional data is missing. On runtimes with timezone data, an unrecognized named timezone is rejected. The fixture uses `Africa/Cairo`.

## Fixed input shape

The source JSON has these top-level fields:

- `schema_version`: currently `1`.
- `campaign`: `id`, `title`, ISO `start_date` and `end_date`, named `timezone`, unique `languages`, Markdown `brief` and `direction`, `objective`, `audience`, `offer`, `cta`, `destination`, `kpi`, `assumptions` and `capacity`.
- `references`: reference IDs mapped to Markdown descriptions. These retain the standalone renderer's reference shape.
- `assets`: authored production deliverables in the renderer shape (`id`, `type`, `title`, `purpose`, `format`, `shots`, and for video `seconds` and `edit`) plus `session_id`, `capture_minutes`, `design_minutes` and symbolic `dependencies`.
- `placements`: `id`, `date`, `channel`, `format`, `title`, `purpose`, `audience`, `message`, `proof`, `cta`, `destination`, ordered `asset_ids`, `languages`, `status` and `dependencies`; optional `copy` maps language tags to authored text.

IDs are portable path identifiers beginning with a letter, are case-insensitively unique within their domain and cannot be path traversal or reserved Windows names. Dates must be within the campaign window. Multiple placements on one date are valid. Effort values must be finite and non-negative. Video shot durations must be finite and positive and must sum to the asset's declared duration.

Placement coverage is checked as follows:

- An `image` placement references exactly one image asset.
- A `reel` placement references exactly one video asset.
- A `carousel` or `story` references one or more image assets.
- Every asset is used at least once or explicitly marked `reserve: true`; reserves are not counted as scheduled production.
- A captured asset's session cannot occur after its first placement use.
- Reference, asset and session IDs must resolve.
- Placement and copy languages must be declared and consistent. Missing copy/localization remains a reported gap.
- Empty claims, CTAs or destinations are allowed only as explicit empty strings; they are never silently treated as approved content.

## Output files

A non-empty export contains:

1. `campaign.json` — full authored source.
2. `00-campaign-brief.md` — objective, audience, offer, claim/evidence notes, KPI details, assumptions, direction and an approved Brand DNA reference when one is supplied.
3. `01-calendar.csv` — selected placements in date/ID order with date, ID, channel, format, title, languages and approval state.
4. `02-placement-briefs.md` — selected placement intent, message/proof, CTA/destination, assets, dependencies, statuses and localization gaps.
5. `03-workload.json` and `03-workload.md` — placements by format, still-image uses, finished-video uses, unique image/video assets, localized still-artboard uses, deduplicated capture/design estimates, session allocation, capacity warnings and missing localization.
6. `04-impact.json` and `04-impact.md` when `--changed-dependency` is supplied — directly or asset-propagated affected placements, affected assets and language variants, approved items needing re-review, and an explicit statement that authored approvals were not mutated.
7. `exports/production.json` — selected unique assets projected to the unchanged renderer's exact `brief`, `direction`, `references`, `deliverables`, `counts` and `handoff` contract. Only references needed by selected shots are included, while all selected shots are retained.
8. `exports/handoff.md` — selected counts, actual relative output paths, assumptions, production steps, localization gaps, approval/rights/measurement limits and pending follow-ups.

The production export is accepted by the existing standalone renderer without modifying that renderer:

```text
python templates/render-production.py OUTPUT_DIR/exports/production.json NEW_RENDER_DIR
```

The campaign planner itself does not claim that the renderer has been run or that any preview exists.

## Python API

Because the filename contains a hyphen, load it with `importlib.util` when using it as a module. The main callable surface is:

- `validate_campaign(campaign) -> list[str]` — return all schema and cross-reference errors without mutating the object.
- `validation_warnings(campaign) -> list[str]` — return disclosures such as unavailable timezone validation.
- `load_campaign(path) -> dict` — read UTF-8/UTF-8-BOM JSON and raise `CampaignError` when validation fails.
- `select_placements(campaign, ids=None, format_name=None, language=None, status=None) -> list[dict]` — apply intersecting filters and return date/ID order; unknown IDs raise `SelectionError`.
- `export_campaign(campaign, destination, placements, changed_dependency=None)` — atomically export an already validated selection; existing destinations raise `CampaignError`.
- `plan_campaign(source, destination, ids=None, format_name=None, language=None, status=None, changed_dependency=None) -> (count, warnings)` — load, validate, select and export.
- `main(argv=None) -> int` — CLI entry point.

`CampaignError` and `SelectionError` are raised before staging output for invalid source data, unsafe filters, invalid dependency IDs or existing destinations.

## Fixture and limitations

`examples/restaurant-campaign.json` is a fictional Cairo restaurant acceptance fixture for December 2026. It deliberately labels its business facts, copy, price, destination, capacity, effort estimates and scheduling choices as fictional assumptions. It contains 24 placements: 8 images, 4 three-image carousels, 4 distinct finished-video uses and 8 three-frame Story sequences. The workload therefore reports 44 still-image uses and 4 finished-video uses. English copy is authored for bookkeeping; Arabic is requested in the language arrays and is reported as pending localization rather than claimed as final localized artwork.

The planner does not prove creative quality, real venue access, likeness or property releases, menu or price accuracy, offer availability, translation quality, production feasibility, KPI baseline/target, provider behavior or publication success. Capacity warnings are estimates only. The `proof` fields are authored notes, not external evidence. Rights, approvals and measurement must be resolved by the project owner before generation or publication.
