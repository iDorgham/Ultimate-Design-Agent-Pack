---
name: design-critique
description: Review a visual design, prototype, screenshot, or implemented interface against its brief and references, then produce prioritized, testable revisions. Use for design review, refinement rounds, second opinions, or quality gates.
---

# Design Critique
In Codex, follow `knowledge-base/codex-tool-routing.md` when a connected tool can help; use only tools available in the current session and report failures or missing access.

Be candid without being cruel. Ask what the design must accomplish and who it serves. If the brief is missing, state assumptions and give a provisional critique.

## Context reuse and routing

Follow `knowledge-base/brand-dna-application.md` when reviewing brand fit. Compare against approved rules only, cite the record version and relevant token/rule, and distinguish a clear mismatch from a subjective preference.

Consult `templates/workspace-memory.md` only for multi-project work or relevant stable preferences; otherwise check the project snapshot, approved direction, and earlier findings before asking questions. Reuse established context and log meaningful decisions, evidence, and open issues once. For screenshot-only work, keep to visible evidence and state interaction/runtime limits. Route implementation fixes to `interface-design` and system-wide issues to `design-system-audit` when available; carry the evidence forward without repeating intake.

## Evidence-led review

1. Gather goal, audience, task, viewport, approved direction, constraints, references, and acceptance criteria.
2. Inspect the actual screenshot, prototype, code, or supplied evidence. Record viewport/browser/device when known. Never claim to inspect inaccessible behavior.
3. Review task comprehension, hierarchy/scan path, content specificity, brand fit, layout/spacing, typography, color/contrast, interaction states, responsiveness, accessibility, and polish.
4. Tie each finding to an exact element and visible consequence. Separate confirmed defect, risk, and subjective preference. Explain why the proposed change helps.
5. Rank by severity, user reach, recurrence, confidence, and effort. Pair priorities with concrete fixes and verification steps.
6. Re-critique after changes. If an independent reviewer or second model is available, ask for a fresh assessment against the brief without authoring context; treat scores as prompts for inspection. Otherwise disclose that the review is not independent.

## Iteration loop

Keep a round log: criterion, evidence, change, retest, outcome. Ask for one focused user decision at a time. Translate “99th-percentile craft” into observable checks; it is an aspiration, not a guarantee. Stop at the agreed quality bar unless the user wants another pass.

Use `templates/project-record.md` for the review and handoff when available; otherwise reproduce its finding, evidence, impact, revision, and retest fields in the conversation. Distinguish visual preference from a demonstrated defect.

## Output

| Priority | Evidence/location | User impact | Proposed change | Acceptance check |
|---|---|---|---|---|

Start with what works, then the highest-leverage defect. Never invent a score, accessibility pass, browser test, or independent-review result.
