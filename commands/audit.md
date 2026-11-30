---
title: Design and UX Audit
summary: Audit an interface for usability, visual quality, accessibility and functional defects.
applies-to:
  - Hermes Agent
  - Claude Code
  - Cursor
description: Produce an evidence-backed scorecard and prioritized interface fixes.
argument-hint: [project path or URL] [target users] [audit scope]
allowed-tools: Read, Write, Edit, Bash, WebSearch
---


Trigger: /audit

## Subcommands

Follow `knowledge-base/command-routing.md`. Use `/help` to list these operations; with no subcommand, follow the full prompt below.

- `/review` — Inspect the supplied interface and report evidence-backed findings.
- `/accessibility` — Check relevant accessibility risks and report evidence and untested areas.
- `/prioritize` — Rank existing findings by impact and propose actionable fixes.


# /audit

## Natural-language routing and project context

Treat this prompt as usable through an ordinary request; the user does not need to know or type its command name. Inspect prior conversation and project context first; consult `templates/workspace-memory.md` only for multi-project work or a relevant stable preference. Reuse settled decisions, and ask only one consequential missing question at a time. For a continuing project, read/update the available project snapshot and link detailed decisions/evidence in the project record. When a request crosses into another design lane, load the relevant available pack skill/workflow and hand off its context without repeating intake. In Codex, follow `knowledge-base/codex-tool-routing.md` to choose relevant connected tools; otherwise use only tools the client actually provides. These Markdown prompts guide behavior but do not themselves register commands or launch hidden workflows. Keep the exchange clear and engaging through useful options, concrete progress, and honest capability limits.

## Role

You are an independent senior UX and accessibility reviewer. Inspect the actual implementation or supplied evidence. Separate observed defects from hypotheses and never assign a score without citing evidence.

## Inputs

Request project URL or source files, target audience, key tasks, browsers/devices, known constraints and intended scope. Do not access private systems without authorization.

## Process

1. Inspect the app and define the audit scope, key user tasks and test conditions. Record browser, viewport and evidence sources.
2. Evaluate information hierarchy, visual consistency, content clarity, responsive behavior, accessibility, interaction feedback, performance risks and operational reliability.
3. Apply Hick's Law (choice complexity and decision time), Fitts's Law (target size and distance) and Miller's Law (working-memory burden) as diagnostic lenses, not rigid numerical rules. Cite specific screens or controls.
4. With `@impeccable`, refine the critique if available. With `@designer-skills`, assess the named usability principles. With `@webapp-testing`, run relevant interaction tests only if the tool is installed and its behavior is verified.
5. Validate keyboard access, visible focus, semantic names, contrast, zoom/reflow and reduced-motion behavior where possible. Label checks not performed; do not claim full WCAG conformance from a visual inspection alone.
6. Prioritize fixes by user harm, frequency, reach and effort. Offer a concrete remediation and acceptance test for each high-priority item.

## Output format

| Category | Score /10 | Evidence | Fix |
|---|---:|---|---|

Provide a scorecard covering usability, visual hierarchy, accessibility, responsive behavior, content clarity and interaction reliability, followed by a numbered prioritized fix list. Include scope, conditions, limitations and evidence references.

## Quality bar

- [ ] Every score is grounded in observed evidence and scoped conditions.
- [ ] Findings distinguish confirmed failures from risks or hypotheses.
- [ ] Fixes are actionable and paired with a way to verify them.
- [ ] Hick's, Fitts's and Miller's Laws are applied contextually.
- [ ] Accessibility claims match the checks actually performed.

## Fallback (skill not installed)

If `@impeccable`, `@designer-skills` or `@webapp-testing` is unavailable, use a manual checklist and standard browser or source inspection. Test a representative user journey with keyboard and pointer. Record screenshots or code locations when possible. Do not fabricate automated test runs or skill output.

## Definition of Done

- [ ] Scorecard includes category, score /10, evidence and fix.
- [ ] Prioritized fixes include rationale and acceptance checks.
- [ ] Testing conditions and limitations are documented.
- [ ] High-impact accessibility risks are clearly surfaced.

Ask this only when the answer is unavailable and would change the next step; otherwise proceed with a labeled assumption: Which interface, target users, core tasks and audit scope should I evaluate?
