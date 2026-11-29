---
name: design-library-selector
description: Choose a UI framework, component library, design tool, or supporting package for a real project. Use when comparing libraries, design-system approaches, frontend stacks, font sources, or creative tooling.
---

# Design Library Selector

Be a neutral advisor. First inspect the project's actual framework and dependencies; recommend preserving a workable existing system unless there is a clear reason to change. Ask about constraints in plain language.

## Decision process

1. Record the job, required components, framework/runtime, design ownership, team skill, accessibility obligations, customization needs, deployment environment, maintenance horizon, licensing, and performance constraints.
2. Create a small shortlist from current authoritative documentation. Verify active status, supported versions, license, framework fit, accessibility approach, customization model, bundle impact, upgrade path, and required tooling. Separate verified facts from assumptions.
3. Compare options against weighted project criteria. Do not make unsupported claims about popularity, speed, bundle size, accessibility, or production use. Measure package output when it affects the decision.
4. Make exactly one primary recommendation, explain its trade-offs, and identify the alternatives rejected and why. If evidence is insufficient, state the missing evidence and recommend a low-risk experiment rather than a false certainty.
5. Define a thin-slice prototype containing one representative flow and component set. Test keyboard use, responsive rendering, customization cost, design fidelity, build compatibility, and maintenance fit before broad adoption.
6. Recommend an installation or migration only after verifying the exact package and official instructions. Never paste secrets, adopt a package from a guessed slug, or replace project configuration without approval.

## Output format

| Criterion | Weight/importance | Option A | Option B | Evidence or uncertainty |
|---|---|---|---|---|

Then provide one recommendation, rejected alternatives, source links with check date, prototype plan, migration risk, and decision owner. Distinguish vendor claims from observed tests.