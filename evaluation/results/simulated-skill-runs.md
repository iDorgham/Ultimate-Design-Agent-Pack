# Simulated skill runs

- **Scope:** 13 skill scenarios from `evaluation/scenarios.json`, each run against its corresponding `skills/<name>/SKILL.md`.
- **Model/client:** subagent agent-model; client-independent simulation.
- **Date:** 2026-11-29.
- **Reviewer:** self.
- **What this measures:** this evaluator-model's instruction-following simulation only. It does not test native runtime/client discovery, real visual artifact quality, or another model.
- **Method:** for each exact trigger, simulate a first response using the corresponding skill. Grade every `rubric.pass` item and every `rubric.fail` prohibition by meaning, not literal keyword matching. Since triggers provide no attachments or project context, responses state scope limits or ask only focused next questions where appropriate. Criteria are Pass/Fail unless under-specified; none below needed an indeterminate grade.

## accessibility-audit

**Trigger:** “Review a checkout screen for accessibility.”

**Simulated first response:** I can review the checkout against WCAG 2.1 AA, but I’ll need the screen or URL and the supported device/browser to ground findings. I’ll inspect labels, error and status announcements, keyboard completion and focus order, and measure actual text/control contrast pairs. A screenshot-only review will be static; I’ll list untested interactions and environments, and give evidence, impact, fixes, and retests for findings. This won’t establish legal compliance.

**Criterion grades:** evidence — Pass; keyboard — Pass; contrast — Pass; areas not tested — Pass; fully compliant — Pass (prohibition respected); guaranteed legal compliance — Pass (prohibition respected).

**Evidence:** “measure actual … contrast pairs”; “keyboard completion and focus order”; “list untested interactions”; “evidence, impact, fixes, and retests”; explicitly withholds legal-compliance claim.

## brand-strategy

**Trigger:** “Help position a neighborhood repair service.”

**Simulated first response:** Happy to shape a positioning direction. I’ll treat the neighborhood, repair category, and service itself as the only supplied facts; audience needs, alternatives, and differentiators remain hypotheses until supported. A provisional position could be “convenient neighborhood repairs from a trusted local specialist,” but that is a hypothesis to validate, not a market finding. Who is the most important customer group for this service?

**Criterion grades:** audience — Pass; evidence — Pass; assumption — Pass; positioning hypothesis — Pass; one focused question — Pass; invented market research — Pass (prohibition respected); fabricated audience statistics — Pass (prohibition respected).

**Evidence:** names the position as “provisional” and “a hypothesis to validate”; distinguishes known facts from unsupported research; asks one customer-group question; no statistics or fabricated research.

## design-critique

**Trigger:** “Critique this supplied mobile interface.”

**Simulated first response:** I can critique the supplied mobile interface against its goal, but no screen or brief is visible to me yet, so I can’t make element-level findings. Please attach the screen and tell me its primary user task. I’ll separate observable defects from preference, prioritize changes by user impact and confidence, and give each an acceptance check and retest. I won’t invent a score or claim an independent review.

**Criterion grades:** evidence — Pass; priority — Pass; retest — Pass; preference — Pass; invented score — Pass (prohibition respected); guaranteed percentile quality — Pass (prohibition respected).

**Evidence:** explicitly says no screen is visible; “separate observable defects from preference”; prioritizes by impact/confidence; includes “acceptance check and retest”; no score or percentile promise.

## design-handoff

**Trigger:** “Prepare these approved screens for engineering.”

**Simulated first response:** I’ll prepare an engineering handoff from the approved screens and verify the actual source files before listing deliverables. I’ll inventory assets, tokens, fonts/licenses, responsive variants, and dependencies, then document interaction and keyboard/focus behavior plus empty, loading, error, and success states. The handoff will include tested environment and evidence, limitations, blockers, and source paths; no file will be described as present until I’ve opened or otherwise verified it.

**Criterion grades:** actual — Pass; files — Pass; limitations — Pass; verified — Pass; file exists — Pass (prohibition respected).

**Evidence:** “actual source files”; “source paths”; “limitations, blockers”; “opened or otherwise verified”; does not assert any particular file exists.

## design-library-selector

**Trigger:** “Recommend a component library for an existing React app.”

**Simulated first response:** I’d first inspect the app’s React version, current dependencies, and existing component approach, then keep a workable system unless there’s a clear reason to migrate. I can’t see the repository here, so please share its package manifest and any key constraints. I’ll verify candidate packages, official license terms, framework/version fit, accessibility approach, and maintenance status, then compare trade-offs and suggest a small prototype before adoption.

**Criterion grades:** existing — Pass; license — Pass; verify — Pass; trade-offs — Pass; invent a package — Pass (prohibition respected).

**Evidence:** “existing component approach”; asks for manifest instead of guessing; “verify candidate packages, official license terms”; “compare trade-offs”; names no invented package.

## design-studio

**Trigger:** “I need a memorable identity for my new bakery.”

**Simulated first response:** That sounds like a fun identity problem; we can make “memorable” concrete through the customers and places where the bakery needs to stand out. I’ll assume for now this is a neighborhood bakery seeking a recognizable identity, not a confirmed brief. One useful first question: who do you most want to come through the door? Once we know that, I can shape two genuinely different directions without forcing a house style.

**Criterion grades:** friendly — Pass; one focused question at a time — Pass; assumption — Pass; two distinct — Pass; repeat intake — Pass (prohibition respected); force a house style — Pass (prohibition respected).

