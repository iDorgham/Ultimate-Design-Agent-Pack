---
title: How to Use Cook
summary: A cautious, tool-agnostic guide to verifying and applying the Cook skill identifier.
applies-to:
  - Hermes Agent
  - Claude Code
  - Cursor
---

# How to Use Cook

The supplied brief identifies `@cook` as a canonical skill name but provides no verified package owner or installation source. Do not run the placeholder command. Confirm the project's intended registry and inspect its official documentation before installation.

## Install

1. Check `knowledge-base/master-skill-index.md` for the current verification status.
2. Obtain the official install instructions from the skill maintainer or trusted registry.
3. Review package identity, permissions, supported agent and update behavior before installation.
4. Never execute `npx skills@latest add TODO/VERIFY-cook`; it is a deliberate marker, not a valid package.

## First run

Start with a bounded design task and reference assets. Define measurable checks before asking for refinement: hierarchy, contrast, responsive layout, interaction behavior and brand fit. Treat a quoted “99%” quality bar as an aspirational prompt, not a measurable promise. Ask the tool to propose changes and evidence rather than accepting an automatic rewrite.

## Common recipes

**Iterative landing-page critique:** “Review the supplied landing page against the approved audience and two reference observations. Identify the three highest-impact issues with element-specific evidence. Propose a second visual direction before changing code. After approval, implement in small steps and verify keyboard, mobile and contrast behavior.”

**Bounded time expectation:** Set a real deadline only when the user supplies one. Split work into stages with checkpoints; do not imply the agent runs for a guaranteed duration or continues in the background without confirmation.

**Review round:** Ask for a critique, select a subset of fixes, implement, then re-run the same acceptance checks so improvement can be compared.

## Troubleshooting

If installation fails, stop and verify the package source and agent compatibility; do not guess a package slug. If the skill is missing, use the manual prompt workflow in `commands/brand-master.md`. If output becomes generic, supply stronger references, real content and explicit constraints; ask for alternatives before code. If a check cannot be run, report it as unverified rather than claiming success.
