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

Reusable design skills and structured workflows for AI-assisted creative work.

Hermes Design Pack helps designers, developers, and small teams turn a brief into a coherent brand, interface, or campaign. It brings together practical prompts, design guidance, and review steps so an AI agent can move from context and references to a usable handoff.

[Get started](#get-started) · [Choose a starting point](#choose-a-starting-point) · [Commands](#commands-and-subcommands) · [Compatibility](#compatibility) · [Contributing](#contributing)

**13 skills** · **13 commands** · **6 workflows** · [MIT license](LICENSE)

---

## What you can do

| Area | From brief to outcome |
|---|---|
| **Brand and identity** | Clarify positioning and voice, explore logo concepts, and develop a visual system. |
| **Product and interface** | Map user journeys, design responsive states, review accessibility, and prepare a handoff. |
| **Campaign and content** | Turn approved facts into creative briefs, channel-ready content, and production guidance. |
| **Review and refinement** | Critique existing work against evidence and prioritize concrete improvements. |

The pack is a collection of **instructions and supporting material**, not a standalone design app. Your agent's available tools determine whether it can research, create images, edit files, or run tests. You remain in control of the brief, decisions, and final output.

## Get started

You need [Python 3.9 or newer](https://www.python.org/downloads/) and Git. Start by cloning the repository and previewing the portable installation:

```bash
git clone https://github.com/iDorgham/Ultimate-Design-Agent-Pack.git
cd Ultimate-Design-Agent-Pack
python scripts/install.py --dir . --dry-run
```

Review the preview, then install into the current directory:

```bash
python scripts/install.py --dir .
```

To install into another project, use `--dir /path/to/project` with an existing directory. Existing files are skipped; `--force` backs them up before replacement. Use `python3` if `python` is unavailable or points to Python 2. The installer does not install external skills, configure your agent, or register portable prompts as slash commands.

<details>
<summary>Shell wrappers</summary>

Run `bash install.sh --dir . --dry-run` on Unix-like systems or `install.bat --dir . --dry-run` in Windows Command Prompt. In PowerShell, use `./install.bat --dir . --dry-run`. Remove `--dry-run` when ready. The Bash wrapper has not yet been verified in a working Unix environment.

</details>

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

**In your agent:** Describe the task in your own words; you do not need to know a slash command. The host may discover Design Studio from its description; if it does not, explicitly ask it to load the Design Studio skill or [command prompt](commands/design-studio.md). Give it access to your project files and references when appropriate. For example:

> Improve our appointment-booking flow for returning patients on mobile. Review the current project, propose two distinct visual directions, and identify the states and accessibility checks needed before handoff.

When Design Studio is active, it chooses relevant skills and stages, explains the route for substantial work, and finishes each response with a Pipeline guide showing current, completed and pending stages and the next action. You can say “skip research,” “return to concepts,” or “show what remains.” It may delegate bounded specialist tasks when your host supports and authorizes subagents; otherwise it performs those roles itself. See [example coordinator scenarios](examples/production-journeys.md#natural-language-coordinator-scenarios).

Use the [production routing guide](workflows/production-routing.md) for an end-to-end project and the [project record](templates/project-record.md) to carry decisions and evidence between stages. Prompt labels such as `/brand-master` are conventions unless your client actually registers them.

### Commands and subcommands

Use a subcommand to request a specific outcome without running the entire prompt. For example:

```text
/ui-design /flow Improve our mobile booking journey
/logo-pro /concepts /stress-test A friendly identity for a repair shop
/design-studio /status
```

Operations in a sequence run in order and share context; dependent work needs a suitable prior output. Use `/help` with a command to list its operations. With no subcommand, the full command applies. You can also say “Use UI Design's flow operation to improve booking.” These are prompt conventions, not guaranteed native slash commands: load the corresponding prompt or skill first, and use your client's invocation syntax if it intercepts slash input. See [command routing](knowledge-base/command-routing.md) for execution and fallback rules.

| Command | Available subcommands (plus `/help`) |
|---|---|
| `/design-studio` | `/route`, `/status`, `/handoff` |
| `/brand-master` | `/brief`, `/directions`, `/review` |
| `/brand-naming` | `/territories`, `/evaluate`, `/shortlist` |
| `/brand-voice` | `/define`, `/examples`, `/review` |
| `/logo-pro` | `/brief`, `/concepts`, `/stress-test`, `/handoff` |
| `/logo-pro-concepts` | `/brief`, `/explore`, `/refine` |
| `/logo-pro-stress-test` | `/sizes`, `/contexts`, `/report` |
| `/ui-design` | `/flow`, `/directions`, `/build`, `/review` |
| `/ui-flow` | `/map`, `/improve`, `/states` |
| `/ui-selector` | `/constraints`, `/compare`, `/recommend` |
| `/palette-pro` | `/explore`, `/tokens`, `/contrast` |
| `/visual-system` | `/type`, `/tokens`, `/motion`, `/review` |
| `/audit` | `/review`, `/accessibility`, `/prioritize` |

### Keep context between sessions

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

For a portable installation, load `.skills/pack/design-studio/SKILL.md` or `.commands/design-studio.md`; map `workflows/` to `.workflows/`, `skills/` to `.skills/pack/`, and `templates/` and `knowledge-base/` to their respective directories under `.skills/`. Native installations bundle the coordinator's explicitly referenced support files under its `references/` directory. Neither format guarantees that a host automatically activates the coordinator or applies its guide to unrelated conversations.

## Explore the pack

The repository root is the project and source-package root. The manifest and install wrappers live here; the directories below hold the reusable pack and its supporting material.

| Directory | What's inside |
|---|---|
| [skills/](skills/) | Focused instructions for strategy, identity, interfaces, critique, motion, accessibility, and handoff. |
| [commands/](commands/) | Portable prompts for branding, naming, logos, UI design, and audits. |
| [workflows/](workflows/) | Step-by-step guides for branding, UI/UX, social content, and redesign. |
| [knowledge-base/](knowledge-base/) | Art direction, references, library selection, and practical design guidance. |
| [templates/](templates/), [examples/](examples/), and [evaluation/](evaluation/) | Reusable memory and project records, illustrative journeys, and scenario rubrics for all skills and prompts. |
| [docs/](docs/) | Product requirements, integration plans, release checklist, example configuration, and historical source material. |
| [research/](research/) | AI-generated video notes, raw outputs, and provenance guidance. |
| [scripts/](scripts/), [tests/](tests/), and [evaluation/](evaluation/) | Installer, pack validation, installer tests, and skill/command scenario rubrics. |

## Project roadmap

The pack is under active development. The portable installer and file-level tests are in place; native client discovery, broader adapters, and real-world creative pilots still need verification. See the [product requirements](docs/product/PRD.md), [audit and improvement plan](docs/plans/improvement-plan.md), and [client integration plans](docs/plans/client-compatibility-plan.md) for progress and acceptance criteria. The [release checklist](docs/releasing/README.md) describes the evidence to collect before tagging and packaging a release.

Video analyses are AI-generated secondary notes, not verified transcripts. Read [research provenance](research/README.md) and the [video source access audit](research/video-source-audit.md) before relying on their claims. External skill identifiers and the illustrative [MCP configuration](docs/reference/mcp-config.example.json) require verification before use; never put credentials in the repository.

## Contributing

Contributions are welcome: improve a skill, add a reproducible example, validate a client integration, or make a workflow easier to use. Before submitting changes, run:

```bash
python scripts/check_pack.py
python -m unittest discover -s tests -v
python -m unittest discover -s evaluation -p 'test_*.py' -v
```

Describe the environments and checks actually used. Keep references, licenses, compatibility claims, and limitations accurate.

## License

Released under the [MIT License](LICENSE).

---

Created by [Dorgham](https://github.com/iDorgham) · [Website](https://dorgham.me)
