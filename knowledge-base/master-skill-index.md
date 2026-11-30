---
title: Master Skill Index
summary: Categorized inventory of external skills referenced by the commands and workflows.
applies-to:
  - Hermes Agent
  - Claude Code
  - Cursor
---

# Master Skill Index

Install commands below are deliberately marked unverified: the names supplied in the brief are canonical identifiers for this pack, but no verified registry owner/slug was supplied. Do not run placeholder commands. Use the manual fallback in the relevant command until a package source has been checked.

## Anti-Slop

| Skill | Identifier | Install command | What it does | Status |
|---|---|---|---|---|
| Cook | `@cook` | `npx skills@latest add TODO/VERIFY-cook` | Supports iterative design rounds and explicit quality criteria in the referenced workflow. | UNVERIFIED — TODO |
| Taste Skill | `@taste-skill` | `npx skills@latest add TODO/VERIFY-taste-skill` | Provides taste-oriented art direction and redesign support, as described by the brief. | UNVERIFIED — TODO |
| Impeccable | `@impeccable` | `npx skills@latest add TODO/VERIFY-impeccable` | Provides interface refinement and critique commands; exact feature set must be verified. | UNVERIFIED — TODO |

## UI/UX Pro

| Skill | Identifier | Install command | What it does | Status |
|---|---|---|---|---|
| Designer Skills | `@designer-skills` | `npx skills@latest add TODO/VERIFY-designer-skills` | Supports application of usability principles including Hick's, Fitts's and Miller's Laws. | UNVERIFIED — TODO |
| Webapp Testing | `@webapp-testing` | `npx skills@latest add TODO/VERIFY-webapp-testing` | Supports systematic browser or application testing; validate its actual interface before use. | UNVERIFIED — TODO |

## Advanced Design

| Skill | Identifier | Install command | What it does | Status |
|---|---|---|---|---|
| Algorithmic Art | `@algorithmic-art` | `npx skills@latest add TODO/VERIFY-algorithmic-art` | Supports generative-art exploration for a defined visual system. | UNVERIFIED — TODO |
| ScrollCraft | `@scrollcraft` | `npx skills@latest add TODO/VERIFY-scrollcraft` | Supports scroll-driven interaction work, as signaled by its supplied identifier. | UNVERIFIED — TODO |

## Branding/Logo

| Skill | Identifier | Install command | What it does | Status |
|---|---|---|---|---|
| Cook | `@cook` | `npx skills@latest add TODO/VERIFY-cook` | Used for staged concept critique and revision. | UNVERIFIED — TODO |
| Taste Skill | `@taste-skill` | `npx skills@latest add TODO/VERIFY-taste-skill` | Used for an art-directed visual critique pass. | UNVERIFIED — TODO |

## Workflow/Multi-Agent

| Skill | Identifier | Install command | What it does | Status |
|---|---|---|---|---|
| Cook | `@cook` | `npx skills@latest add TODO/VERIFY-cook` | Used to structure quality rounds; do not assume it automatically invokes other models. | UNVERIFIED — TODO |
| Webapp Testing | `@webapp-testing` | `npx skills@latest add TODO/VERIFY-webapp-testing` | Supports the validation stage when its behavior is confirmed. | UNVERIFIED — TODO |

## Research/Media

| Skill | Identifier | Install command | What it does | Status |
|---|---|---|---|---|
| Mobbin reference research | Unspecified | Not provided | A reference source named in the supplied video context; no skill identifier or package was supplied. | UNVERIFIED — TODO |
| FontPool | `@fontpool` | `npx skills@latest add TODO/VERIFY-fontpool` | Supports typeface exploration; confirm source, licensing and available fonts. | UNVERIFIED — TODO |

## UI Component Libraries

| Skill | Identifier | Install command | What it does | Status |
|---|---|---|---|---|
| Pick UI Library | `@pick-ui-library` | `npx skills@latest add TODO/VERIFY-pick-ui-library` | Helps select a component library based on project needs. | UNVERIFIED — TODO |
| Impeccable | `@impeccable` | `npx skills@latest add TODO/VERIFY-impeccable` | Applied as a design refinement companion; verify capabilities first. | UNVERIFIED — TODO |

## Language and Copy

| Skill | Identifier | Install command | What it does | Status |
|---|---|---|---|---|
| Awesome Arabic Skill | `@mediabubble-adv/arabic-skill` | `npx @mediabubble-adv/arabic-skill@1.2.9 install --target claude` (or `codex`, `hermes-agent`, `opencode`) | Masri-first Arabic content: briefs, writing, humanizing and audit for captions, CTAs, dialogue and alt text. [Upstream repository](https://github.com/mediabubble-adv/arabic-skill), pinned at commit `f673b5e`, MIT. Keep the upstream copyright notice with any copied text. | Source pinned and checked on GitHub; install runs from `install.py` (see README). Review rendered RTL layouts before use. |

## Skills Awaiting Verification

The [November 29 video notes](video-references.md#november-29-analysis-notes) offer design exercises that can be used manually. Their repository owners, package names, install commands, command counts, MCP requirements and cross-client compatibility remain provisional. In particular, the notes give different owners for Taste Skill. Before relying on a reported integration, match the package to its maintainer's documentation and check discovery and invocation in the intended client. See the [installation guide](agent-skill-installation.md).

For manual workflows, use the [Cook review rounds](../tutorials/how-to-use-cook.md), [Taste reference and browser loop](../tutorials/how-to-use-taste-skill.md), or [Impeccable refinement recipes](../tutorials/how-to-use-impeccable.md).

- [ ] Verify canonical registry source and exact install command for `@cook`.
- [ ] Verify canonical registry source and exact install command for `@taste-skill`.
- [ ] Verify canonical registry source and exact install command for `@impeccable`.
- [ ] Verify canonical registry source and exact install command for `@pick-ui-library`.
- [ ] Verify canonical registry source and exact install command for `@fontpool`.
- [ ] Verify canonical registry source and exact install command for `@algorithmic-art`.
- [ ] Verify canonical registry source and exact install command for `@designer-skills`.
- [ ] Verify canonical registry source and exact install command for `@webapp-testing`.
- [ ] Verify canonical registry source and exact install command for `@scrollcraft`.
- [ ] Confirm whether Mobbin is a product, reference source, or installable skill before adding any package identifier.

For media plans use `skills/creative-direction/SKILL.md`, `skills/higgsfield-production/SKILL.md` and `skills/magnific-production/SKILL.md` through the production workflow.

## Built-in campaign planning

Use [Campaign Planning](../skills/campaign-planning/SKILL.md) and [Content Studio](../commands/content-studio.md) for campaign objectives, dated calendars, placement briefs, workload, scoped revisions, and production handoffs. The [12-topic question library](campaign-question-bank.md) supports selective intake. These files ship with the pack; they require no external skill registry. The Python helper validates and exports authored plans, not generated media or published content.
