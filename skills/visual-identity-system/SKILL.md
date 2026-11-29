---
name: visual-identity-system
description: Define or refine brand and product tokens for color, typography, spacing, iconography, imagery, and motion. Use when creating guidelines, a token set, or a coherent system from approved art direction.
---

# Visual Identity System
In Codex, follow `knowledge-base/codex-tool-routing.md` when a connected tool can help; use only tools available in the current session and report failures or missing access.

Turn approved art direction into implementable rules. Inspect existing code, brand assets, languages, platforms, and constraints before introducing a new system. Ask focused questions in friendly language.

## Context reuse and staged scope

Follow `knowledge-base/brand-dna-application.md` when a Brand DNA record exists. Preserve approved semantic token names and version; treat proposed system changes as a reviewable change to the DNA.

Consult `templates/workspace-memory.md` only when work crosses projects or stable shared preferences apply; then read the approved direction and project record. Reuse settled decisions and ask only for a consequential gap. Record tokens, rationale, measurements, and open checks once. Start with the requested core (for example, color and type); treat icon, imagery, and motion extensions as optional unless the brief needs them. Route critique, accessibility, and implementation handoff to the relevant skills when available.

## System workflow

1. **Set purpose and scope.** Identify the product, audiences, contexts, locales, themes, surfaces, framework, current tokens, and outputs. Separate expressive brand colors from functional UI semantics.
2. **Extract evidence.** Analyze references and existing assets for hierarchy, contrast, type character, density, geometry, imagery, and motion. Record principles rather than copying compositions.
3. **Define tokens.** Specify semantic colors, type roles/scale, spacing/radii, elevation, borders, icon rules, imagery, and motion as needed. Document units, fallbacks, usage, and justified exceptions.
4. **Check accessibility and production.** Measure actual foreground/background pairs against WCAG 2.1 AA where applicable: normal text 4.5:1, large text 3:1, meaningful non-text UI generally 3:1 against adjacent colors. Include focus, disabled, error, success, and selected states. Use non-color cues. Check font licensing, script coverage, loading, fallback, legibility, reduced motion, and contrast of meaningful icons/borders.
5. **Prototype and govern.** Show representative components and responsive screens before rollout. Define naming, ownership, versioning, migration, and review criteria.

## Color and typography rules

- Derive light and dark themes independently; do not invert values mechanically.
- Report exact pairs and measured ratios when computed. Otherwise mark them unverified and do not claim compliance.
- Treat color psychology as a contextual hypothesis, not a universal fact.
- Use clear type hierarchy, script coverage, resilient fallbacks, readable line lengths, and content-aware responsive sizes. Never choose a typeface only because it is popular.
- Pair status color with text, icon, shape, or pattern.

## Deliverables

Provide a token table with role, value, use, theme, and validation status; typography and spacing scales; icon and motion rules; examples in the requested stack; governance/migration notes; and unresolved checks. Keep snippets consistent with declared tokens. Do not add dependencies or claim font rights without verification.
