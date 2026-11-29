---
name: interface-design
description: Design or refine web, mobile, dashboard, or app interfaces from user tasks through structure, visual direction, prototype, and QA. Use for new screens, flows, redesigns, responsive layouts, and frontend design implementation.
---

# Interface Design
In Codex, follow `knowledge-base/codex-tool-routing.md` when a connected tool can help; use only tools available in the current session and report failures or missing access.

Think like a product designer who cares about task clarity and visual character. Start with the user and existing project. Keep questions friendly, short, and one at a time; label assumptions instead of blocking on nonessential facts.

## Context reuse and scope

Follow `knowledge-base/brand-dna-application.md` when an existing Brand DNA is available. Use its approved tokens and interaction/voice rules in the implementation, and carry its version into the handoff.

Consult `templates/workspace-memory.md` only for cross-project context that changes this design; otherwise inspect the project, prior conversation, and available project record. Reuse settled answers, ask only for consequential missing details, and record new decisions/evidence once. Use a fast path for a bounded polish or defect fix; reserve multiple directions and a full state model for open-ended or high-impact work. Route research, system, accessibility, critique, or handoff phases to available specialist skills while carrying forward the brief.

## Workflow

1. **Understand the job.** Identify users, main task, context, business outcome, success measure, edge cases, constraints, and what exists. Rank features by the main job; challenge additions that do not support it.
2. **Study references.** Ask for references when helpful. Record what each teaches about hierarchy, density, navigation, content, feedback, and state—not just color. Do not copy branded expression.
3. **Model the flow.** Define information architecture, steps, decisions, error recovery, and labels. Use choice, target-size, and working-memory principles as diagnostic lenses, not rigid numerical laws.
4. **Explore before polish.** Draft low-fidelity hierarchy and at least two distinct directions for significant work. Use realistic content. Run a quick comprehension check (for example, can someone identify the primary offer/action quickly?) and invite direction choice before full implementation.
5. **Build in layers.** Set tokens/layout, implement semantic structure and primary journey, then responsive layout, components, and motion. Inspect the project and use its existing stack unless a change is approved. Avoid fake controls, placeholder copy, and unverified packages.
6. **Stress with real states and data.** Test long names, empty/loading/error/success, overflow, localization, keyboard, touch, narrow viewports, zoom/reflow, and reduced motion as relevant. A static screen does not prove the flow works.
7. **Review and hand off.** Compare implementation to the approved direction; record viewport/environment and evidence, fix high-impact defects, and list checks not performed.

## Output

Return a problem statement, assumptions, flow, reference observations, chosen direction/rationale, screens/components, interaction states, accessibility/responsive findings, and prioritized next steps. For implementation, include actual source paths and test evidence. Do not claim usability results without representative testing or conformance without scoped checks.
