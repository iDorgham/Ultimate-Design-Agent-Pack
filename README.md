---
title: Hermes Ultimate Design & Branding Agent Pack
summary: A practical, reference-led kit of agent prompts and workflows for design, branding and UI engineering.
applies-to:
  - Hermes Agent
  - Claude Code
  - Cursor
---

# Hermes Ultimate Design & Branding Agent Pack

A production-oriented collection of direct agent prompts, repeatable workflows, design references, decision aids and setup instructions for building distinctive digital products and brand systems. The pack emphasizes evidence-led art direction, intentional visual references, accessibility, iterative critique and implementation quality instead of default templates. Adapt it to your repository and tools rather than blindly copying it into every project.

## Table of Contents

```text
Quick Start
What's Inside
Features
How It Works
MCP Setup
Compatibility
Working with Commands
Accessibility Expectations
Reference Use and Intellectual Property
Installer Behavior
Troubleshooting
Contributing
License
```

## Quick Start

This command targets the repository supplied for this task.

```bash
curl -fsSL https://raw.githubusercontent.com/iDorgham/Ultimate-Design-Agent-Pack/main/install.sh | bash
```

To install from a local clone, first preview the operation:

```bash
bash install.sh --dir "$HOME" --dry-run
```

Apply the install after reviewing its file plan. Existing files are skipped by default; `--force` makes timestamped backups before replacing them.

```bash
bash install.sh --dir "$HOME"
```

On Windows, use Command Prompt and preview before writing files:

```bat
install.bat --dir "%USERPROFILE%" --dry-run
```

## What's Inside

| Directory | Contents | When to use it |
|---|---|---|
| `commands/` | Six task-focused prompts for branding, logos, palettes, visual systems, library selection and audits. | Load one prompt when you need the agent to perform a bounded design task. |
| `workflows/` | Guided processes for logos, UI/UX, branding, social content and website redesign. | Use when work spans multiple decisions, contributors or review stages. |
| `knowledge-base/` | Reference catalog, skill inventory, library decision tree and anti-slop criteria. | Consult during planning, tool selection and design review. |
| `tutorials/` | Practical setup recipes for Cook, Impeccable and Taste Skill. | Use to configure supported tools and understand fallback paths. |
| `templates/` | Canonical command skeleton and metadata conventions. | Use when adding a portable prompt. |

## Features

- Generates a brand brief covering audience, positioning, constraints and measurable outcomes.
- Converts visual references into observations about composition, typography, color and interaction.
- Produces differentiated logo directions and checks them at favicon, monochrome and production scales.
- Defines a seven-token semantic color system and documents WCAG AA contrast targets.
- Establishes typography, spacing, iconography and motion rules as a coherent visual system.
- Recommends a UI component library from project constraints and explains rejected options.
- Audits interfaces with evidence-based usability, accessibility and implementation findings.
- Guides end-to-end projects through checkpoints, critique rounds and handoff criteria.
- Provides installation previews, collision handling and timestamped backups.
- Catalogs supplied video references and distinguishes skill identifiers from verified install packages.

## How It Works

1. **Install:** Inspect the installer plan with `--dry-run`, choose a target directory and install prompts and references.
2. **Configure MCP:** Review `mcp-config.json`; configure only verified servers and authorized credentials.
3. **Load a command:** Open the relevant file in `commands/` and provide its requested project inputs.
4. **Run a workflow:** Follow a guide in `workflows/`, completing stage exit criteria as you proceed.
5. **Review:** Use `commands/audit.md` to capture evidence, prioritize fixes and check responsive behavior.
6. **Handoff:** Deliver source assets, decisions, usage notes and actual validation results.

## MCP Setup

`mcp-config.json` is a JSON-shaped starting point for `mobbin`, `higgsfield`, `inspo` and `awards`. Connection details are intentionally set to `REPLACE_ME`; obtain verified commands, arguments and credentials from providers before enabling entries. MCP client schemas differ, so this file may need adaptation. Never commit secrets. Use the client-supported local secret store.

## Compatibility

The prompts are plain Markdown and can be adapted for Hermes Agent, Claude Code and Cursor. Installer output places command files in `.commands/`, workflows in `.workflows/` and reference material in `.skills/`. Agent discovery conventions vary by product and version. Review your chosen agent's current documentation and copy or link files into its supported location where needed. The installer does not silently alter application configuration.

## Safety and Limitations

External skill package handles are not inferred from skill names. The manifest lists identifiers supplied in the brief, but the corresponding registry package owners remain unverified. Do not run placeholder commands. Where a skill is unavailable, use the manual fallback in each relevant command. Verify font and image licenses, accessibility, security, browser support and brand ownership independently. Treat generated design suggestions as proposals, not proof of compliance.

## Working with Commands

