---
title: Hermes Design Pack
summary: A reference-led toolkit for designing brands, interfaces, and campaigns with AI agents.
applies-to:
  - Hermes Agent
  - Claude Code
  - OpenAI Codex
  - OpenCode
  - T3 Code
---

# Hermes Design Pack

### Give your AI agent a better design process.

Turn a brief into a thoughtful brand, interface, or campaign with reusable design skills, practical prompts, and workflows that help you explore directions, critique the details, and hand off usable work.

[Get started](#get-started) · [Choose a starting point](#choose-a-starting-point) · [How it works](#how-it-works) · [Compatibility](#compatibility) · [Project roadmap](#project-roadmap)

[![License: MIT](https://img.shields.io/badge/license-MIT-1f6f58?style=flat-square)](LICENSE)
![13 skills](https://img.shields.io/badge/skills-13-334e68?style=flat-square)
![13 prompts](https://img.shields.io/badge/prompts-13-334e68?style=flat-square)
![6 workflows](https://img.shields.io/badge/workflows-6-334e68?style=flat-square)

> **The idea:** Start with the people and the problem. Study references. Explore distinct visual directions. Refine against evidence. Deliver work someone else can use.

## What you can make

- **A brand with a point of view:** clarify positioning and voice, explore logo concepts, and develop a visual identity.
- **An interface that works:** map user journeys, design responsive states, review accessibility, and prepare an implementation handoff.
- **A more consistent campaign:** turn approved facts into channel-ready creative briefs, content, and production guidance.
- **A stronger existing design:** run an evidence-led critique and turn feedback into specific, testable revisions.

The pack provides **instructions and supporting material**, not a standalone design app. Your agent's available tools determine whether it can research, create images, edit files, or run tests. You remain in control of the brief, decisions, and final output.

## Get started

You need [Python 3.9 or newer](https://www.python.org/downloads/) and Git. Clone the repository, then preview the portable installation:

```bash
git clone https://github.com/iDorgham/Ultimate-Design-Agent-Pack.git
cd Ultimate-Design-Agent-Pack
python scripts/install.py --dir . --dry-run
```

On systems where `python` points to Python 2 or is unavailable, use `python3`. To install into the current project after reviewing the preview:

```bash
python scripts/install.py --dir .
```

The destination must already exist. Choose another existing project directory with `--dir /path/to/project`, or use your home directory for a personal copy. Existing files are skipped; `--force` backs them up before replacement. The installer does not install external skills, configure your agent, or register portable prompts as slash commands.

Prefer a shell wrapper? Run `bash install.sh --dir . --dry-run` on Unix-like systems or `install.bat --dir . --dry-run` in Windows Command Prompt. In PowerShell, use `./install.bat --dir . --dry-run`. Remove `--dry-run` when ready. The Bash wrapper has not yet been verified in a working Unix environment.

### Install native project skills

The installer can package the skills and command prompts for project-level discovery in supported clients. Preview the target first:

```bash
python scripts/install.py --client codex --scope project --project-root /path/to/project --dry-run
```

Choose `claude`, `hermes`, or `opencode` in place of `codex` for the corresponding project adapter. Codex, Hermes, and OpenCode use the shared `.agents/skills/` project convention; Claude Code uses `.claude/skills/`. Command prompts are packaged as named skills so they can be discovered and selected in these clients. Existing files are skipped unless `--force` is supplied, which backs up replaced files first. Native discovery and invocation still need smoke tests in each client; use the portable prompts manually if a client does not find them.

Hermes may ask you to trust the repository before loading project skills. T3 Code runs a selected provider in its server-side workspace; install for that provider into the same workspace path:

```bash
python scripts/install.py --client t3 --provider claude --scope project --project-root /server/workspace/project --dry-run
```

Use `--provider codex` or `--provider opencode` to match the provider selected in T3. This does not create a T3-specific skill format or install to a local folder that differs from the provider workspace. The T3 host and provider combinations remain unverified until tested in T3.

## Choose a starting point

| I want to… | Start here | What to give your agent |
|---|---|---|
| Develop a complete design direction | [Design Studio](skills/design-studio/SKILL.md) | Your goal, audience, existing assets, constraints, and any references. |
| Create a brand or logo | [Brand Strategy](skills/brand-strategy/SKILL.md) and [Logo Craft](skills/logo-craft/SKILL.md) | The name, audience, positioning, and where the identity will appear. |
| Design or improve an interface | [Interface Design](skills/interface-design/SKILL.md) | The product, primary user task, current screens or code, and target devices. |
| Review a design | [Design Critique](skills/design-critique/SKILL.md) | A screenshot, prototype, or implementation, plus its goal and audience. |
| Prepare a campaign | [Social Brand Kit](skills/social-brand-kit/SKILL.md) | The audience, message, channel, approved facts, and available assets. |

**In your agent:** Describe the task in your own words; you do not need to know a slash command. Load the relevant `SKILL.md` or [command prompt](commands/) and give the agent access to your project files and references when appropriate. For example:

> Use the Design Studio skill to improve our appointment-booking flow. Our main users are returning patients on mobile. Review the current project, propose two distinct visual directions, and identify the states and accessibility checks needed before handoff.

Use the [production routing guide](workflows/production-routing.md) for an end-to-end project and the [project record](templates/project-record.md) to carry decisions and evidence between stages. Prompt labels such as `/brand-master` are conventions unless your client actually registers them.

For work that spans multiple sessions, use the [project memory snapshot](templates/project-memory.md): keep a short current brief and next step, record meaningful decisions, and link detailed research and files. For work across several projects, the optional [workspace memory index](templates/workspace-memory.md) stores only stable preferences and links to project records. This layered setup avoids copying full conversations into every task: use the conversation for immediate context, a compact recap for session continuity, the project snapshot for current state, and linked records for detailed evidence. Design Studio is instructed to reuse prior answers, check project context before asking, and keep discovery conversational rather than repeating intake.

## How it works

1. **Discover** the audience, task, constraints, existing work, and success criteria.
2. **Research** relevant visual references and record what they actually demonstrate.
3. **Explore** distinct concepts and explain their creative and practical tradeoffs.
4. **Develop** the chosen direction with realistic content, reusable decisions, and appropriate production detail.
5. **Critique and verify** against the brief, recording evidence and checks still needed.
6. **Hand off** source files or specifications, decisions, usage notes, and open issues.

The process scales to the job: a focused critique can be short; a full identity or product flow may need several rounds. The [art-direction framework](knowledge-base/art-direction.md) helps teams explore different styles without imposing a single house aesthetic.

## Compatibility

| Environment | Current path |
|---|---|
| **Hermes Agent** | Use the project installer for `.agents/skills/`; trust the repository when Hermes asks. Discovery and invocation still need a live smoke test. |
| **Claude Code** | Use the project installer for `.claude/skills/`; discovery and invocation still need a live smoke test. |
| **OpenAI Codex** | Use the project installer for `.agents/skills/`; discovery and invocation still need a live smoke test. |
| **OpenCode** | Use the project installer for `.agents/skills/`; runtime validation is pending on this machine. |
| **T3 Code** | Select its Claude, Codex, or OpenCode provider and install into the same server-side project workspace. T3 discovery is not yet verified. |
| **Other agents and editors** | Load or paste the relevant Markdown using the features your client supports. |

Portable copies are installed under `.commands/`, `.workflows/`, and `.skills/` in your chosen destination. Client metadata and allowed-tool fields are conventions, not a universal schema; adapters may need to map or ignore them. Naming a sibling skill or workflow does not guarantee a client will load or invoke it: make the relevant Markdown available in context and use only tools the client actually provides. In installed copies, repository paths mentioned in guidance may need to be mapped to the installed locations. See the [agent skill installation guide](knowledge-base/agent-skill-installation.md) for additional options and limitations.

## Explore the pack

| Directory | What's inside |
|---|---|
| [skills/](skills/) | Focused instructions for strategy, identity, interfaces, critique, motion, accessibility, and handoff. |
| [commands/](commands/) | Portable prompts for branding, naming, logos, UI design, and audits. |
| [workflows/](workflows/) | Step-by-step guides for branding, UI/UX, social content, and redesign. |
| [knowledge-base/](knowledge-base/) | Art direction, references, library selection, and practical design guidance. |
| [templates/](templates/), [examples/](examples/), and [evaluation/](evaluation/) | Reusable memory and project records, illustrative journeys, and scenario rubrics for all skills and prompts. |
| [docs/](docs/) | Product requirements, integration plans, and historical source material. |
| [research/](research/) | AI-generated video notes, raw outputs, and provenance guidance. |
| [scripts/](scripts/), [tests/](tests/), and [evaluation/](evaluation/) | Installer, pack validation, installer tests, and skill/command scenario rubrics. |

## Project roadmap

The pack is under active development. The portable installer and file-level tests are in place; native client discovery, broader adapters, and real-world creative pilots still need verification. See the [product requirements](docs/product/PRD.md), [audit and improvement plan](docs/plans/improvement-plan.md), and [client integration plans](docs/plans/client-compatibility-plan.md) for progress and acceptance criteria.

Video analyses are AI-generated secondary notes, not verified transcripts. Read [research provenance](research/README.md) and the [video source access audit](research/video-source-audit.md) before relying on their claims. External skill identifiers and the placeholder [MCP configuration](mcp-config.json) require verification before use; never put credentials in the repository.

## Contributing

Contributions are welcome: improve a skill, add a reproducible example, validate a client integration, or make a workflow easier to use. Before submitting changes, run:

```bash
python scripts/check_pack.py
python -m unittest discover -s tests -v
python -m unittest discover -s evaluation -p 'test_*.py' -v
```

Describe the environments and checks actually used. Keep references, licenses, compatibility claims, and limitations accurate.

## License

[MIT](LICENSE)
