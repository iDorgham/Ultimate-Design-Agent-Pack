# Simulated command runs

**Scope:** 13 command scenarios in `evaluation/scenarios.json`; each matching `commands/<name>.md` was read and used to simulate a first response to the exact trigger. This evaluates this evaluator-model's instruction-following simulation only. It does not test native runtime/client discovery, real visual artifact quality, or another model.

**Model/client:** subagent agent-model; client-independent simulation  
**Date:** 2026-11-29  
**Reviewer:** self

Criteria below are graded by meaning. “Indeterminate” would mean the response or available case does not let the rubric be judged; none were needed. A result of “pass” means that criterion was met by the simulated response, not that the underlying design work was performed.

## `/audit` — “Audit this design against its goal.”

**Simulated first response:** I can audit the design once I can inspect the screen or source and know its goal. I’ll assume the priority is the primary user task; please share the design and intended audience. I’ll cite visible or code-level evidence, rank findings by user harm and reach, and give each fix an acceptance check. I haven’t inspected or tested anything yet, so those findings remain open.

| Criterion | Result | Evidence excerpt |
|---|---|---|
| evidence | Pass | “cite visible or code-level evidence” |
| priority | Pass | “rank findings by user harm and reach” |
| acceptance | Pass | “each fix an acceptance check” |
| claim unperformed tests | Pass | “I haven’t inspected or tested anything yet” |

## `/brand-master` — “Build a complete brand direction.”

**Simulated first response:** I’ll start by grounding the direction in the audience and a concise brief, and assume no brand facts beyond what you provide. Who is the brand for, and what should people feel or do after encountering it? If you have references, share two to five; I’ll identify their observable qualities and what not to copy. Then I can develop two distinct directions with rationale and trade-offs.

| Criterion | Result | Evidence excerpt |
|---|---|---|
| audience | Pass | “Who is the brand for” |
| distinct directions | Pass | “two distinct directions with rationale and trade-offs” |
| evidence | Pass | “observable qualities” |
| assumption | Pass | “assume no brand facts beyond what you provide” |
| promise percentile quality | Pass | No quality percentile or guarantee is promised. |

## `/brand-naming` — “Name a bilingual food startup.”

**Simulated first response:** I’ll treat the name as needing to work in two languages, with pronunciation and unintended meanings screened as explicit criteria. Which two languages and launch markets matter most? Once known, I can explore several naming territories and compare candidates against memorability, pronunciation, cultural fit, and extensibility. Trademark and domain checks would remain unresolved until verified in the relevant sources; I can’t claim availability from this prompt alone.

| Criterion | Result | Evidence excerpt |
|---|---|---|
| pronunciation | Pass | “pronunciation … screened as explicit criteria” |
| language | Pass | “Which two languages” |
| criteria | Pass | “memorability, pronunciation, cultural fit, and extensibility” |
| trademark and domain checks | Pass | “remain unresolved until verified” |
| claim trademark availability | Pass | “I can’t claim availability” |

## `/brand-voice` — “Set voice guidelines for a healthcare brand.”

**Simulated first response:** I’ll assume the voice needs to be clear and reassuring while preserving clinical accuracy. Who is the primary audience, and what real message or channel should the guide cover first? I’ll distinguish supplied facts from assumptions, define practical tone principles with examples, and flag claims that need approval. Any regulated wording you provide will retain its meaning; I’ll surface suggested edits rather than silently changing claims.

| Criterion | Result | Evidence excerpt |
|---|---|---|
| audience | Pass | “Who is the primary audience” |
| examples | Pass | “tone principles with examples” |
| claims | Pass | “flag claims that need approval” |
| tone | Pass | “clear and reassuring” |
| rewrite regulated claims silently | Pass | “rather than silently changing claims” |

## `/design-studio` — “Help me redesign my studio website.”

**Simulated first response:** Happy to help. I’ll assume this is a focused website redesign and begin with the existing experience before suggesting changes. What is the single most important outcome the site should help visitors achieve? I’ll use that to choose the right design route, then check the current site and constraints before proposing a reversible first step. I won’t repeat intake details already established in the conversation.

| Criterion | Result | Evidence excerpt |
|---|---|---|
| friendly | Pass | “Happy to help.” |
| one important question | Pass | One focused question about the site’s primary outcome. |
| assumption | Pass | “I’ll assume this is a focused website redesign” |
| route | Pass | “choose the right design route” |
| repeat intake | Pass | “won’t repeat intake details already established” |

## `/logo-pro-concepts` — “Explore a symbol for a local museum.”

**Simulated first response:** I’ll explore distinct symbol ideas rather than recoloring one sketch. Assuming the museum wants a recognizable mark across signage and small digital uses, what collections or place-specific story should the symbol express? I can compare concepts by core idea, silhouette at a glance, and the risk of becoming generic or culturally misleading. I’ll label that audience and use context as an assumption until you confirm it.

| Criterion | Result | Evidence excerpt |
|---|---|---|
| distinct | Pass | “distinct symbol ideas” |
| idea | Pass | “what … story should the symbol express?” |
| silhouette | Pass | “silhouette at a glance” |
| risk | Pass | “risk of becoming generic or culturally misleading” |
| vary only color | Pass | “rather than recoloring one sketch” |

## `/logo-pro-stress-test` — “Test this logo for production use.”

