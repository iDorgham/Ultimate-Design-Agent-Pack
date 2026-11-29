---
title: Brand DNA Pipeline
summary: Transform approved brand evidence into a governed source of truth for web, social, and marketing creation.
applies-to:
  - Hermes Agent
  - Claude Code
  - OpenAI Codex
  - Cursor
  - OpenCode
---

# Brand DNA Pipeline — 7 Stages

Use `templates/brand-dna-record.md` for the review document, `templates/brand-dna.json` for the machine-readable record, and `templates/brand-dna.schema.json` for its contract. The approved pair is the source of truth. In Codex, follow `knowledge-base/codex-tool-routing.md` to find supplied assets, inspect authorized links/data, and carry evidence into suitable creation/validation tools. This workflow automates repeatable inspection, extraction, and packaging when suitable file, browser, design, or analytics tools are available; it does not assume every link can be fetched or every file can be parsed. Reserve interpretation, approval, and public publishing for accountable humans.

## 1. Register evidence

Collect supplied logos, guidelines, editable design files, screenshots, campaign assets, website/social URLs, and authorized marketing exports. Log owner, authority, capture date, access outcome, rights, and privacy classification. Keep competitors/inspiration separate from owned evidence.

**Exit:** each source has an ID, an authority tier, and either an inspection result or a specific access/format limitation.

## 2. Extract observations

Use available file readers, OCR, browser, design, or analytics tools. For each asset gather text/metadata, palette and type candidates, layout and imagery notes, recurring copy, channel, and campaign context. For metrics retain definitions and date windows. Keep raw evidence separate from conclusions; do not claim a linked page or inaccessible source was inspected.

**Exit:** observations link to their source IDs and unknown fields are explicit.

## 3. Resolve and propose

Cluster repeated observations, prioritizing Tier 1 sources. Produce candidate semantic tokens, principles, voice rules, and channel adaptations. Keep business positioning and performance results as context; a high-performing campaign may inform a test hypothesis but does not become a permanent brand rule by itself. Escalate contradictions to the brand owner.

**Exit:** every proposed rule has evidence, confidence, and a status.

## 4. Approve the DNA

Review the Markdown record and matching JSON with the brand owner. Approve canonical rules and exceptions; reject unsupported inferences. Validate the JSON against the schema, assign a version, and update both records together.

**Exit:** an approved `brand-dna.md` and `brand-dna.json` exist.

## 5. Distribute to creators

Map approved fields into website/design-system tokens, Figma or equivalent template variables, social creative briefs, marketing copy checks, and campaign checklists. Include the immutable DNA version in generated briefs and asset metadata. Report consumers that need manual mapping; do not claim integrations ran unless tools confirm it.

**Exit:** consumers refer to a specific approved DNA version.

## 6. Validate representative output

Review a web page, social post, and marketing asset against the DNA. Measure rather than assume contrast; test social crop/safe areas; confirm claims, links, accessibility copy, and rights.

**Exit:** findings, fixes, and retest results are logged.

## 7. Detect drift and refresh

On a monthly or campaign-close review, compare newly approved work with the DNA. Repeated approved exceptions create a change proposal—not an automatic edit.

**Exit:** no material drift remains unexplained, or a new approved version is issued.