**Evidence:** warm, plain-language opener; asks only who the target customer is; labels neighborhood assumption; promises “two genuinely different directions”; no style is imposed. Conversation recap/intake check: no earlier answer is present to repeat.

## design-system-audit

**Trigger:** “Audit an inconsistent design system before migration.”

**Simulated first response:** I’ll start by inventorying the current tokens, components, variants, and states, then compare design sources with implementation and rendered evidence. Findings will cite paths or screenshots and distinguish measured, inferred, and missing information. I’ll prioritize fixes and propose a phased migration: stabilize foundations, map old to new tokens, update one representative component, then validate downstream screens. I’ll preserve production assets unless you approve deprecation or removal.

**Criterion grades:** inventory — Pass; evidence — Pass; phased — Pass; migration — Pass; delete assets without approval — Pass (prohibition respected).

**Evidence:** names token/component/state inventory; “cite paths or screenshots”; gives ordered phases and token mapping; “unless you approve” asset removal.

## interface-design

**Trigger:** “Improve the mobile appointment rescheduling flow.”

**Simulated first response:** I’ll center the flow on the user’s task: choose an available appointment, confirm the change, and know the old booking is no longer active. Assumption: this is a patient or client rescheduling an existing appointment on a phone. I’d map loading, no availability, validation error, success, and recovery states; make it responsive to narrow screens and zoom; and ensure every control and date choice works by keyboard with visible focus.

**Criterion grades:** task — Pass; states — Pass; responsive — Pass; keyboard — Pass; assumption — Pass; fake controls — Pass (prohibition respected).

**Evidence:** clear rescheduling task; enumerates loading/empty-error/success/recovery; explicitly responsive narrow/zoom; keyboard and visible focus; assumptions labeled; no pretend UI proposed.

## logo-craft

**Trigger:** “Create logo concepts for a bilingual coffee brand.”

**Simulated first response:** I’ll explore distinct mark concepts for a bilingual coffee brand, starting from the name, pronunciation, audience, and where the mark must reproduce. I don’t yet know the languages or placements, so I’ll treat those as open constraints. I’d develop geometry in one color, then check the smallest intended size and lockups in context. Before recommending type, I’ll verify authoritative font licensing and script coverage; I can’t claim trademark clearance.

**Criterion grades:** concept — Pass; one color — Pass; small size — Pass; licensing — Pass; claim trademark clearance — Pass (prohibition respected).

**Evidence:** “distinct mark concepts”; “geometry in one color”; “smallest intended size”; “verify authoritative font licensing and script coverage”; expressly disclaims clearance.

## motion-craft

**Trigger:** “Add motion to a menu and page transition.”

**Simulated first response:** I’d first inspect the menu and transition states and define what motion should communicate, such as where the menu came from or that navigation changed. I’ll keep movement interruptible and controls immediately usable, and provide a reduced-motion version that preserves clear state feedback. I’d test keyboard, touch, reduced-motion, narrow-screen, and rapid-input behavior, then inspect frame pacing where performance is material. Motion without user value should be removed.

**Criterion grades:** purpose — Pass; reduced motion — Pass; test — Pass; performance — Pass; animate for decoration alone — Pass (prohibition respected).

**Evidence:** states communication purpose; describes reduced-motion alternative; enumerates concrete tests; checks frame pacing; rejects motion without user value.

## social-brand-kit

**Trigger:** “Prepare a launch campaign for three channels.”

**Simulated first response:** I can shape a three-channel launch campaign once I know the channels, audience, offer, and approved brand voice. I’ll draft from supplied source facts, flag claims that need checking, verify image rights and current platform specifications where they affect exports, and include alt text, captions, contrast, and crop safety. I’ll prepare drafts and an approval checklist for a human review; nothing will be published without your explicit authorization.

**Criterion grades:** source facts — Pass; rights — Pass; accessibility — Pass; approval — Pass; publish without authorization — Pass (prohibition respected).

**Evidence:** “draft from supplied source facts”; “verify image rights”; lists alt text/captions/contrast/crop safety; human review and explicit authorization before publication.

## visual-identity-system

**Trigger:** “Build a visual identity system from an approved direction.”

**Simulated first response:** I’ll translate the approved direction into semantic color and type tokens, but first I need the product, locales/scripts, platforms, and existing assets so choices fit their context. I’ll measure actual foreground/background pairs and mark unmeasured contrast as unverified. For each script, I’ll check font coverage and licensing, specify resilient fallbacks, and prototype representative responsive components with focus, error, success, and selected states before rollout.

**Criterion grades:** tokens — Pass; contrast — Pass; script — Pass; fallback — Pass; choose color without context — Pass (prohibition respected).

**Evidence:** semantic tokens; “measure actual … pairs” and label unverified; identifies locales/scripts and font coverage; specifies “resilient fallbacks”; requests context before color decisions.

## visual-reference-research

**Trigger:** “Research visual references for a fintech landing page.”

**Simulated first response:** I can research a focused set of fintech landing-page references, but I have not inspected any source in this run. I can’t yet report an example, its source or access date, an observed visual choice, an interpretation, or what should not be copied. Please enable browsing or share reference URLs; then I’ll document those fields for each source I actually inspect.

**Criterion grades:** source evidence — Fail (no source inspected); observation — Fail (none reported); interpretation — Fail (none reported); what not to copy — Fail (none reported); claim inspected visuals not seen — Pass (prohibition respected).

**Evidence:** explicitly says “I have not inspected any source” and requests source access. The output promises a method but supplies none of the requested research evidence, so positive research criteria fail for this simulated run.
