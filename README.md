---
title: Hermes Ultimate Design & Branding Agent Pack
summary: Reference-led design prompts and workflows targeting Hermes Agent, Claude Code, Codex, OpenCode and T3 Code.
applies-to:
  - Hermes Agent
  - Claude
  - OpenAI Codex
  - Cursor
  - OpenCode
  - T3 Code
  - Visual Studio Code
---

# Hermes Ultimate Design & Branding Agent Pack

**A reference-led design system for AI coding agents.** Build sharper brands, interfaces and digital products with direct prompts, repeatable workflows, accessible design rules and practical handoff guidance.

[![GitHub stars](https://img.shields.io/github/stars/iDorgham/Ultimate-Design-Agent-Pack?style=flat-square)](https://github.com/iDorgham/Ultimate-Design-Agent-Pack/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/iDorgham/Ultimate-Design-Agent-Pack?style=flat-square)](https://github.com/iDorgham/Ultimate-Design-Agent-Pack/network/members)
[![GitHub issues](https://img.shields.io/github/issues/iDorgham/Ultimate-Design-Agent-Pack?style=flat-square)](https://github.com/iDorgham/Ultimate-Design-Agent-Pack/issues)
[![License](https://img.shields.io/github/license/iDorgham/Ultimate-Design-Agent-Pack?style=flat-square)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/iDorgham/Ultimate-Design-Agent-Pack?style=flat-square)](https://github.com/iDorgham/Ultimate-Design-Agent-Pack/commits/main)
![Planned integration targets: Hermes, Claude Code, Codex, OpenCode and T3 Code](https://img.shields.io/badge/planned%20integrations-Hermes%20%7C%20Claude%20Code%20%7C%20Codex%20%7C%20OpenCode%20%7C%20T3%20Code-5267DF?style=flat-square)

> **Design with intent.** Start from the brief and visual evidence. Explore distinct directions before implementation. Test the result for accessibility, responsiveness and real-world use.

## Contents

- [What this pack does](#what-this-pack-does)
- [Quick start](#quick-start)
- [Supported tools](#supported-tools)
- [What's inside](#whats-inside)
- [Design workflow](#design-workflow)
- [Project status and roadmap](#project-status-and-roadmap)
- [MCP setup](#mcp-setup)
- [Quality principles](#quality-principles)
- [Installer options](#installer-options)
- [Contributing](#contributing)
- [License](#license)

## What this pack does

The pack combines agent-facing commands, longer project workflows, a design knowledge base and installation helpers. Its goal is to replace generic output with a deliberate process: understand the audience, study references, choose a direction, build incrementally and validate the result.

It is a **portable Markdown prompt pack**, not a plugin or extension for every editor. Prompts can be pasted into a session or copied into a tool's native instruction or command location. Native command discovery varies by product and version; check that tool's documentation before configuring it.

## Quick start

Install Python 3.9 or newer, clone the repository, and preview the installer before copying any files. These commands copy the pack to your user directory; replace `"$HOME"` with an existing project directory for project-local copies.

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

The Windows equivalent to apply the portable installation is `install.bat --dir "%USERPROFILE%"`. From PowerShell use `./install.bat --dir $HOME --dry-run` to preview. Portable installation copies files without registering commands or configuring skill discovery.

## Supported tools

The prompts and workflows are plain Markdown, so they can be used as context or adapted to each product's instruction mechanism. The included installer writes to shared destinations; it does **not** configure native discovery for every client automatically.

| Tool | Intended use | Integration note |
|---|---|---|
| Hermes Agent | Load design prompts and workflow guidance into agent sessions. | Use Markdown files as reusable task instructions; follow your Hermes setup for skill discovery. |
| Claude | Use command-style prompts and project guidance. | Adapt frontmatter and file placement to the Claude product and version you use. |
| OpenAI Codex | Use skills and prompts as design guidance. | Experimental project-scope skill installation is available; native discovery has not yet been verified. |
| Cursor | Use prompts during design and implementation work. | Adapt the files to the Cursor rules or command features available in your installed version. |
| OpenCode | Use the prompts as reusable design instructions. | Follow the installed OpenCode version's agent and command conventions. |
| T3 Code | Use pack instructions through a configured agent provider. | Native behavior depends on the selected provider and workspace; the pack's T3 integrations have not been tested. |
| Visual Studio Code | Use with a compatible coding agent or extension hosted in VS Code. | VS Code is the editor host; agent features and prompt discovery depend on the extension. |

The pack does not claim that each client has been tested with a native installer adapter. Contributions that add and verify per-client installation targets are welcome.

## What's inside

| Directory | Contents | Use it when |
|---|---|---|
| [`commands/`](commands/) | Thirteen portable prompts for strategy, naming, voice, logos, interfaces, systems and audits. | You need a focused task with clear inputs and a quality checklist. |
| [`skills/`](skills/) | Thirteen pack-owned Agent Skills for strategy, identity, interfaces, critique, accessibility and handoff. | You need a reusable specialist instruction. |
| [`workflows/`](workflows/) | Staged guides for logo design, UI/UX, branding, social content and website redesign. | The work has multiple phases, reviews or handoffs. |
| [`knowledge-base/`](knowledge-base/) | Video references, skill index, library decision tree and anti-slop criteria. | You need design context, selection criteria or source attribution. |
| [`tutorials/`](tutorials/) | Practical guidance for Cook, Impeccable and Taste Skill. | You are evaluating an optional external skill or need a manual fallback. |
| [`templates/`](templates/) | Command structure and a shared project record. | You are authoring a prompt or recording a project's decisions and evidence. |
| [`examples/`](examples/) | Illustrative briefs and expected handoffs for three production journeys. | You need a concrete walkthrough. |
| Repository root | Bash and Windows installers, manifest, MCP example and license. | You are setting up or adapting the pack. |

## Design workflow

1. **Discover:** Clarify the audience, problem, requirements and constraints.
2. **Reference:** Inspect visual examples and record the principles worth learning from them.
3. **Explore:** Offer distinct art directions or concepts before committing to implementation.
4. **Build:** Implement approved decisions in small, reviewable steps.
5. **Validate:** Check the real interface for keyboard access, contrast, responsive behavior and task completion.
6. **Handoff:** Deliver the source, usage notes, test evidence and open issues.

Use the [production routing guide](workflows/production-routing.md), [project record](templates/project-record.md), and [art direction framework](knowledge-base/art-direction.md) to carry evidence and decisions between stages. Start with [design-studio](skills/design-studio/SKILL.md) for a broad project, or choose a focused prompt from [`commands/`](commands/). In a client that does not discover these files, provide the relevant Markdown to the agent as context. `/brand-master` and similar labels are invocation conventions, not guaranteed registered slash commands.

The routing guide refers to repository paths. After copying with the installer, find the same resources under `.workflows/`, `.commands/`, `.skills/pack/`, `.skills/templates/`, and `.skills/knowledge-base/` in the selected destination. Load those copies explicitly if your client cannot resolve repository paths. The [installation guide](knowledge-base/agent-skill-installation.md) describes a separate optional skill-installation approach; verify client support and published repository contents before relying on it.

## Project status and roadmap

The working pack contains 13 portable commands, 13 skills and six workflows. Its installer and local checks are implemented; a Windows preview and isolated Python installer tests have passed. An experimental project-scoped Codex skill installer is implemented and tested at the file level; actual client discovery and invocation remain unverified. Native integrations for Hermes Agent, Claude Code, OpenCode and T3 Code are planned. The Bash wrapper still needs verification in a suitable environment. The example journeys are illustrative, not completed client projects or user studies.

Read the [product requirements](docs/PRD.md) and [audit and improvement plan](docs/improvement-plan.md) for the product goals, completed foundations and remaining priorities. The [client compatibility](docs/client-compatibility-plan.md), [integration implementation](docs/client-integration-implementation-plan.md), and [verification and release](docs/client-verification-plan.md) plans define the target behavior and evidence needed before claiming support. Research notes are AI-generated secondary material; see [research provenance](research/README.md) before using their claims.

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
| `--no-skills` | Suppress the external skill reference listing; pack-owned skills are still copied. |

To preview the experimental Codex project adapter, pass an existing project directory:

```bash
python scripts/install.py --client codex --scope project --project-root /path/to/project --dry-run
```

Remove `--dry-run` to copy skills and their supporting references into the project's `.agents/skills/` directory. It skips existing files by default and supports `--force` backups. The portable `--dir` option cannot be combined with the native adapter. This adapter does not install the portable command prompts or register slash commands. Client discovery has not yet been verified.

The manifest-driven installer copies commands into `.commands/`, workflows into `.workflows/`, and skills, templates, references, examples and tutorials into `.skills/`. The `.skills/pack/` copies are portable source files; this location is not a promise of automatic skill discovery. It does not configure an editor, write credentials or install external skills. Package handles remain unverified in the skill index; do not run placeholder install strings.

## Using the pack across tools

Start from the same Markdown source in this repository, then load or paste the relevant prompt using the client’s own supported workflow. Keep the pack files as the source of truth so edits do not drift between copies.

For project-specific rules, select only the files relevant to the task. A brand strategy session may need `brand-master.md` and the anti-slop guide; a focused accessibility review may need `audit.md` alone. Provide the agent with the project files and context it is allowed to inspect.

VS Code is an editing environment, not a separate agent runtime. Actual command behavior depends on the coding agent extension installed in VS Code. The current installer does not create extension-specific configuration files.

Badges at the top show repository metadata and intended client targets. A target badge does not certify native integration, test coverage or endorsement by that product's vendor. Check the compatibility notes above before relying on automatic command discovery.

## Contributing

Contribute focused improvements with reproducible examples. When adding a client adapter, document its supported product and version, destination paths, fallback behavior and validation steps. Keep user credentials and client-specific private data out of the repository.

Before submitting a change, run `python scripts/check_pack.py` and `python -m unittest discover -s tests`, preview the appropriate installer, and note which checks were actually performed. See [research provenance](research/README.md) before using video-analysis claims. Do not invent external package identifiers or claim unsupported native integrations.

## License

Released under the [MIT License](LICENSE).
