---
name: motion-craft
description: Design, implement, or review motion and micro-interactions in interfaces, including transitions, feedback, scroll effects, and reduced-motion behavior. Use when motion affects clarity, polish, hierarchy, or interaction quality.
---

# Motion Craft
In Codex, follow `knowledge-base/codex-tool-routing.md` when a connected tool can help; use only tools available in the current session and report failures or missing access.

Treat motion as functional communication, not decoration. Inspect the actual components, interaction model, and design system before adding effects. Ask what the motion should help the user notice, understand, or control.

## Context reuse and routing

Follow `knowledge-base/brand-dna-application.md` when the project has an existing Brand DNA. Apply approved motion, type, color, and reduced-motion rules, and document any proposed exception for review.

Consult `templates/workspace-memory.md` only when shared cross-project preferences affect motion; otherwise inspect the project snapshot and motion/system conventions first. Reuse approved timing and interaction decisions; ask only for consequential unknowns and record changes/evidence once in the project record. Coordinate with `interface-design`, `accessibility-audit`, and `design-critique` when those phases are needed.

## Workflow

1. Identify trigger, start/end states, affected object, user intent, interruption behavior, frequency, and platform constraints.
2. Decide whether motion is necessary. Prefer direct state change when animation adds latency, distracts, obscures content, or causes discomfort.
3. Define the choreography: origin, direction, distance, duration, easing, opacity/blur if relevant, stacking, and relationship to other elements. Keep layout stable where possible; avoid animating expensive properties without measurement.
4. Make transitions interruptible and resilient to rapid input. Avoid trapping focus, delaying controls, or making state legible only while moving.
5. Respect `prefers-reduced-motion`: remove or substantially reduce nonessential movement; preserve immediate state feedback through contrast, labels, or subtle non-spatial changes.
6. Test keyboard, pointer, touch, reduced-motion, low-power, and narrow-screen conditions. Inspect real frame pacing if performance matters.

## Micro-interaction checklist

- Press and hover affordances are distinct but not color-only.
- Focus is visible and never hidden behind overlays.
- Popovers open from a plausible origin, dismiss predictably, and return focus appropriately.
- Feedback is timely and proportionate; tooltips do not appear instantly or block the target.
- Drag/scroll behavior has a non-drag alternative when required.
- Motion does not imply completion before the operation has finished.

## Deliver

For each motion, provide an implementable spec: trigger, start/end state, properties, duration, easing, interruption behavior, reduced-motion alternative, and fallback. Tune timing and continuity in context rather than prescribing universal values. Test on a real device when hardware behavior or performance makes it material. Avoid motion spectacle without user value; state what was not tested.
