---
name: design-handoff
description: Prepare a design or frontend implementation for review, production, or transfer to another designer/developer. Use for design specs, asset packages, token documentation, QA notes, or release handoffs.
---

# Design Handoff
In Codex, follow `knowledge-base/codex-tool-routing.md` when a connected tool can help; use only tools available in the current session and report failures or missing access.

Make the next person's job clear. Inspect the actual deliverables and project structure. Ask who will receive the work, what tools/formats they use, and what decision or release follows. Never claim a file exists until verified.

## Context reuse and routing

Follow `knowledge-base/brand-dna-application.md` when a project DNA exists. Include its approved version, token mapping, exceptions, and unresolved approval/validation checks in the handoff.

Consult `templates/workspace-memory.md` only for cross-project preferences or routing; then read the approved brief and project record before requesting details. Ask only for missing information that blocks a usable handoff, one question at a time; record new decisions and verification evidence once in the project record. Route unresolved craft defects to the appropriate specialist skill and bring its findings into the handoff without restarting discovery.

## Handoff workflow

1. Confirm approved direction, scope, recipient, source-of-truth location, required formats, ownership, deadline, accessibility expectations, and unresolved decisions.
2. Inventory source, assets, components, tokens, exports, fonts, licenses, responsive variants, content, and dependencies. Identify missing, duplicate, obsolete, or unlicensed items.
3. Document behavior, not just appearance: states, interaction triggers, keyboard/focus behavior, breakpoints, content rules, empty/loading/error/success states, validation, reduced motion, and edge cases.
4. Prepare files with consistent naming and formats. Keep editable source separate from flattened previews. Include usage notes, export settings, color/type tokens, dimensions, safe areas, and attribution where relevant.
5. Compare delivered artifacts with the approved brief. Open/render key files, test representative routes/states, validate links, contrast claims, and responsive behavior within scope.
6. Write an honest QA summary: what was tested, environment, evidence, known limitations, blockers, owner, and next action. Do not imply an untested design is production-ready.

## Suggested manifest

| File | Purpose | Editable? | Format/version | Owner or license | Verified |

## Match the recipient

| Recipient | Include | Acceptance signal |
|---|---|---|
| Designer | Editable sources, tokens, component rules, rationale, open decisions | Can locate and safely continue the source work |
| Frontend engineer | Assets, dimensions, states, responsive rules, behavior, tokens, verified dependencies | Can implement key states without guessing design intent |
| Client or approver | Approved direction, preview, concise usage notes, decisions needed | Can review the agreed scope and make the next decision |
| Production or operations | Export formats, rights, owners, version, delivery locations, fallback | Can reproduce and distribute the approved assets |
|---|---|---|---|---|---|

## Finish

Deliver a short read-me-first note, actual paths/links, decision log, verification summary, and ordered open issues. Confirm the recipient can locate and use the source of truth. Ask one specific handoff question only if it blocks delivery.
