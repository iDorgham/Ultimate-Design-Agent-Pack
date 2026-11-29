---
title: Agent Skill Installation Guide
summary: Install this pack's portable Agent Skills in supported agents and understand the limits of one-click setup.
applies-to:
  - Hermes Agent
  - Claude Code
  - OpenAI Codex
  - Cursor
  - OpenCode
  - Visual Studio Code with GitHub Copilot
---

# Agent Skill Installation Guide

## Install this pack's skills

The repository uses the open Agent Skills directory format: each skill is a folder containing a `SKILL.md` file with YAML frontmatter and Markdown instructions. The current pack-owned skills are under `skills/`.

The Vercel Skills CLI documents installation from a GitHub repository, selection of skills and target agents, and project- or user-scope installation. Its official agent matrix includes Hermes Agent, Claude Code, Codex, Cursor, OpenCode and GitHub Copilot. For VS Code, select `github-copilot` when using Copilot's agent features; VS Code itself is the editor host, not a separate agent runtime.

```bash
npx skills add iDorgham/Ultimate-Design-Agent-Pack --all \
  --agent hermes-agent \
  --agent claude-code \
  --agent codex \
  --agent cursor \
  --agent opencode \
  --agent github-copilot \
  --copy
```

This installs the skills into the current project using file copies rather than symlinks. To make them available across projects, add `--global`. Review the CLI prompt before accepting any overwrite or destination choice. The Vercel CLI README states Node.js 22.20 or later is required. Use the CLI's own `npx skills --help` output if its options have changed.

## Use a source skill without installing it

The Vercel Skills CLI also supports generating a prompt from a source skill without adding it to the project:

```bash
npx skills use vercel-labs/agent-skills@web-design-guidelines
```

For a third-party repository, first inspect its `SKILL.md`, license and installation notes. Do not treat every GitHub repository in the index as an Agent Skill: some links are tools, MCP servers, component libraries, catalogs or complete frameworks. Install only entries explicitly marked as a skill and with a discoverable source file.

## How the client targets map

The CLI's published agent matrix lists these current project skill paths:

| Target | CLI agent value | Project skill directory |
|---|---|---|
| Hermes Agent | `hermes-agent` | `.hermes/skills/` |
| Claude Code | `claude-code` | `.claude/skills/` |
| OpenAI Codex | `codex` | `.agents/skills/` |
| Cursor | `cursor` | `.agents/skills/` |
| OpenCode | `opencode` | `.agents/skills/` |
| VS Code with GitHub Copilot | `github-copilot` | `.agents/skills/` |

VS Code integration depends on the coding agent extension. This pack targets GitHub Copilot's documented agent support; it does not install a separate VS Code extension or configure unrelated extensions.

## Skills are not slash commands

Agent Skills are reusable instructions that the agent activates when relevant. A slash command is a separate client-specific feature. The pack's `commands/` files are portable, copy-pasteable prompts; the `/name` trigger is a convenient invocation convention, not a guarantee that every client will register a native slash command. See the client-specific notes in the README before expecting automatic command discovery.

Subcommands such as `/ui-design /flow` are also portable prompt conventions, not registered nested commands. See `knowledge-base/command-routing.md` for scoping, sequences, fallbacks, and installed paths. If a client intercepts slash syntax, invoke the relevant skill using its supported syntax and express the operation in ordinary language.

## Create and validate skills

A skill requires a directory and `SKILL.md` with `name` and `description` frontmatter. The specification limits names to lowercase letters, digits and single hyphens, with a maximum of 64 characters. Keep the main skill file focused; place detailed references in supporting files when needed.

```bash
npx skills init my-skill
```

The Agent Skills specification recommends progressive disclosure and suggests keeping each `SKILL.md` under 500 lines. A reference validator is available in the official Agent Skills project as `skills-ref validate <skill-directory>`.

## Third-party repositories and safety

This pack links to upstream sources rather than copying their full skill text. That keeps attribution and licensing with the original authors and prevents the pack from silently distributing stale or incompatible content. Check the repository's license, current skill file, required tools and target-agent support before installing.

Do not paste API keys into configuration files, shell history, or a repository. MCP server setup is provider- and client-specific. The illustrative example at `docs/reference/mcp-config.example.json` is not a working configuration; verify the provider's official setup guide and package identifier before use.

## Sources

- [Vercel Skills CLI repository and quick-start](https://github.com/vercel-labs/skills)
- [Vercel Skills CLI supported agents and install paths](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)
- [Vercel Skills CLI command reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)
- [Vercel Skills CLI skill format and discovery](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md)
- [Agent Skills specification](https://agentskills.io/specification)
- [GitHub CLI `gh skill install` manual](https://cli.github.com/manual/gh_skill_install) (a separate, evolving CLI with its own supported-agent list)
