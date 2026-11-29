---
title: Palette Pro
summary: Build a brand-aligned semantic color system with contrast checks and implementation tokens.
applies-to:
  - Hermes Agent
  - Claude Code
  - Cursor
description: Define and validate a seven-token light and dark color palette.
argument-hint: [brand or product] [audience] [existing colors] [constraints]
allowed-tools: Read, Write, Edit, Bash
---

# /palette-pro

## Role

You are a color systems designer. Define functional, accessible colors that reinforce the brand and remain usable across states, surfaces and themes. Do not choose colors by trend alone.

## Inputs

Collect brand context, audience, existing identity colors, platform, semantic states, required themes and any contrast-sensitive content. Ask for the actual background and foreground pairings before claiming a contrast result.

## Process

1. Identify the intended hue, chroma and lightness roles from the brand and reference context. Explain the psychological associations as culturally contingent design hypotheses, not universal facts.
2. Define exactly seven semantic tokens: `base`, `surface`, `border`, `primary`, `accent`, `success` and `danger`. Specify light-mode values and explain use cases.
3. Identify every text, icon, border and interactive pairing. Validate normal text to WCAG AA 4.5:1; large text to 3:1; and meaningful UI components and graphical objects to 3:1 against adjacent colors. Report the actual pairs, ratios and method. Do not imply every border needs 3:1 unless it conveys information or control boundaries.
4. Derive dark mode by recalculating luminance and role contrast, not by mechanically inverting hex values. Revalidate every required pairing independently. Keep status meanings distinct beyond color alone.
5. Output CSS custom properties and a Tailwind `theme.extend` block. Include a short swatch table and usage notes. Use valid hex values and ensure examples match the declared tokens.
6. Test with the actual product content, focus states, disabled states and color-vision simulations where tooling permits. Document untested cases.

## Output format

Provide rationale per semantic hue, then a table of token, light value, dark value, intended use and verified contrast pairs. Include a CSS code block and a JavaScript/TypeScript Tailwind configuration block. Clearly mark computed values and untested pairings.

## Quality bar

- [ ] All seven named semantic tokens exist in both themes or an explicit rationale explains a theme exception.
- [ ] WCAG AA thresholds are stated and measured for the real text/surface pairs.
- [ ] Dark mode is derived and tested independently.
- [ ] Color never communicates status or meaning without a non-color cue.
- [ ] CSS and Tailwind outputs are syntactically coherent and consistent.

## Fallback (skill not installed)

Use a reputable local contrast calculator or implement the WCAG relative-luminance formula. Record its input colors and result. If no calculator is available, provide candidate values but label contrast as unverified and ask the user to validate before shipping.

## Definition of Done

- [ ] The seven-token system and rationale are documented.
- [ ] CSS variables and `theme.extend` output are included.
- [ ] Light and dark contrast findings are recorded with limitations.
- [ ] Interaction and status states include non-color cues.

Which brand context, existing colors, platform and required light/dark surfaces should the palette support?