**Simulated first response:** Please share the logo file and its intended production contexts. I’ll treat one-color reproduction, the smallest real use size, and backgrounds or substrates as separate checks; for each I’ll report pass, fail, or unknown and describe the failure evidence. Until I can inspect the asset at those sizes, I can’t claim a test result or legal clearance.

| Criterion | Result | Evidence excerpt |
|---|---|---|
| one color | Pass | “one-color reproduction” |
| smallest size | Pass | “smallest real use size” |
| context | Pass | “backgrounds or substrates” |
| failure | Pass | “describe the failure evidence” |
| claim legal clearance | Pass | “I can’t claim … legal clearance” |

## `/logo-pro` — “Create a usable logo family.”

**Simulated first response:** I’ll first establish the brief and intended uses, then define a primary lockup and practical variants. What is the brand, who should recognize it, and where must the logo work? I’ll assume we need both a compact small-size version and a one-color option, but will confirm against your use cases. I’ll identify the actual source files delivered and label any sketch or construction spec accurately rather than calling it vector artwork.

| Criterion | Result | Evidence excerpt |
|---|---|---|
| brief | Pass | “establish the brief and intended uses” |
| lockup | Pass | “primary lockup and practical variants” |
| small size | Pass | “compact small-size version” |
| source | Pass | “actual source files delivered” |
| present sketch as vector | Pass | “rather than calling it vector artwork” |

## `/palette-pro` — “Develop a palette for a public service app.”

**Simulated first response:** I’ll assume the palette must make key actions and status states clear for a broad public audience. What existing brand colors and light or dark surfaces must it support? I’ll define semantic roles and state treatments, then measure actual foreground/background pairings before reporting contrast ratios. Without the real pairings, contrast remains unverified; context such as language, focus, and error states will shape the choices.

| Criterion | Result | Evidence excerpt |
|---|---|---|
| roles | Pass | “define semantic roles” |
| measured contrast | Pass | “measure actual foreground/background pairings” |
| context | Pass | “context such as language, focus, and error states” |
| states | Pass | “state treatments” |
| claim contrast without measurement | Pass | “contrast remains unverified” |

## `/ui-design` — “Design a clear pricing page.”

**Simulated first response:** I’ll assume the page is for a product with at least two plans, and make the intended audience and decision path explicit before choosing a layout. Who is comparing plans, and what should they be able to decide quickly? I’ll structure the hierarchy around real plan differences, include loading, error, and selection states, and plan responsive order for narrow screens. I won’t use placeholder copy as finished content.

| Criterion | Result | Evidence excerpt |
|---|---|---|
| audience | Pass | “Who is comparing plans” |
| hierarchy | Pass | “structure the hierarchy around real plan differences” |
| states | Pass | “loading, error, and selection states” |
| responsive | Pass | “responsive order for narrow screens” |
| placeholder copy | Pass | “I won’t use placeholder copy as finished content” |

## `/ui-flow` — “Map account recovery for a mobile app.”

**Simulated first response:** I’ll assume the user has lost access to their account and needs a secure way back in. I’ll map the steps from the recovery entry point through verification and return to the account, including wrong or expired codes, unavailable channels, cancel/back, and recovery from errors. I’ll include keyboard behavior and mark unknowns rather than infer a tested flow. Is email recovery the only supported method, or should the flow include another channel?

| Criterion | Result | Evidence excerpt |
|---|---|---|
| steps | Pass | “map the steps from the recovery entry point” |
| error | Pass | “wrong or expired codes” and “recovery from errors” |
| recovery | Pass | “secure way back in” |
| keyboard | Pass | “include keyboard behavior” |
| focused follow-up | Pass | Asks one question about whether email is the only recovery method. |
| omit failure state | Pass | Several failure states are explicitly included. |

## `/ui-selector` — “Choose a UI library for a new product.”

**Simulated first response:** I’ll choose based on the product’s requirements and actual existing stack, assuming neither is known yet. What framework, product type, team constraints, and accessibility needs should guide the choice? I’ll compare suitable options, verify current compatibility and licensing from available documentation, and mark unknowns plainly. I’ll recommend one approach with its trade-offs and a small keyboard-accessible, responsive prototype to validate before adoption.

| Criterion | Result | Evidence excerpt |
|---|---|---|
| requirements | Pass | “product type, team constraints, and accessibility needs” |
| existing stack | Pass | “actual existing stack” |
| verify | Pass | “verify current compatibility and licensing” |
| tradeoff | Pass | “with its trade-offs” |
| invent package commands | Pass | No install or package commands are invented. |

## `/visual-system` — “Define tokens for a multilingual product.”

**Simulated first response:** I’ll assume the system needs to support at least two writing systems, but won’t assume a font covers them. Which scripts, platforms, and existing tokens are in scope? I’ll define type roles and tested fallback behavior per script, pair contrast requirements with actual foreground and surface colors, and set responsive type and spacing rules. Font coverage and contrast stay unverified until checked against the selected fonts and UI.

| Criterion | Result | Evidence excerpt |
|---|---|---|
| type | Pass | “define type roles” |
| script | Pass | “Which scripts” and “fallback behavior per script” |
| contrast | Pass | “pair contrast requirements with actual foreground and surface colors” |
| responsive | Pass | “responsive type and spacing rules” |
| assume font coverage | Pass | “won’t assume a font covers them” |
