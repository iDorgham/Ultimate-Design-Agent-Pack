# Hermes Design Pack

**Bring your agent a rough brief. Leave with design decisions you can build from.** Give it a checkout screen, a logo sketch, or a campaign goal. The pack guides it through the work your brief calls for, from comparing visual directions to checking the selected design and documenting the handoff.

[Installation](#installation) · [First request](#make-your-first-request) · [Commands and subcommands](#commands-and-subcommands) · [Documentation](docs/README.md)

## Installation

Use Git and Python 3.9 or newer. Clone the pack once, then run its installer from the checkout.

```bash
git clone https://github.com/iDorgham/Ultimate-Design-Agent-Pack.git
cd Ultimate-Design-Agent-Pack
```

### Portable install

Choose this if you want Markdown you can open or paste into any agent. Replace the quoted path with an **existing project directory**. Use `.` to try the pack inside this checkout.

```bash
python scripts/install.py --dir "/path/to/your/project" --dry-run
python scripts/install.py --dir "/path/to/your/project"
```

The first line previews the destination files. Run the second after checking that path. Open the destination in your agent and load `.commands/design-studio.md` to begin. The installer skips existing files by default. Use `--force` for an intentional update with backups.

### Arabic content skill

The installer can also set up the pinned [Awesome Arabic Skill](https://github.com/mediabubble-adv/arabic-skill) (v1.2.9, MIT) through its own installer. It asks before running that third-party command. Portable installs cover Claude and Codex; `--client claude|codex|hermes|opencode` covers that client only. T3 Code needs the upstream installer by hand. Options: `--dry-run` shows the planned command, `--yes` runs without prompting, and `--no-arabic` skips the offer. A failure prints a warning and does not stop the design pack install.

### Native project skills

Choose this if you want your client to discover the pack as named skills. From the same checkout, preview the adapter for your client, then repeat the command without `--dry-run` to install.

```bash
python scripts/install.py --client codex --scope project --project-root "/path/to/your/project" --dry-run
```

| Client | Installer choice | Where the skills go in the project |
|---|---|---|
| Codex, Hermes Agent, OpenCode | `--client codex`, `--client hermes`, or `--client opencode` | `.agents/skills/` |
| Claude Code | `--client claude` | `.claude/skills/` |
| T3 Code | `--client t3` plus `--provider claude`, `codex`, or `opencode` | The selected provider's directory in its **server-side workspace**. Use that workspace as `--project-root`. |

#### Install for your user, uninstall and recover

Add `--client claude`, `--client codex`, `--client opencode` or `--client hermes` with `--scope user` (and no `--project-root`) to install into your own skills folder: `~/.claude/skills`, `~/.agents/skills` (Codex and OpenCode, both of which read it) or `~/.hermes/skills`. `--client opencode --scope user` writes `~/.agents/skills`, which Codex also reads. T3 Code uses project scope only. `CLAUDE_CONFIG_DIR` is not honoured by `--scope user` (the Claude Code docs do not state an override), so installs go to `~/.claude/skills`. [Documented roots](docs/reference/client-skill-roots.md). You can repeat `--client` to install several clients in one run.

The installer records what it wrote in `.hermes-pack-owned.json` inside each skills folder. An existing skill with the same name that the pack did not write is reported as `CONFLICT` and skipped; `--force` backs it up first. Skills installed before this file existed show as `CONFLICT` on every run, because nothing records them as pack-owned and, without `--force`, they are skipped and never recorded. If you are upgrading an earlier native install, run once with `--force`: it backs the old files up and records them, and later runs are clean. Clients that share a skills folder (Codex, Hermes and OpenCode all use `.agents/skills` in project scope) share one ownership file with no per-client field, so uninstalling one of them removes the pack for every client using that folder.

```bash
python scripts/install.py --client codex --scope project --project-root "/path/to/your/project" --uninstall --dry-run
python scripts/install.py --client codex --scope project --project-root "/path/to/your/project" --uninstall
python scripts/install.py --client codex --scope project --project-root "/path/to/your/project" --uninstall --restore-backups
```

`--uninstall` removes only files that are unchanged since installation and keeps anything you edited. While backups from a `--force` install remain on disk, the ownership file stays (with no owned files) so `--restore-backups` can put the originals back. Older `.commands/`, `.workflows/` and `.skills/` portable copies are never removed automatically; compare and delete them yourself after testing. After installing or uninstalling, restart or refresh the client as its documentation describes.

Open the target project and select the **Design Studio** skill using your client's skill picker or invocation syntax. Hermes may request repository trust. File-level packaging is tested. Live discovery and invocation across clients and T3 providers remain provisional. If discovery fails, open the installed `design-studio/SKILL.md` in the agent's context. [Installation reference](knowledge-base/agent-skill-installation.md) · [Client verification](docs/plans/client-verification-plan.md)

#### Codex invocation

Codex loads project skills from `.agents/skills/`. Invoke one directly with its skill name, for example:

```text
$ui-design Map the mobile booking journey when the usual slot is full. Focus on the flow operation.
```

For another operation, say it in words: `$logo-pro Develop three logo concepts for this brief.` Codex skills are not shell commands, and the pack's `/ui-design` and `/flow` notation is not a registered Codex slash command. `/skills` opens Codex's skill picker in supported versions; selecting the skill and describing the operation works too. If a skill does not appear after installation, refresh/reopen the project or load `.agents/skills/ui-design/SKILL.md` directly.

<details>
<summary>Python and shell alternatives</summary>

Use `python3` where required. From the checkout, `bash install.sh` on Unix or `.\install.bat` in PowerShell accepts the same arguments as the Python installer. The Bash wrapper still needs a Unix smoke test; see the [compatibility matrix](docs/reference/client-compatibility-matrix.md) and [smoke-test log](docs/reference/client-smoke-test-log.md).

</details>

## Make your first request

With Design Studio loaded, attach a real artifact and describe the decision you need. For example, attach the current booking screen and ask:

> Returning customers abandon booking when their usual slot is full. Map how they could choose another time on mobile. Keep the date picker and show me the empty and fully booked states before we change code.

Expect a proposed flow, the states each step needs, and a **Pipeline guide** showing what is complete and what comes next. You can steer the work in ordinary language: “Keep the second flow and review keyboard navigation.” For a later session, save the chosen route and the next open decision in the [project snapshot](templates/project-memory.md).

| If you already know the job | Start with | Bring |
|---|---|---|
| Choose an identity direction | [Logo Pro](commands/logo-pro.md) | Brand brief, competitors, smallest intended placement |
| Improve a product journey | [UI Design](commands/ui-design.md) | Current screens, primary task, technical constraints |
| Find the highest-impact defects | [Audit](commands/audit.md) | A working page or screenshot and the task it should support |
| Adapt a brand for a campaign | [Social Brand Kit](skills/social-brand-kit/SKILL.md) | Approved message, assets and target channels |
| Turn mixed brand material into a reusable system | [Brand DNA Extraction](skills/brand-dna-extraction/SKILL.md) | Approved files, authorized links and a brand owner |

## Commands and subcommands

A **command** selects a design procedure. A **subcommand** selects an operation within it. In Codex, invoke the installed skill with `$skill-name` and describe the operation in ordinary words. In other clients, use their skill picker or invocation syntax. The slash notation below is a portable prompt convention; it does not register slash commands in every client. If your client reserves slash syntax, write the same request in words.

```text
$ui-design Map the mobile booking journey when the usual slot is full. Use the flow operation.
```

Here, `$ui-design` invokes the interface design skill, “flow operation” scopes the work to the journey, and the rest supplies the brief. UI Design can use the more detailed UI Flow prompt with the same context. The portable form `/ui-design /flow ...` means the same thing where slash syntax is not intercepted by the client.

### Chain operations for a larger brief

For an independent repair shop, start with the brief and concepts in one request:

```text
/logo-pro /brief /concepts Develop a repair-shop mark for a storefront and a small receipt stamp.
```

The agent clarifies consequential gaps first, then uses the agreed brief to develop concept directions. Choose a direction and make its artwork available before testing it. Continue in the same conversation:

```text
/logo-pro /stress-test /handoff Use the selected wrench mark. Check its one-color stamp and prepare sign-maker handoff notes.
```

The stress test supplies evidence for the handoff. If the artwork is missing, the agent can specify the checks and identify the missing input. A physical stamp proof stays open until someone tests it. To switch to another command, start a new request and name the decision or artifact it should inherit. [Routing details](knowledge-base/command-routing.md)

### Command reference

Send `/logo-pro /help` to see its menu. Send `/logo-pro` with a brief to use its full procedure. Operations listed after one command run left to right and share context. An unrecognized operation prompts a choice from the supported menu.

| Command | Available subcommands (plus `/help`) |
|---|---|
| `/design-studio` | `/route`, `/status`, `/handoff`, `/brainstorm`, `/plan` |
| `/content-studio` | `/brainstorm`, `/plan`, `/calendar`, `/preview`, `/workload`, `/select`, `/briefs`, `/designs`, `/scripts`, `/humanize`, `/storyboards`, `/prompts`, `/review`, `/revise`, `/export`, `/results`, `/status`, `/help` |
| `/photo-studio` | `/concept`, `/shot-list`, `/prompts`, `/review` |
| `/video-studio` | `/storyboard`, `/previs`, `/shot-list`, `/prompts`, `/review` |
| `/character-library` | `/create`, `/import`, `/find`, `/use`, `/revise` |
| `/media-tools` | `/compare`, `/prepare`, `/generate`, `/status` |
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

## Explore the pack

- **Plan an end-to-end project** with the [production routing guide](workflows/production-routing.md) and [example journeys](examples/production-journeys.md).
- **Make a design decision** using the [art-direction framework](knowledge-base/art-direction.md), [UI library decision tree](knowledge-base/ui-library-decision-tree.md), or [video research index](knowledge-base/video-references.md).
- **Browse the source** by [skill](skills/), [command](commands/), or [workflow](workflows/). Portable installs place these in `.skills/pack/`, `.commands/`, and `.workflows/`. Templates and knowledge-base files live under `.skills/`. Native skills carry explicitly referenced support files under `references/`.
- **Review the project** in the [documentation index](docs/README.md), including requirements, integration plans, release evidence, and research limitations.

## Contributing

Contributions are welcome: improve a skill, add a reproducible example, validate a client integration, or make a workflow easier to use. Before submitting changes, run:

```bash
python scripts/check_pack.py
python -m unittest discover -s tests -v
python -m unittest discover -s evaluation -p 'test_*.py' -v
```

For the same checks plus prompt trigger/question and executable-mode contracts, run `python scripts/run_qa.py`. It saves UTF-8 logs and a machine-readable summary under ignored `release-artifacts/qa/`.

Describe the environments and checks actually used. Keep references, licenses, compatibility claims, and limitations accurate.

## License

Released under the [MIT License](LICENSE).

---

Created by [Dorgham](https://github.com/iDorgham) · [Website](https://dorgham.me)

## Plan a photo or video production

Ask Design Studio to “plan six stills and two 15-second films using our restaurant and chef.” Choose a brand or personal direction. The [creative production workflow](workflows/creative-production.md) creates a shot folder, prompt batch, timed boards and reference records. Try the [worked restaurant brief](examples/restaurant-production.json) locally with Python 3.9+: `python templates/render-production.py examples/restaurant-production.json restaurant-launch`. Use a new folder for each revision.

Browse the rendered [deliverables sheet](docs/examples/restaurant-launch/02-deliverables.csv), [first reel storyboard](docs/examples/restaurant-launch/videos/V01/storyboard.md), and [shot prompt batch](docs/examples/restaurant-launch/exports/prompt-batch.json).

## Plan a marketing month

Load [Content Studio](commands/content-studio.md) or ask Design Studio: “Plan December for more weekday bookings, and show what we can capture in one afternoon.” The [monthly workflow](workflows/monthly-content-planning.md) connects the campaign objective, approved claims, dated placements, production assets, localization, workload, and changes. Start with the [campaign brief](templates/campaign-brief.md); the agent retrieves only relevant questions from the [12-topic question library](knowledge-base/campaign-question-bank.md).

The Python helper validates an **authored plan** and exports documents; it does not invent creative strategy or render media. Try the fictional [Cairo restaurant campaign](examples/restaurant-campaign.json):

```bash
python templates/plan-campaign.py examples/restaurant-campaign.json december-campaign
python templates/render-production.py december-campaign/exports/production.json december-production
```

The example reconciles 24 placements, 44 still-image uses, and 4 video uses. Unique assets, language variants, and estimated capture/design effort are reported separately. Both commands need new output folders. The outputs are a written campaign plan and production documents—not finished artwork, footage, or published posts. [Filters, dependency impact, schema and limitations](docs/reference/campaign-planner.md).
