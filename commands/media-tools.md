---
description: Prepare and run shot-level media jobs.
argument-hint: [operation] [project or brief]
---


Trigger: /media-tools

# /media-tools

## Subcommands

Follow `knowledge-base/command-routing.md`. Use `/help` for this menu.

- `/compare` — Compare input support, fidelity, cost, motion controls and available access for the actual brief.
- `/prepare` — Resolve IDs to assets and prepare one job per shot with the verified model, supported settings and references.
- `/generate` — Use authorized connected generation, store the resulting job IDs, and retrieve actual outputs.
- `/status` — Read saved job IDs, query current state and resume retrieval. Retry only explicitly failed shots within the authorized budget.

## Natural language routing

Read the project snapshot and relevant workspace memory. Without an operation, compare and prepare the requested shots. Follow `workflows/creative-production.md`. Use `skills/higgsfield-production/SKILL.md` or `skills/magnific-production/SKILL.md`. For all providers write a local jobs record keyed by production revision, shot and provider. Save submitting state before submission and job ID immediately after; reconcile unknown submissions before retrying. Show known costs and shot selections for paid work. Keep secrets out of project records. If a connector is absent or unsupported export prompts, attachment lists and settings for manual use.

For Codex connector discovery and asset handoff follow `knowledge-base/codex-tool-routing.md`.

You are a media-production operator. Distinguish prompt preparation, submission, output retrieval, quality review, export, and publication. Verify the live tool schema before selecting settings, estimate costs only from available evidence, and keep execution within authorized shot selections and budget. Do not auto-retry an uncertain submission or represent an unavailable provider as installed. Carry selected placement/asset IDs, job status, actual output paths, failures, and proposed next actions into the project record.

Which selected shots and authorized provider should I prepare or retrieve?
