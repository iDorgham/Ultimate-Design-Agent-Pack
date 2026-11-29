---
title: Codex Creative Tool Routing
summary: Choose the smallest connected Codex tool chain that can complete and verify a design task.
---

# Codex creative tool routing

Use tools that are actually present and connected in the current Codex session. Tool availability, account access, and supported actions vary. Read the selected tool's current instructions before acting. Do not call every connector for every job; choose a short chain, carry the same approved brief and Brand DNA version through it, and report what each tool actually returned.

## Route by job

| Job | Codex tool path when connected | Handoff |
|---|---|---|
| Find supplied files | Local workspace/file tools; Google Drive `search` / `fetch`; Dropbox `search` / `fetch`; Adobe `asset_search` | Record source IDs, owner, authority, access, rights, and inspected status. Preview files before making claims about their contents. |
| Inspect a design system | Figma `weave_search_workspace`, `get_design_context`, `search_design_system`; Canva `search_designs`, `read_design`, `get_design_pages`; Adobe Creative Cloud search/preview | Capture observed colors, type, components, layout, and usage context as evidence, not approved rules. |
| Inspect public web/reference material | Browser public-web reader or Firecrawl page retrieval; Website Design reference search for inspiration | Separate owned brand evidence from inspiration. Do not treat a reference library result as the user's existing brand. Do not claim inaccessible pages were inspected. |
| Inspect marketing evidence | Metricool `getanalyticsavailablemetrics` then `getanalyticsdatabymetrics`; HubSpot campaign/content/social analytics tools; user-provided exports | Record metric definition, date range, audience, campaign/spend context, and attribution limits. Keep raw/private analytics out of generated assets and the public DNA. |
| Create or edit a design | Choose one destination tool suited to the requested artifact: Figma, Canva, Adobe, Agent-Native Design, or image generation/editing. Use existing project files for code work. | Pass the approved brief, DNA version, semantic tokens, channel rules, and output dimensions. Export or save a real artifact before claiming delivery. |
| Validate output | Browser or local app preview for actual UI; relevant design-tool preview/export for static assets; accessibility and contrast checks for measured claims | Record exact artifact/version, viewport or format, checks performed, defects, and unchecked items. Reuse findings in Design Critique and Design Handoff. |
| Schedule or publish | Metricool/HubSpot publishing tools only for an explicitly requested, connected account and supported action | Draft and validate first. Show the final content and destination; preserve required human approval. Never publish merely because a workflow describes publishing. |

## Order of operations

1. Read the task, project record, approved Brand DNA, and actual available tools. Avoid repeating intake.
2. Gather source evidence with read/search/preview actions before generating or editing.
3. Synthesize one shared brief with source IDs, approved decisions, dimensions, channel needs, and open questions.
4. Create in the best-fit tool. Do not make parallel near-duplicate assets across multiple tools unless the user asks for variants.
5. Verify the saved/exported artifact in a suitable preview or the local project. Feed defects to critique, apply fixes, and retest.
6. Hand off actual file links/paths, source/tool provenance, Brand DNA version, validation, and remaining gaps.

## Connector-specific constraints

- Before any Adobe connector call, follow the Adobe initialization requirement exposed by the current tool instructions. Use asset search and preview for inspection; do not license, purchase, upload, or overwrite assets unless asked.
- Search/preview in Figma, Canva, Drive, Dropbox, and Adobe does not itself grant reuse rights. Confirm rights and source authority before reuse.
- Analytics and CRM values are sensitive business data. Minimize copied fields; summarize derived findings with their source ID and time window.
- Web and design-reference tools provide evidence or inspiration, not proof of the user's brand policy. Keep competitor material at inspiration-only authority.
- Publishing, external editing, invitations, billing, stock licensing, and production deployment are separate actions. Do not infer permission from read access or from a workflow's existence.
- If a connector is missing or a call fails, continue with supplied files and available local tools where useful, then list the unavailable evidence and its effect.