Commands are direct prompts intended to be loaded into an agent context. Read the whole prompt before use. Supply real project details and grant only tools appropriate to the task. When a missing choice materially affects the outcome, answer the command's question rather than letting the agent guess.

The prompts are portable Markdown. Copy them into a supported command directory or paste the content into an agent session. Tool names in frontmatter are suggestions for compatible command systems, not a guarantee that every agent recognizes identical metadata. Confirm your agent's command-loading convention before installation.

| Need | Start with | Expected outcome |
|---|---|---|
| Brand or campaign direction | `commands/brand-master.md` | Brief, reference observations, direction approval and critique |
| Logo system | `commands/logo-pro.md` | Distinct concepts, stress-tested lockups and usage guidance |
| Accessible colors | `commands/palette-pro.md` | Semantic tokens with contrast findings and code output |
| Product-wide visual rules | `commands/visual-system.md` | Typography, spacing, icons and motion specifications |
| Component library choice | `commands/ui-selector.md` | One recommendation and a prototype validation plan |
| Interface evaluation | `commands/audit.md` | Evidence-backed scorecard and prioritized fixes |

## Accessibility Expectations

Accessibility is a design and testing concern throughout the work, not a final color check. Include keyboard-only operation, visible focus, meaningful names, semantic structure, contrast, zoom and responsive reflow in acceptance criteria. Use screen-reader or automated accessibility tooling when available, and interpret automated results alongside manual task testing. A single successful scan does not certify complete conformance.

For color decisions, test actual foreground/background pairs, including hover, focus, disabled and error states. For motion, provide a reduced-motion alternative. For generated visual assets, check text alternatives and ensure decorative content does not obscure controls or information.

## Reference Use and Intellectual Property

Use references to understand transferable principles such as density, alignment, tone and hierarchy. Do not reproduce another company's logo, distinctive artwork or exact page composition. Confirm usage rights for fonts, photographs, icons, illustrations and generated outputs. Preserve source attribution and license notes with deliverables when required.

## Installer Behavior

The Bash and Windows installers copy packaged prompts and reference files into the selected target. Existing files are skipped by default. With `--force`, the installer creates timestamped backups before replacing a file. Preview first and inspect the target path carefully. The installer does not configure MCP credentials, alter application settings or execute external skill installs.

The manifest is the source of truth for file names and targets when `jq` is available. A small embedded file list supports Bash installations when `jq` is absent. If you add a package file, update the manifest and the fallback list in both installers, then test both paths where possible. Keep paths relative and review changes to installation targets.

## Troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| Installer reports a missing source file | Manifest and repository contents differ | Check the filename and directory, then update the manifest and fallback list together. |
| Existing command is skipped | Destination already contains a file | Review the file; use `--force` only when replacement is intended. |
| A skill command contains `TODO/VERIFY` | Package identity is not verified | Do not execute it; consult the maintainer before changing the index. |
| Agent does not discover installed prompts | Its command discovery convention differs | Consult the current agent documentation and copy or link prompts to its supported location. |
| Contrast or layout is uncertain | Actual pair or viewport was not checked | Test real content at target sizes with appropriate tools. |
| MCP server does not start | Values are placeholders or schemas differ | Obtain verified provider settings and adapt to the client's configuration format. |

## Contributing

Contribute focused improvements with reproducible examples. Keep prompts actionable, add manual fallbacks for external skills, distinguish verified facts from assumptions, and preserve accessible and responsive defaults. Validate Markdown frontmatter, JSON syntax and installer preview behavior before proposing changes. Do not add fabricated package names, URLs, credentials or test results.

Before sharing a change, review the diff for secrets and client data. Confirm every manifest path exists, test a preview against a disposable target, and note platform limitations. Keep project-specific credentials outside this repository. If a skill package becomes verified, record its trustworthy source and install string in the index and manifest.

## Release Checklist

1. Review the repository diff and confirm that no private information or secrets are present.
2. Parse `MANIFEST.json` and `mcp-config.json` with a JSON parser.
3. Check installer syntax and preview against a disposable target.
4. Confirm README relative links resolve from the repository root.
5. Verify every external skill source before replacing its unverified marker.
6. Test a representative command and workflow with the intended agent.
7. Record real test results, environment and limitations in release notes.

## Repository Layout

The root contains the installer, manifest, MCP example, license and this guide. `commands/` holds agent-facing prompts. `workflows/` contains staged project processes. `knowledge-base/` captures rationale and references. `templates/` defines reusable structure. `tutorials/` explains safe adoption.

Installed files are placed into hidden agent-oriented folders under the selected target; source folders remain unchanged. To remove an installed file, inspect it and remove it manually after confirming it has no local modifications. No uninstall script is provided, and no files are deleted by the installer.
