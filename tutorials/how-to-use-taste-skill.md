---
title: How to Use Taste Skill
summary: Apply art direction and visual critique with an explicit human-reviewed browser loop.
applies-to:
  - Hermes Agent
  - Claude Code
  - Cursor
---

# How to Use Taste Skill

`@taste-skill` is a supplied canonical identifier, but the exact package source and interface were not provided. Verify installation instructions and available features with the maintainer. Do not treat the examples below as guaranteed skill commands.

## Install

Review `knowledge-base/master-skill-index.md`. Obtain the verified registry source from the skill maintainer and check agent compatibility, access scope and update behavior. The `TODO/VERIFY-taste-skill` string in the manifest is deliberately a placeholder and must not be executed.

## First run

Provide the actual page or source, audience, brand direction, task goals and 2–5 references. Ask for a critique that describes observed composition, typography, contrast, content density and interaction patterns. Separate those observations from suggested changes. Generate at least two distinct design directions before implementation; ask the user to select one.

## Common recipes

**Art direction:** “Describe the visual properties in these references and identify which principles can transfer without copying their exact expression. Propose two distinct directions for our audience.”

**Redesign mode:** “Audit the existing experience and preserve its successful user tasks. Identify high-impact defects with screenshot or source evidence. Propose a replacement hierarchy and request approval before rewriting.”

**Browser self-check loop:** Open the implemented page at agreed desktop and mobile widths. Inspect the initial viewport and key flows, test keyboard navigation, focus and visible state, check actual text and control contrast, then record defects and retest fixes. If a browser tool is unavailable, state that visual browser checks remain unperformed and provide reproducible manual steps.

**Specific critique:** “Which element is least consistent with the approved direction? Cite its location, explain the mismatch and propose one testable alternative.”

## Troubleshooting

If the skill is not installed, use `commands/brand-master.md` and the manual critique steps above. If feedback is vague, ask for element-level evidence and a concrete fix. If the page differs by viewport, capture each target width and verify responsive order. Do not report browser testing, accessibility conformance or reference validation unless those checks were actually performed.
