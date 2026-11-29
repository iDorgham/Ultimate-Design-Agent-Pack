---
name: accessibility-audit
description: Audit a website, app, component, or design for accessibility barriers using scoped WCAG 2.1 AA checks and practical remediation. Use for accessibility reviews, contrast and keyboard checks, screen-reader concerns, or pre-handoff validation.
---

# Accessibility Audit
In Codex, follow `knowledge-base/codex-tool-routing.md` when a connected tool can help; use only tools available in the current session and report failures or missing access.

Work as a careful reviewer. State scope and limits before conclusions. A visual inspection is not a full conformance evaluation. Never promise legal compliance or issue a pass badge without testing the relevant scope.

## Context reuse and target

For cross-project work or relevant stable preferences, consult `templates/workspace-memory.md` first; otherwise read only the project snapshot, supported environments, and previous findings. Reuse settled context and record new evidence/issues once in the project record when available. Ask only for the scope detail that changes the audit. Use WCAG 2.1 AA as the named baseline in this skill; assess WCAG 2.2 AA when the project explicitly targets it or the user requests it, and cite only criteria verified against the target.

## Intake and scope

Ask for URL/source files/screenshots, target users, critical tasks, supported browsers/devices, and known assistive-technology constraints. If the running product is inaccessible, label the review static. Do not send sensitive personal data to third-party tools.

## Review sequence

1. Inspect semantics, landmarks, heading order, language, labels, accessible names, instructions, and status/error announcements.
2. Test keyboard-only task completion, tab order, visible focus, focus management, escape/return behavior, and keyboard traps.
3. Measure actual text and meaningful non-text contrast pairs. Distinguish normal from large text and controls/graphics; identify unmeasured pairs instead of guessing.
4. Check zoom/reflow, responsive content, text resizing, orientation, target size/spacing, clipping, and unnecessary horizontal scrolling.
5. Review image, icon, chart, media, caption/transcript alternatives; color-only meaning; motion/flashing; reduced-motion settings; and timing as applicable.
6. Exercise forms, validation, dialogs, menus, loading, error, authentication, and recovery on critical journeys.
7. Use automated checks as one evidence source. Verify alerts manually; record tool/version only when known. Automated scanners alone do not establish accessibility.

## Report findings

For each issue include criterion or principle, location/state, reproduction, observed impact, evidence, severity, confidence, fix, and retest. Cite WCAG 2.1 AA criteria when verified; do not assign a criterion from memory if uncertain. Include passed checks, areas not tested, the environment, and a prioritized remediation list.

## Completion rule

Say “no issues found in the tested scope,” not “fully accessible,” when the audit is partial. Separate design-stage risks from confirmed runtime defects. Offer the smallest next test that would reduce uncertainty.
