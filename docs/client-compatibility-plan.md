---
title: Client Compatibility and Integration Plan
summary: Planned native integration for Hermes, Claude Code, Codex, OpenCode and T3 Code.
---

# Client Compatibility and Integration Plan

**Status:** Research and implementation plan, not a compatibility certification. Documentation reviewed 29 November 2026; no client discovery or invocation tests were performed for this plan. An experimental project-scoped Codex skill adapter has file-level tests. Record the exact client version and source revision when implementing and testing. Existing portable files work as manually supplied context.

## Capability map

| Environment | Documented behavior and planned integration | Native commands and limits | Evidence / remaining work |
|---|---|---|---|
| **Hermes Agent** | Install complete skills into the documented project or profile skill location, respecting the selected profile and configured paths. The default user skill root is `~/.hermes/skills/`; confirm the project path and profile overrides in the installed version before implementing. | Installed skills are documented as slash commands. Package command prompts as separately named skills only when their names do not collide. | [Skills system](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills) and [working with skills](https://hermes-agent.nousresearch.com/docs/guides/work-with-skills). Verify discovery, slash invocation and session refresh. |
| **Claude Code** | Install skill directories to the documented project `.claude/skills/` or user `~/.claude/skills/` location, accounting for an explicitly configured Claude directory. | Claude skills can be invoked as slash commands. Convert portable command prompts into appropriately named skills; check conflicts and Claude-specific frontmatter before generating. | [Claude Code skills](https://code.claude.com/docs/en/skills). Test both skill loading and command invocation. |
| **OpenAI Codex** | Plan skill installation under project `.agents/skills/` and user `~/.agents/skills/`, subject to current official documentation and actual version checks. Preserve full skill directories and supporting files. | Treat direct skill selection/invocation as the primary interface. Do not promise arbitrary native slash commands without a documented and tested mechanism. | [OpenAI CLI installation reference](https://developers.openai.com/api/reference/cli); verify Codex-specific discovery and scope using current official Codex documentation and the installed client. |
| **OpenCode** | Install complete skills under project `.opencode/skills/` or user `~/.config/opencode/skills/`; test permissions and overlapping compatibility paths. | Generate native Markdown commands under `.opencode/commands/` or `~/.config/opencode/commands/`, translating argument handling according to its specification. | [OpenCode skills](https://opencode.ai/docs/skills/) and [commands](https://opencode.ai/docs/commands/). Test discovery, invocation and arguments. |
| **T3 Code** | Treat T3 as a host: select the underlying supported provider and install for that provider in the environment and workspace where its agent runs. No T3-specific skill directory is assumed. | Test each supported provider's actual skill/command surface within T3; availability and UI presentation depend on provider and protocol. | [T3 provider documentation](https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-acp.md) and [Claude provider](https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-claude.md). Test Codex, Claude and OpenCode providers independently; Hermes through T3 is unverified. |

## Packaging and fallback

The repository's `skills/`, `commands/`, workflows, templates and knowledge base remain canonical. Native installations must preserve or include referenced supporting resources so copied skills work without access to the original repository. Do not rely on the existing `.skills/pack` location as native discovery. Translate command metadata and arguments only where supported; use manual loading for unsupported features rather than pretending every client supports identical slash commands.

Document exactly which files are installed, where they live, how a user invokes a representative skill or command, how to refresh the client, and how to remove pack-owned files without deleting user work. User and project scope have different filesystem roots; respect environment overrides and never silently modify unrelated client settings. Detect same-name command/skill conflicts before writing. Until the [verification plan](client-verification-plan.md) passes for a specific version and provider, label the corresponding integration unverified.
