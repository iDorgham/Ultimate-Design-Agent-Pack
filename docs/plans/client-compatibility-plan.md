---
title: Client Compatibility and Integration Plan
summary: Planned native integration for Hermes, Claude Code, Codex, OpenCode and T3 Code.
---

# Client Compatibility and Integration Plan

**Status:** Project-scoped native package generation is implemented for Claude Code, Codex, Hermes, and OpenCode; T3 Code uses a selected provider's adapter. User scope is implemented for Claude Code (`~/.claude/skills`), Codex and OpenCode (`~/.agents/skills`) and Hermes (`~/.hermes/skills`) from documented roots, including the Codex `$HOME/.agents/skills` user location confirmed on 30 November 2026 ([roots](../reference/client-skill-roots.md)). The installer records pack-owned files, detects same-name conflicts, and supports uninstall with backup restore. Automated tests cover installer behavior and packaging. Live client discovery and invocation remain unverified; see the [compatibility matrix](../reference/client-compatibility-matrix.md). Existing portable files remain the manual fallback.

## Capability map

| Environment | Documented behavior and planned integration | Native commands and limits | Evidence / remaining work |
|---|---|---|---|
| **Hermes Agent** | The installer writes project skills under `.agents/skills/`, a documented project discovery location shared with other tools. Hermes may require explicit repository trust before loading them. | Each named package skill can be selected as a slash skill. Command prompts are packaged as separate skills except the duplicate `design-studio`, which uses the canonical orchestrator skill. | [Skills system](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills). Installed executable unavailable in this environment; verify discovery, trust, slash invocation and session refresh on a supported installation. |
| **Claude Code** | The installer writes native skill directories under `.claude/skills/`. | Skills can be selected by slash name and invoked automatically when relevant. Portable commands are converted to skills; command metadata is normalized and prompts kept as Markdown. | [Claude Code skills](https://code.claude.com/docs/en/skills). CLI v2.1.332 is present; perform a project-scoped invocation smoke test before claiming discovery. |
| **OpenAI Codex** | The installer writes native skill directories under `.agents/skills/`. | Skill invocation is the primary interface. Command prompts are packaged as named skills; no arbitrary native slash commands are claimed. | [Skills](https://developers.openai.com/api/docs/guides/tools-skills) and [Codex installation reference](https://developers.openai.com/api/reference/cli). CLI 0.172.0 is present; verify skill listing/loading and behavior. |
| **OpenCode** | The installer uses the documented compatibility location `.agents/skills/`, which OpenCode scans alongside `.opencode/skills/`. | Prompts are discoverable skills loaded by relevance or `@skill-id`; this installer does not claim native `/command` generation. | [OpenCode skills](https://opencode.ai/docs/skills/). The installed executable could not start on this Windows environment; runtime testing is pending. |
| **T3 Code** | T3 runs a selected provider in its server-side workspace. `--client t3 --provider <claude|codex|opencode>` writes the provider's native project skill format into the specified workspace. | Availability is determined by the selected provider. There is no T3-specific skill schema. | [ACP providers](https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-acp.md), [Claude provider](https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-claude.md). T3 v0.1.13 is present; server startup, workspace path and provider discovery remain unverified. |

## Packaging and fallback

The repository's `skills/`, `commands/`, workflows, templates and knowledge base remain canonical. Native installations bundle local Markdown references into each relevant skill so it works without access to the original checkout. Do not rely on the portable `.skills/pack` path as native discovery. Command prompts are converted to native skills to support automatic matching; do not imply identical slash syntax or invocation across clients.

Document exactly which files are installed, where they live, how a user invokes a representative skill or command, how to refresh the client, and how to remove pack-owned files without deleting user work. User and project scope have different filesystem roots; respect environment overrides and never silently modify unrelated client settings. Detect same-name command/skill conflicts before writing. Until the [verification plan](client-verification-plan.md) passes for a specific version and provider, label the corresponding integration unverified.
