---
title: Product Requirements — Hermes Design Pack
summary: Product goals, users, requirements and release criteria for the portable design toolkit.
---

# Product Requirements: Hermes Design Pack

**Status:** Working product definition, 29 November 2026. This describes the intended product; implementation and verification status are tracked in [the improvement plan](../plans/improvement-plan.md).

## Product and problem

People using AI agents for design need more than a prompt that produces an attractive first screen. They need a repeatable way to understand a brief, explore genuinely different creative directions, develop usable assets, critique the result and hand off the evidence. Generic style rules, disconnected prompts and unverified tool claims can make the result look polished while leaving important creative and production decisions unresolved.

Hermes Design Pack is a portable collection of agent-facing Markdown skills, prompts, workflows and practical references. It guides a designer, developer or small team through those decisions while preserving room for individual artistic judgment. The priority integration targets are Hermes Agent, Claude Code, OpenAI Codex, OpenCode and T3 Code with supported agent providers. It does not itself generate visual assets, run design applications, provide legal clearance or automatically orchestrate multiple agents.

## Users and jobs

| User | Job | Success signal |
|---|---|---|
| Independent creator or founder | Turn a business idea into a coherent brand or campaign. | Can choose a suitable route and receive a clear brief, distinct directions and usable handoff. |
| Product designer or frontend developer | Design or improve a real product flow. | Can carry task, states, design decisions and test evidence through implementation. |
| Design lead or contributor | Review, adapt and maintain the pack. | Can understand source provenance, validate the release inventory and reproduce checks. |

## Requirements

1. **Discover and route.** Provide a discoverable entry point and focused routes for brand identity, product interfaces and campaign content. Support small tasks without forcing full project intake.
2. **Brief and evidence.** Record objective, audience, constraints, facts, assumptions, references and decision owners. Distinguish observed evidence, interpretation and user preference; disclose unavailable evidence.
3. **Art direction.** For substantial creative work, explore at least two directions differentiated by idea and composition. Describe typography, color, imagery, motion, cultural context, accessibility and production tradeoffs as appropriate; avoid a mandatory house style.
4. **Craft and production.** Supply domain-specific guidance for strategy, identity, logos, interface behavior, social assets, accessibility, motion, critique and handoff. Fit output formats and production checks to the actual brief.
5. **Review and handoff.** Record findings by location, impact, priority, evidence, proposed change and retest. Identify source files, rights, recipient, checks performed, open issues and acceptance status. Do not claim a test, asset, user approval or compliance result without evidence.
6. **Installation and integrations.** Maintain a single source and release inventory, offer preview and non-destructive installation by default, and back up files before forced replacement. Plan native skills and commands for the five priority environments where supported and tested, while retaining portable copies and manual fallbacks. Treat T3 Code as a host whose behavior depends on the selected provider. Clearly distinguish current behavior, planned discovery and optional external dependencies.
7. **Research integrity.** Label AI-generated video notes as secondary and unverified until checked. Verify consequential technical, licensing and attribution claims against appropriate primary sources before making release claims.
8. **Maintainability.** Validate manifest coverage, required skill metadata, JSON and relative links; test installer behavior. Publish a known-limitations list and a prioritized plan.
9. **Focused command operations.** Provide discoverable, scoped subcommands and ordered sequences for portable command prompts, with natural-language alternatives and explicit host limitations. Preserve full-command behavior when no operation is selected.

## Quality and acceptance

- A reader can select a route, follow a shared project record through its stages, and identify actual deliverables and unresolved checks.
- Sample briefs demonstrate distinct visual directions and show expected handoffs without claiming they were tested or delivered.
- Installer previews and isolated installation tests match the manifest, preserve existing files by default, and back up forced replacements.
- Documentation distinguishes tested behavior from planned features and lists tested platforms and limitations.
- Professional quality is assessed through evidence and review against the brief, not a numeric promise or automated claim of legal or accessibility compliance.

## Scope and constraints

The current working pack provides portable, inspectable instructions and project-scope package generation intended for native skill discovery in Claude Code, Codex, Hermes, OpenCode, and T3 with a supported selected provider. Runtime discovery and invocation have not yet been verified. Adapter behavior and remaining evidence are tracked in the [compatibility plan](../plans/client-compatibility-plan.md), [implementation plan](../plans/client-integration-implementation-plan.md), and [verification plan](../plans/client-verification-plan.md). Automated browser/design-tool execution, user-scope integration, third-party skill installation and publishing integrations are outside the current implementation. External services, fonts, imagery and generated outputs may have their own availability, licensing and use conditions. The historical documents in `docs/source-material/` are project context, not instructions for present-day agent execution.

## Measurement and open questions

For a future pilot, record task completion, time to first usable brief, clarity of handoff and the number of review cycles using consenting participants and comparable tasks. No baseline or performance improvement is claimed today. Priorities still to validate include which agent integrations users actually need, which creative disciplines warrant deeper examples, and what evidence is sufficient for each delivery context.
