---
title: Hermes Ultimate Design & Branding Agent Pack
summary: Reference-led design prompts and workflows for Hermes Agent, Claude, Codex, Cursor, OpenCode and VS Code.
applies-to:
  - Hermes Agent
  - Claude
  - OpenAI Codex
  - Cursor
  - OpenCode
  - Visual Studio Code
---

# Hermes Ultimate Design & Branding Agent Pack

**A reference-led design system for AI coding agents.** Build sharper brands, interfaces and digital products with direct prompts, repeatable workflows, accessible design rules and practical handoff guidance.

[![GitHub stars](https://img.shields.io/github/stars/iDorgham/Ultimate-Design-Agent-Pack?style=flat-square)](https://github.com/iDorgham/Ultimate-Design-Agent-Pack/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/iDorgham/Ultimate-Design-Agent-Pack?style=flat-square)](https://github.com/iDorgham/Ultimate-Design-Agent-Pack/network/members)
[![GitHub issues](https://img.shields.io/github/issues/iDorgham/Ultimate-Design-Agent-Pack?style=flat-square)](https://github.com/iDorgham/Ultimate-Design-Agent-Pack/issues)
[![License](https://img.shields.io/github/license/iDorgham/Ultimate-Design-Agent-Pack?style=flat-square)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/iDorgham/Ultimate-Design-Agent-Pack?style=flat-square)](https://github.com/iDorgham/Ultimate-Design-Agent-Pack/commits/main)
![Targets: Hermes Agent, Claude, Codex, Cursor, OpenCode and VS Code](https://img.shields.io/badge/targets-Hermes%20%7C%20Claude%20%7C%20Codex%20%7C%20Cursor%20%7C%20OpenCode%20%7C%20VS%20Code-5267DF?style=flat-square)

> **Design with intent.** Start from the brief and visual evidence. Explore distinct directions before implementation. Test the result for accessibility, responsiveness and real-world use.

## Contents

- [What this pack does](#what-this-pack-does)
- [Quick start](#quick-start)
- [Supported tools](#supported-tools)
- [What's inside](#whats-inside)
- [Design workflow](#design-workflow)
- [MCP setup](#mcp-setup)
- [Quality principles](#quality-principles)
- [Installer options](#installer-options)
- [Contributing](#contributing)
- [License](#license)

## What this pack does

The pack combines agent-facing commands, longer project workflows, a design knowledge base and installation helpers. Its goal is to replace generic output with a deliberate process: understand the audience, study references, choose a direction, build incrementally and validate the result.

It is a **portable Markdown prompt pack**, not a plugin or extension for every editor. Prompts can be pasted into a session or copied into a tool's native instruction or command location. Native command discovery varies by product and version; check that tool's documentation before configuring it.

## Quick start

Clone the repository and preview the installer before copying any files.

```bash
git clone https://github.com/iDorgham/Ultimate-Design-Agent-Pack.git
cd Ultimate-Design-Agent-Pack
bash install.sh --dir "$HOME" --dry-run
```

Apply the installation after reviewing the plan:

```bash
bash install.sh --dir "$HOME"
```

On Windows Command Prompt, preview first:

```bat
install.bat --dir "%USERPROFILE%" --dry-run
```

Existing destination files are skipped by default. Add `--force` only when you intend to replace them; the installer saves timestamped backups first.

## Supported tools

The prompts and workflows are plain Markdown, so they can be used as context or adapted to each product's instruction mechanism. The included installer writes to shared destinations; it does **not** configure native discovery for every client automatically.

| Tool | Intended use | Integration note |
|---|---|---|
| Hermes Agent | Load design prompts and workflow guidance into agent sessions. | Use Markdown files as reusable task instructions; follow your Hermes setup for skill discovery. |
| Claude | Use command-style prompts and project guidance. | Adapt frontmatter and file placement to the Claude product and version you use. |
| OpenAI Codex | Use design prompts as task instructions and project guidance. | Copy or reference the relevant Markdown in the supported Codex context workflow. |
| Cursor | Use prompts during design and implementation work. | Adapt the files to the Cursor rules or command features available in your installed version. |
| OpenCode | Use the prompts as reusable design instructions. | Follow the installed OpenCode version's agent and command conventions. |
| Visual Studio Code | Use with a compatible coding agent or extension hosted in VS Code. | VS Code is the editor host; agent features and prompt discovery depend on the extension. |

The pack does not claim that each client has been tested with a native installer adapter. Contributions that add and verify per-client installation targets are welcome.

## What's inside

| Directory | Contents | Use it when |
|---|---|---|
| [`commands/`](commands/) | Six direct prompts for brand direction, logos, palettes, visual systems, UI library selection and audits. | You need a focused task with clear inputs and a quality checklist. |
| [`workflows/`](workflows/) | Staged guides for logo design, UI/UX, branding, social content and website redesign. | The work has multiple phases, reviews or handoffs. |
| [`knowledge-base/`](knowledge-base/) | Video references, skill index, library decision tree and anti-slop criteria. | You need design context, selection criteria or source attribution. |
| [`tutorials/`](tutorials/) | Practical guidance for Cook, Impeccable and Taste Skill. | You are evaluating an optional external skill or need a manual fallback. |
| [`templates/`](templates/) | Canonical structure for agent-facing commands. | You are adding a new prompt to the pack. |
| Repository root | Bash and Windows installers, manifest, MCP example and license. | You are setting up or adapting the pack. |

## Design workflow

1. **Discover:** Clarify the audience, problem, requirements and constraints.
2. **Reference:** Inspect visual examples and record the principles worth learning from them.
3. **Explore:** Offer distinct art directions or concepts before committing to implementation.
4. **Build:** Implement approved decisions in small, reviewable steps.
5. **Validate:** Check the real interface for keyboard access, contrast, responsive behavior and task completion.
6. **Handoff:** Deliver the source, usage notes, test evidence and open issues.

Start with [`/brand-master`](commands/brand-master.md) for a broad brand or interface project, or choose a task-specific prompt from the [`commands/`](commands/) directory.

## MCP setup

[`mcp-config.json`](mcp-config.json) is a JSON-shaped example with entries for `mobbin`, `higgsfield`, `inspo` and `awards`. Connection values are intentionally `REPLACE_ME`. Obtain verified provider instructions and credentials before enabling a server. MCP configuration formats differ between clients, so adapt the example rather than copying it blindly. Never commit secrets.

## Quality principles

- **Taste over templates:** Tie layout, type and color choices to the product and its audience.
- **References over vague adjectives:** Describe what a reference does; do not copy its protected expression.
- **Accessibility throughout:** Check contrast, keyboard operation, focus states, zoom and reduced motion.
- **Real content over placeholders:** Use realistic copy to test hierarchy and responsive behavior.
- **Iterate with evidence:** Ask for specific feedback, fix observed issues and retest.
- **No false claims:** Do not report tests, tool support, package identities or compliance checks that have not been verified.

See [`anti-slop-ban-list.md`](knowledge-base/anti-slop-ban-list.md) for concrete visual patterns to question and alternatives to consider.

## Installer options

| Option | Behavior |
|---|---|
| `--dir <path>` | Select the destination directory. Defaults to the current working directory. |
| `--dry-run` | Show the copy plan without creating or changing files. |
| `--force` | Back up existing files with a timestamp before replacing them. |
| `--no-skills` | Suppress the external skill install-command listing. |

The installer copies commands into `.commands/`, workflows into `.workflows/`, and references and tutorials into `.skills/`. It does not configure an editor, write credentials or install external skills. Package handles remain unverified in the skill index; do not run placeholder install strings.

## Using the pack across tools

Start from the same Markdown source in this repository, then load or paste the relevant prompt using the client’s own supported workflow. Keep the pack files as the source of truth so edits do not drift between copies.

For project-specific rules, select only the files relevant to the task. A brand strategy session may need `brand-master.md` and the anti-slop guide; a focused accessibility review may need `audit.md` alone. Provide the agent with the project files and context it is allowed to inspect.

The VS Code badge identifies VS Code as a target editing environment, not a separate agent runtime. Actual command behavior depends on the coding agent extension installed in VS Code. The current installer does not create extension-specific configuration files.

Badges at the top show repository metadata and intended client targets. A target badge does not certify native integration, test coverage or endorsement by that product's vendor. Check the compatibility notes above before relying on automatic command discovery.

## Contributing

Contribute focused improvements with reproducible examples. When adding a client adapter, document its supported product and version, destination paths, fallback behavior and validation steps. Keep user credentials and client-specific private data out of the repository.

Before submitting a change, check the manifest and installer lists, parse both JSON files, run the available installer preview, and note which tests were actually performed. Do not invent external package identifiers or claim unsupported native integrations.

## License

Released under the [MIT License](LICENSE).
