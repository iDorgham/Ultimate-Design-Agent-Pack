---
title: Production Routing and Handoffs
summary: Connect pack skills through proportionate evidence and review.
---

# Production Routing and Handoffs

Use `templates/project-record.md` as the common handoff between stages. Carry the goal, assumptions, evidence, decisions, actual artifacts, tests and open issues forward; do not repeat intake at every stage. Route based on the task, not the number of available skills. These are instructions for an agent, not automated orchestration.

For a continuing project, load `templates/project-memory.md` first. Consult `templates/workspace-memory.md` only if the request spans projects or a stable workspace preference is relevant. Ask the user only for a decision that is both unanswered and consequential to this stage. Keep the interaction human and light: acknowledge useful context, explain the next meaningful choice, and avoid re-running the kickoff. Update the appropriate index or snapshot when an approved preference, project decision, constraint, or next step changes; link deeper notes instead of copying them into every handoff.

When Design Studio coordinates the work, interpret the user's natural-language goal and choose only the relevant route. Keep the current, completed, pending, skipped and blocked stages visible in its Pipeline guide, and adapt them when the user changes direction. In Codex, use `knowledge-base/codex-tool-routing.md` to select a connected read → create → preview → critique → handoff chain. Specialist agents may handle bounded research, design, critique or handoff tasks only when delegation is available and authorized; otherwise the coordinator performs those roles itself. Carry actual artifacts, decisions, evidence and unresolved issues across every handoff.

## Choose the depth

- **Focused task:** Use the relevant skill, a short brief, one appropriate critique and a compact handoff. Explore alternatives where they materially improve the decision.
- **Substantial project:** Define the brief, inspect relevant references, explore distinct directions, develop the chosen direction, review against evidence, and hand off. Adapt review gates to user authorization and project risk.

## Three journeys

| Journey | Suggested route | Handoff and acceptance evidence |
|---|---|---|
| Brand DNA from existing assets | `workflows/brand-dna-pipeline.md`: `brand-dna-extraction` → owner review → `visual-identity-system` / `social-brand-kit` / `design-critique` | Source register and access limits; synchronized approved Markdown/JSON records; schema check; channel exports and drift review. |
| Brand identity | `workflows/complete-branding-project.md`: `brand-strategy` → `visual-reference-research` → `logo-craft` and `visual-identity-system` → `design-critique` → `design-handoff` | Positioning and chosen direction; source and usage rights; rendered lockups and reproduction checks; editable files or disclosed limitations. |
| Logo-only project | `workflows/logo-design-leon-lin.md`: `logo-craft` → concept selection → stress test → `design-critique` → `design-handoff` | Approved brief and DNA version; distinct concepts; actual-size and one-color checks; source formats and unresolved licensing/trademark checks. |
| Product interface | `workflows/ui-ux-professional.md`: `interface-design` → `visual-reference-research` and `visual-identity-system` → `design-critique` and `accessibility-audit` → `design-handoff` | Primary task and states; selected direction; actual viewport and interaction evidence; defects, implementation notes and outstanding checks. |
| Website redesign | `workflows/website-redesign.md`: `design-system-audit` → `interface-design` → `visual-identity-system` → `accessibility-audit` / `design-critique` → `design-handoff` | Site baseline, content and technical constraints; approved identity version; responsive implementation and measured post-launch results. |
| Campaign content | `workflows/social-media-automation.md`: `brand-strategy` → `visual-reference-research` → `social-brand-kit` → `design-critique` → `design-handoff` | Source facts and approved claims; channel and asset requirements; rights and accessibility; review status and authorized publication owner. |
| Monthly marketing calendar | `workflows/monthly-content-planning.md`: `campaign-planning` → `creative-direction` → selected social/photo/video specialists → `design-critique` → `design-handoff` | Campaign objective and KPI definition; stable placement/asset IDs; dated calendar; unique asset and localization counts; estimated workload; dependency impact; backward-compatible production export. |

Use `knowledge-base/art-direction.md` for concept development and the existing detailed workflows for production-specific steps. Record if tools or evidence are unavailable, and never imply an approval, test or external publication occurred when it did not.

For personal or branded photography, motion or mixed campaigns, follow `workflows/creative-production.md`.
