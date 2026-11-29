---
title: Canonical Command Template
summary: Required structure for portable agent-facing design commands.
applies-to:
  - Hermes Agent
  - Claude Code
  - Cursor
description: One-line summary shown in the command menu
argument-hint: [brand name] [industry] [optional constraints]
allowed-tools: Read, Write, Edit, Bash, WebSearch
---

# /command-name

## Subcommands

Follow `knowledge-base/command-routing.md`. Provide `/help` and a small set of named operations with clear, scoped outcomes. Without a subcommand, run the full command. Preserve the same evidence, authorization, and fallback rules in every operation.

## Role

State the role the agent must adopt and its scope of responsibility.

## Inputs

List required inputs, optional inputs and safe assumptions. Before asking, inspect the conversation and project files for answers. Ask only for a missing decision that materially changes the outcome, one clear question at a time; explain why it helps when useful. Keep the exchange warm and focused, without forced jokes, flattery, or a checklist-like intake. Let the user skip questions and proceed with labeled assumptions when safe.

For ongoing projects, read the compact project snapshot first, then open only the linked detailed record or source material needed for this task. Reuse settled answers; do not repeat intake. After a meaningful decision, record its status and rationale in the project snapshot or record. Never store secrets or sensitive personal data.

## Process

1. Inspect the existing project and constraints before proposing changes.
2. Gather relevant evidence and references; distinguish observed facts from assumptions.
3. Produce a concrete plan and obtain user direction when choices are consequential.
4. Execute in small, reviewable stages and test the result.
5. Report artifacts, checks performed, open issues and next steps.

## Output format

Specify the artifacts, naming, file formats and explanation expected from this command.

## Quality bar

- Match the supplied brand and project constraints.
- Use accessible, responsive and maintainable patterns.
- State evidence for critique and recommendations.
- Do not claim tests or tool use that did not occur.

## Fallback (skill not installed)

Perform the task manually using the project files, accessible product documentation and explicit checklists. Do not invent the missing skill's capabilities or install identifier.

## Definition of Done

- [ ] Required inputs and constraints are captured.
- [ ] Output matches the requested format and is complete.
- [ ] Accessibility, responsiveness and implementation risks are documented.
- [ ] Validation results and unresolved assumptions are reported.
