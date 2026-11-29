# Source prompt review — 2026-11-29

## Scope and method

Reviewed all 13 files in `skills/*/SKILL.md` and all 13 files in `commands/*.md` against their scenario entries in `scenarios.json`. The skill set received a read-only specialist review; command prompts received a separate read-only review. The pack's static evaluation suite was also run. This review checks prompt-source structure and guidance. It does not execute these prompts in Hermes, Claude Code, Codex, OpenCode, or T3 Code and makes no claim about runtime discovery, generated designs, or artistic outcomes.

## Findings and changes

| Area | Finding | Change made |
|---|---|---|
| Natural-language use | A user should not need to know the pack's command names. Naming a sibling Markdown file alone does not cause every client to invoke it. | Added natural-language routing instructions to command prompts and explicit client capability limits. Expanded Design Studio routing. |
| Conversation and memory | Specialists could repeat intake and lose approved decisions between stages. | Added compact context reuse, one-question-at-a-time discovery, and project-record handoff guidance across specialist skills. |
| Scale and approval gates | Several workflows could over-explore small fixes or pause work already authorized by the user. | Added fast paths for bounded work and retained concept selection for substantial, open-ended creative choices. |
| Specialist quality | Some instructions needed more implementable or audience-specific output. | Added brand-strategy evidence validation, proportional library selection, recipient-specific handoff, motion spec fields, staged identity scope, source-unavailable handling, and scoped accessibility/audit guidance. |
| Video references | Local AI-generated analyses are not verbatim transcripts. The web reader exposed a YouTube title for one checked link but no video contents; other direct opens failed. | Kept notes labeled as secondary analysis, documented provenance limits, and did not use them as verified proof. |
| Video analyzer utility | Running the local analyzer on 11 remaining listed references failed because its desktop utility host endpoint is not configured. The script also had a PowerShell parse error and wrote failed output as if it were a result. | Fixed the parse error and changed the script to save analysis files only on successful runs and expose failure output. No new analysis files were retained. |

## Client runtime smoke access

These were environment checks, not successful behavior evaluations:

| Client | Environment evidence | Result |
|---|---|---|
| Claude Code | v2.1.332 installed; native project files were generated in a disposable workspace. | Invocation was blocked because the CLI is not logged in; a terminal hook also hit a Windows Git Bash access error. No skill output was evaluated. |
| Codex CLI | v0.172.0 installed; native project files were generated in a disposable workspace. | Invocation was blocked before the agent started by denied access to the local Codex state database/app-server. No skill output was evaluated. |
| OpenCode | Launcher found. | Executable failed to start because the bundled binary is not valid for this OS. |
| Hermes Agent | WindowsApps launcher found. | Executable could not be started by the environment. |
| T3 Code | v0.1.13 CLI found. | No server/provider smoke test was run; starting the host requires additional setup and a live workspace. |

## Coverage record

All 13 skills and 13 commands have matching scenarios in `scenarios.json`. The review included these complete sets:

- Skills: accessibility-audit, brand-strategy, design-critique, design-handoff, design-library-selector, design-studio, design-system-audit, interface-design, logo-craft, motion-craft, social-brand-kit, visual-identity-system, visual-reference-research.
- Commands: audit, brand-master, brand-naming, brand-voice, design-studio, logo-pro, logo-pro-concepts, logo-pro-stress-test, palette-pro, ui-design, ui-flow, ui-selector, visual-system.

## Remaining validation

- Run actual scenario outputs through each supported agent/client and record evidence against each behavior rubric.
- Verify native installation, discovery, and invocation separately for every client; file-copy installation alone does not prove native support.
- Validate visual results in a browser or design tool where relevant, including responsive states, accessibility, and source/editability of delivered assets.
- Re-run video analysis only after configuring the local analyzer endpoint or obtaining inspectable transcripts/source access. Verify software names and claims against official project sources before adding them to the pack.
