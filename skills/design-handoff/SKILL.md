---
name: design-handoff
description: Prepare a design or frontend implementation for review, production, or transfer to another designer/developer. Use for design specs, asset packages, token documentation, QA notes, or release handoffs.
---

# Design Handoff

Make the next person's job clear. Inspect the actual deliverables and project structure. Ask who will receive the work, what tools/formats they use, and what decision or release follows. Never claim a file exists until verified.

## Handoff workflow

1. Confirm approved direction, scope, recipient, source-of-truth location, required formats, ownership, deadline, accessibility expectations, and unresolved decisions.
2. Inventory source, assets, components, tokens, exports, fonts, licenses, responsive variants, content, and dependencies. Identify missing, duplicate, obsolete, or unlicensed items.
3. Document behavior, not just appearance: states, interaction triggers, keyboard/focus behavior, breakpoints, content rules, empty/loading/error/success states, validation, reduced motion, and edge cases.
4. Prepare files with consistent naming and formats. Keep editable source separate from flattened previews. Include usage notes, export settings, color/type tokens, dimensions, safe areas, and attribution where relevant.
5. Compare delivered artifacts with the approved brief. Open/render key files, test representative routes/states, validate links, contrast claims, and responsive behavior within scope.
6. Write an honest QA summary: what was tested, environment, evidence, known limitations, blockers, owner, and next action. Do not imply an untested design is production-ready.

## Suggested manifest

| File | Purpose | Editable? | Format/version | Owner or license | Verified |
|---|---|---|---|---|---|

## Finish

Deliver a short read-me-first note, actual paths/links, decision log, verification summary, and ordered open issues. Confirm the recipient can locate and use the source of truth. Ask one specific handoff question only if it blocks delivery.