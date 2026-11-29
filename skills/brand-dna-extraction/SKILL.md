---
name: brand-dna-extraction
description: Extract an evidence-backed, machine-readable Brand DNA system from approved design files, website and social links, and marketing materials.
---

# Brand DNA Extraction
In Codex, follow `knowledge-base/codex-tool-routing.md` when a connected tool can help; use only tools available in the current session and report failures or missing access.

Turn a collection of approved brand evidence into one governed source of truth that creative, web, social, and marketing work can reuse. A Brand DNA record captures recurring rules, not a collage of every asset ever made. It is evidence-backed, versioned, and explicitly approved before it is used to generate or publish work.

## Context reuse and handoff

Use context reuse: read the current project snapshot and approved brand decisions before requesting material already supplied. Record source evidence, candidate rules, decisions, and open conflicts in the project record; keep the Brand DNA record as the canonical deliverable. Route positioning questions to Brand Strategy, token implementation to Visual Identity System, social application to Social Brand Kit, and output review to Design Critique without repeating intake.

## Intake and authority

1. Create a source register from supplied files and authorized URLs. Record source, owner, date, channel, access date, rights, and whether it was directly inspected. Never invent values from a URL that could not be accessed.
2. Classify each source by authority before extracting patterns:
   - **Tier 1 — official standard:** signed brand guide, approved logo package, approved design tokens, or owner-confirmed source file.
   - **Tier 2 — current approved execution:** live website, approved campaign, current social templates, product UI.
   - **Tier 3 — supporting evidence:** briefs, research, presentations, and stakeholder examples.
   - **Tier 4 — inspiration only:** competitors and references. These never define the brand.
3. Prefer Tier 1 over Tier 2, and flag Tier 1 conflicts for an owner rather than averaging them. A repeated Tier 2 pattern may be a useful hypothesis, but is not an approved rule.

## Extraction procedure

For each directly inspected source, collect observations for:

- Logo variants, clear space, minimum size, backgrounds, and misuse constraints.
- Color values and semantic roles; record sampled values as observations until a designer approves token values.
- Typography families, weights, hierarchy, casing, line length, spacing, scripts, and fallbacks.
- Grid, density, shape language, radii, borders, elevation, illustration, photography, icons, and motion.
- Writing voice, message hierarchy, vocabulary, claims, calls to action, and prohibited language.
- Channel-specific behavior: website components, social crops/templates, email, ads, packaging, and presentation.

Separate **observed fact**, **inference**, and **approved rule** in every field. Include a confidence level and source IDs. Do not infer font licenses, color contrast, legal permissions, account access, or brand approval from appearance alone.

## Canonical outputs

Start from `templates/brand-dna-record.md` and `templates/brand-dna.json`; validate the JSON structure against `templates/brand-dna.schema.json`. Produce both:

1. `brand-dna.md` — readable guideline with evidence and decisions.
2. `brand-dna.json` — the same approved values in a stable schema for agents, design tools, site code, and content templates.

The JSON must follow the supplied schema and contain `schemaVersion`, `brand`, `sources`, `principles`, `tokens`, `voice`, `channels`, `guardrails`, `confidence`, `approvals`, and `changeLog`. Use semantic tokens such as `color.brand.primary`, not only hex values. Keep source references by ID; do not embed secrets, credentials, private analytics, or copyrighted source files. Keep the Markdown and JSON records in sync; unknown values stay `null` or explicitly open, never guessed.

## Automation pipeline

1. **Collect:** inventory supplied files and authorized website, social, design-library, campaign, and marketing-data links. Record access limits and capture date. Do not attempt private pages or accounts without access and authorization.
2. **Normalize:** extract file metadata, text, palette and typography candidates, layout observations, imagery treatment, approved copy, and campaign metrics into a source register. For marketing data, retain platform, metric definition, date range, audience, spend/context, and attribution limits. Treat engagement and conversion as performance evidence, not proof of visual identity.
3. **Synthesize:** group repeated, high-authority observations into candidate principles and tokens. Separate invariant identity rules from channel adaptations and campaign-specific experiments. Detect conflicts and low-confidence fields; do not average conflicting official standards.
4. **Review:** an accountable brand owner accepts, rejects, or edits candidate rules. Human approval is required before a candidate becomes canonical.
5. **Distribute:** export the approved JSON to website tokens, social templates, creative briefs, and campaign checklists. Map each consumer field to a token or rule and include the DNA version in generated briefs. Preserve channel-specific exceptions rather than forcing identical layouts everywhere.
6. **Validate:** check representative web and social outputs against the approved rules, including readable contrast, crop/safe area, copy/claim accuracy, and source rights.
7. **Monitor:** compare new approved assets against the current DNA. Open a drift review when a recurring exception, new campaign system, or changed site identity appears; do not silently rewrite the master record.

## Governance and quality checks

- Assign a brand owner, technical owner, and review cadence.
- Version the record semantically: patch for clarified guidance, minor for a new approved channel or token, major for a changed identity direction.
- Treat access-controlled pages, unpublished designs, and analytics as private. Fetch only authorized material and store derived observations where possible.
- Preserve a human approval gate before publishing social content, paid campaigns, or modifying public website assets.
- Test generated work on representative web and social outputs. A conformity score may assist review but cannot replace a human decision or prove brand quality.

## Deliverables

Deliver the populated `brand-dna.md` and schema-valid `brand-dna.json`, source register, unresolved conflicts, proposed token set, channel rules, implementation/export map, approval status, and a drift-review schedule. Clearly mark fields that need inspection, measurement, owner approval, rights confirmation, or accessibility validation. Until the brand owner approves the record, label it `draft` and tell downstream creation skills to treat its values as candidates.
