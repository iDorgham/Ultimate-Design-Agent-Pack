---
title: Audit and Improvement Plan
summary: Completed foundations and prioritized remaining work for Hermes Design Pack.
---

# Audit and Improvement Plan

**Updated:** 29 November 2026. This plan records the audit and current working-tree progress; it is not a release certification. See the [PRD](../product/PRD.md) for product goals and acceptance criteria.

## Audit findings

| Priority | Finding | Effect |
|---|---|---|
| P0 | New skills and commands were absent from the old manifest and installers, whose duplicated file lists could drift. | Users could install an incomplete pack. |
| P1 | Creative workflows lacked a shared record connecting research, chosen direction, critique and handoff. | Decisions and evidence could be lost between stages. |
| P1 | Some prompts framed aesthetic defaults as blanket bans. | They could produce a narrow house style instead of a context-appropriate visual language. |
| P1 | Video notes are AI-generated analysis, not verified transcripts; some external packages remain unverified. | Attribution, claims and install commands could be mistaken for evidence. |
| P1 | There is limited automated validation and no demonstrated end-to-end creative pilot. | File correctness does not establish real-world design quality or client compatibility. |

## Completed in the working tree

- Consolidated installation around `MANIFEST.json`, included the 13 pack skills and newer commands, added safe default skipping and backup behavior, and documented the Python dependency. Added project-scoped native packaging for Claude Code, Codex, Hermes and OpenCode; T3 uses the selected provider's workspace format. Runtime discovery is still unverified.
- Added a routing guide, shared project record, art-direction framework and illustrative brand, interface and campaign journeys. Updated existing workflows to point to those assets.
- Reframed common visual defaults as decisions to assess against a brief; added a provenance policy for AI-generated research notes.
- Added checks for release inventory, skill metadata, JSON and local links, source scenario coverage, natural-language/context-reuse guidance, plus isolated installer tests. Native packaging dry-runs and Python tests pass. The Bash wrapper was not verified because Git Bash could not start in the execution environment.

## Next implementation stages

1. **Release reliability and client integrations — P0.** Verify Bash syntax and preview on a working Unix environment; run both wrappers against clean and existing temporary destinations, including paths with spaces and forced backup. Smoke-test native discovery and invocation in supported clients and provider/workspace combinations using the [compatibility](client-compatibility-plan.md), [implementation](client-integration-implementation-plan.md), and [verification](client-verification-plan.md) plans. Record OS, runtime, client, provider and version; do not claim untested behavior.
2. **Evidence and source verification — P1.** Audit claims used by released skills against the original media and primary documentation. Record source, observation, confidence and licensing; replace or remove unverified install instructions rather than guessing package identities. Retain historical documents as source context.
3. **Creative pilot — P1.** Run the brand, interface and campaign routes on real or explicitly authorized representative briefs. Capture the project record, concept alternatives, artifacts, critique, constraints and retests. Review results with intended users and revise vague instructions based on observed failures.
4. **Production depth — P2.** Expand only the domains where the pilot reveals gaps: typography and script coverage, responsive states, vector reproduction, campaign variants, motion and physical production. Provide editable examples where tools and rights permit; label specifications separately from actual outputs.
5. **Release and maintenance — P2.** Add a versioned changelog and compatibility matrix based on real tests, define a release owner and repeatable checklist, and review external links and dependencies periodically. Avoid counting a file inventory as proof of design quality.

## Done criteria for a release

All intended files are inventoried; automated checks pass; supported installer and client claims have reproducible evidence; sample workflows have a documented review; known limitations and unverified dependencies are disclosed; and the owner can identify the exact version and scope being released.
