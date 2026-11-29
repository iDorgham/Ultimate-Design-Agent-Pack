---
title: How to Use Impeccable
summary: Verify the installed Impeccable command surface and use its refinement concepts safely.
applies-to:
  - Hermes Agent
  - Claude Code
  - Cursor
---

# How to Use Impeccable

The supplied brief describes a 24-command toolkit and mentions groups such as bolder, quieter, typeset and audit. It does not provide the exact command names or behaviors. Verify the installed skill's own help output before invoking any specific command; do not infer slash-command syntax from category labels.

## Install

Check `knowledge-base/master-skill-index.md` and obtain the official source and installation instructions from the maintainer. The manifest's `TODO/VERIFY-impeccable` entry is intentionally not runnable. Inspect permissions and supported agent integrations before installing.

## First run

1. Open a disposable branch or duplicate screen.
2. Ask the skill to list its available commands and help text.
3. Choose a narrowly scoped refinement and record the original state.
4. Review proposed changes before applying them; run visual and accessibility checks afterward.

## Common recipes

The following are task recipes, not asserted command names. Map each to an installed command only after checking its help.

| Group | Recipe | Review question |
|---|---|---|
| Bolder | Increase one purposeful focal contrast or scale relationship. | Does the change strengthen the message without overwhelming content? |
| Bolder | Make the primary action more distinguishable. | Is it clearly the primary action for the intended task? |
| Bolder | Replace generic hero decoration with a relevant visual. | Does the image convey real product or brand meaning? |
| Bolder | Create stronger section rhythm. | Does the page remain coherent across breakpoints? |
| Bolder | Clarify active navigation. | Is state conveyed accessibly beyond color alone? |
| Bolder | Improve hierarchy between title and supporting copy. | Can users scan the page quickly? |
| Quieter | Remove redundant decoration. | Is meaning preserved after removal? |
| Quieter | Reduce competing accent colors. | Are important states still differentiated? |
| Quieter | Simplify dense card surfaces. | Is the information hierarchy still clear? |
| Quieter | Reduce unnecessary motion. | Are state changes still understandable? |
| Quieter | Normalize inconsistent shadows. | Does elevation still signal layering? |
| Quieter | Refine empty space around content. | Does spacing support grouping rather than hide content? |
| Typeset | Tune heading scale. | Does the scale work on mobile and desktop? |
| Typeset | Improve body measure and line height. | Is long-form reading comfortable? |
| Typeset | Select a complementary display/text pairing. | Are licensing and language coverage verified? |
| Typeset | Clarify labels and metadata. | Are labels distinguishable without excessive size reduction? |
| Typeset | Align numerals in data displays. | Are quantities easy to compare? |
| Typeset | Improve responsive wrapping. | Do headings avoid clipping and awkward breaks? |
| Audit | Check keyboard and focus behavior. | Can every task be completed without a pointer? |
| Audit | Check contrast and semantic labels. | Are non-text controls perceivable and named? |
| Audit | Review responsive layout. | Does content order match task priority? |
| Audit | Inspect interaction feedback. | Do users understand pending, success and failure states? |
| Audit | Review repeated components. | Are visual differences meaningful and consistent? |
| Audit | Rank the top defects. | Does each finding cite evidence and a testable fix? |

## Troubleshooting

If a command is unavailable, check the tool's own help, installed version and agent integration. Do not run guessed commands. If a refinement degrades brand fit, revert it and provide the approved references and constraints. If audit output has no evidence, treat it as a hypothesis and verify manually. Use `commands/audit.md` as a tool-independent fallback.
