---
title: Social Media Automation — 4 Steps
summary: Plan a human-reviewed social publishing system with safe automation and monthly learning.
applies-to:
  - Hermes Agent
  - Claude Code
  - OpenAI Codex
  - Cursor
---

# Social Media Automation — 4 Steps

Carry source facts, creative decisions, rights, review status, and the authorized publication owner in `templates/project-record.md`. Apply the approved `templates/brand-dna-record.md` and `knowledge-base/brand-dna-application.md` when present. See `workflows/production-routing.md` for the campaign skill route and `knowledge-base/art-direction.md` for creative exploration. In Codex, use `knowledge-base/codex-tool-routing.md` to select connected analytics/design tools; keep drafts, approval requests, scheduling, and publishing as distinct steps.

## Step 1: Setup and guardrails

**Goal:** Define channels, audience, objectives and publishing permissions. **Actions:** Record brand voice, accessibility rules, approval owners, platform policies, credential boundaries and escalation cases. Use official integrations and least-privilege access. **Prompt to paste:** “Create a channel-by-channel operating brief and approval matrix from the information supplied. Flag policy or permission gaps.” **Exit criteria:** Owners approve the brief, access is authorized and no credentials are embedded in content files.

## Step 2: Content creation pipeline

**Goal:** Produce channel-ready content from approved sources. **Actions:** Maintain an editorial calendar; create original copy and asset briefs; verify claims, rights, alt text, links and format limits; route drafts for human approval. **Prompt to paste:** “Turn these approved source facts into platform-specific draft posts. Preserve factual meaning, mark claims needing verification and include accessible descriptions.” **Exit criteria:** Drafts are reviewed, rights are checked and scheduled content is explicitly approved.

## Step 3: Automation and publishing

**Goal:** Automate repeatable tasks without unsafe unattended publication. **Actions:** Configure supported queues, reminders and analytics capture; test with a private or draft item; preserve human approval for sensitive announcements and replies. Document failure alerts, rollback and access revocation. **Prompt to paste:** “Design an automation flow that drafts, validates, requests approval and publishes only after an authorized human action.” **Exit criteria:** Test run is logged, permissions are confirmed and failure handling works.

## Step 4: Monthly review

**Goal:** Improve editorial decisions from evidence. **Actions:** Review reach, engagement, conversions and moderation issues against objectives; compare like-for-like periods; record uncertainty and experiments. **Prompt to paste:** “Summarize this month's supplied metrics, separate correlation from causation and propose three testable content changes.” **Exit criteria:** Findings, experiment owners and next review date are agreed.

## Arabic copy

When a campaign or caption must be in Arabic, use the pinned Arabic skill listed in the [master skill index](../knowledge-base/master-skill-index.md#language-and-copy). Pass the approved brand voice, speaker, audience, market, register, terminology and campaign facts into it. Keep artwork copy, captions, CTAs, dialogue, subtitles and alt text as separate outputs. Before delivery, review rendered Arabic for shaping, RTL order, mixed-direction names and prices, wrapping and phone readability. Record the skill version and commit in the project record.
