---
title: UI/UX Professional — 9 Steps
summary: A stage-gated product interface process from discovery to tested handoff.
applies-to:
  - Hermes Agent
  - Claude Code
  - OpenAI Codex
  - Cursor
---

# UI/UX Professional — 9 Steps

Scale the phases to the task. Carry the primary journey, assumptions, selected direction, actual test evidence, and open issues in `templates/project-record.md`; consult `workflows/production-routing.md` for skill routing and `knowledge-base/art-direction.md` for visual exploration. In Codex, use `knowledge-base/codex-tool-routing.md` to pass the same brief and approved Brand DNA through design, browser preview, critique, and handoff.

## Step 1: Discovery

**Goal:** Understand users and business outcomes. **Actions:** Interview stakeholders, review analytics and constraints, separate facts from assumptions. **Prompt to paste:** “Summarize user needs, business outcomes, constraints and unanswered questions. Do not invent research.” **Exit criteria:** Validated problem statement and success measures.

## Step 2: Information architecture

**Goal:** Organize content around user tasks. **Actions:** Inventory content, map journeys, define navigation and labels, test findability. **Prompt to paste:** “Propose an information architecture for the documented user tasks and identify navigation risks.” **Exit criteria:** Stakeholders approve key paths and terminology.

## Step 3: Wireframes

**Goal:** Validate hierarchy before styling. **Actions:** Create task-focused low-fidelity screens with realistic copy and responsive order. **Prompt to paste:** “Wireframe the primary journey; expose hierarchy, states and edge cases without decorative polish.” **Exit criteria:** Core flow is understandable and testable.

## Step 4: Design system

**Goal:** Set reusable visual rules. **Actions:** Define tokens, typography, spacing, components, iconography, focus and motion. **Prompt to paste:** “Create a compact system from approved references and document contrast and interaction states.” **Exit criteria:** Tokens and component behaviors are approved.

## Step 5: High fidelity

**Goal:** Apply brand expression to validated structure. **Actions:** Design realistic content, responsive layouts, loading/error/empty states. **Prompt to paste:** “Apply the approved visual system to the validated wireframe; avoid generic defaults and preserve task hierarchy.” **Exit criteria:** Key screens and states reviewed at target sizes.

## Step 6: Prototype

**Goal:** Test interaction and comprehension. **Actions:** Connect primary tasks, provide feedback, validate keyboard paths and error recovery. **Prompt to paste:** “Prototype the main journey, including success, failure and recovery states.” **Exit criteria:** Representative users or stakeholders can complete the key task.

## Step 7: Accessibility

**Goal:** Identify barriers before handoff. **Actions:** Check semantics, names, keyboard operation, focus, contrast, zoom, reflow and reduced motion. **Prompt to paste:** “Audit the prototype against applicable accessibility criteria; cite evidence and unresolved checks.” **Exit criteria:** Critical barriers fixed or explicitly accepted with an owner.

## Step 8: Handoff

**Goal:** Enable accurate implementation. **Actions:** Deliver specs, tokens, responsive behavior, assets, states and open questions. **Prompt to paste:** “Prepare developer handoff with interaction rules, breakpoints, assets, token references and acceptance criteria.” **Exit criteria:** Implementers can identify expected behavior without guesswork.

## Step 9: Quality assurance

**Goal:** Verify the built interface matches intent. **Actions:** Compare implementation to designs, test supported browsers/devices and core tasks, log defects. **Prompt to paste:** “Run a scoped UI QA pass; record environment, evidence, severity, expected behavior and reproduction steps.” **Exit criteria:** High-priority defects are resolved or documented and release criteria are met.
