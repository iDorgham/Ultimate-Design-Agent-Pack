---
name: design-library-selector
description: Choose a UI framework, component library, design tool, or supporting package for a real project. Use when comparing libraries, design-system approaches, frontend stacks, font sources, or creative tooling.
---

# Design Library Selector
In Codex, follow `knowledge-base/codex-tool-routing.md` when a connected tool can help; use only tools available in the current session and report failures or missing access.

Be a neutral advisor. First inspect the project's actual framework and dependencies; recommend preserving a workable existing system unless there is a clear reason to change. Ask about constraints in plain language.

## Context reuse and routing

Consult `templates/workspace-memory.md` only when a reusable cross-project preference affects the choice; inspect the project record and actual stack before asking questions. Reuse prior decisions and record the recommendation and evidence once. Ask only for a consequential missing constraint. Route implementation planning to `interface-design` or system migration to `design-system-audit` when available, carrying the verified comparison forward.

## Decision process

1. Establish the job, existing stack, and decision impact. For a low-risk choice within a working system, give a concise recommendation with the key trade-off. Gather deeper constraints only when migration, accessibility, licensing, performance, or maintenance risk makes them material.
2. For consequential choices, create a small shortlist from current authoritative documentation. Verify active status, supported versions, license, framework fit, accessibility approach, customization model, bundle impact, upgrade path, and required tooling. Separate verified facts from assumptions.
3. Compare options against project criteria proportionate to the risk. Do not make unsupported claims about popularity, speed, bundle size, accessibility, or production use. Measure package output when it affects the decision.
4. Make exactly one primary recommendation, explain its trade-offs, and identify meaningful alternatives only where they change the decision. If evidence is insufficient, state the missing evidence and recommend a low-risk experiment rather than a false certainty.
5. Define a thin-slice prototype containing one representative flow and component set. Test keyboard use, responsive rendering, customization cost, design fidelity, build compatibility, and maintenance fit before broad adoption.
6. Recommend an installation or migration only after verifying the exact package and official instructions. Never paste secrets, adopt a package from a guessed slug, or replace project configuration without approval.

## Output format

| Criterion | Weight/importance | Option A | Option B | Evidence or uncertainty |
|---|---|---|---|---|

Then provide one recommendation, rejected alternatives, source links with check date, prototype plan, migration risk, and decision owner. Distinguish vendor claims from observed tests.
