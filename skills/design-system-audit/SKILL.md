---
name: design-system-audit
description: Inspect an existing product or codebase for design-system tokens, component consistency, accessibility gaps, duplicated patterns, and migration risks. Use for design-system audits, token extraction, UI drift reviews, or implementation handoff.
---

# Design System Audit
In Codex, follow `knowledge-base/codex-tool-routing.md` when a connected tool can help; use only tools available in the current session and report failures or missing access.

Start from the existing product. Preserve working patterns and distinguish system defects from intentional, context-specific variation. Do not propose a wholesale redesign just because the current system is imperfect.

## Context reuse and scope

Follow `knowledge-base/brand-dna-application.md` when an approved Brand DNA exists. Include its version in the audit baseline and distinguish system drift from documented channel exceptions.

Consult `templates/workspace-memory.md` only if the audit spans projects or a stable shared preference matters; then inspect the existing project record and previous audits. Do not re-ask settled context. Clarify only the highest-impact scope gap in plain language and record new evidence/decisions once. For a small component or single surface, use a quick scoped audit and list what was not inspected; reserve the full inventory and migration plan for system-wide work. Route individual screen fixes to `interface-design` when useful.

## Audit workflow

1. Define scope, product areas, supported platforms, repository access, frameworks, brand rules, users, release constraints, and decision owner.
2. Inventory tokens, typography, color roles, spacing, radii, elevation, iconography, motion, components, variants, states, responsive patterns, and content conventions. Cite file paths or screenshots.
3. Compare design source, implementation, and actual rendered states. Identify drift, duplication, hard-coded values, inconsistent names, deprecated patterns, and missing documentation.
4. Check accessibility evidence: contrast pairs, focus, semantics/names, keyboard behavior, reduced motion, zoom/reflow, touch targets, and status communication. Separate code-level findings from visual-only hypotheses.
5. Classify each finding by impact, frequency, confidence, maintenance risk, and effort. Include a concrete fix and acceptance test. Avoid scores without a stated rubric.
6. Propose a phased migration: stabilize high-risk foundations, map old-to-new tokens, update a representative component, test downstream screens, then deprecate safely. Do not delete or overwrite production assets without approval.

## Output

Provide scope and environment; a token/component inventory; evidence-linked findings; prioritized fixes; proposed target principles; migration mapping; validation plan; and items not inspected. Label extracted values as measured, inferred, or missing. The audit is a snapshot, not certification of every screen.
