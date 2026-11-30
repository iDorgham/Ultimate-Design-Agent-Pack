---
title: Client Skill Roots
summary: Documented project and user skill directories for each supported client, with the evidence behind each installer path.
---

# Client Skill Roots

Retrieved **30 November 2026** from each client's official documentation. The installer uses a user-scope root only when the documentation states it. Anything else is `unconfirmed`, and `--scope user` fails with an actionable error instead of guessing.

| Client | Project root used by the installer | User root used by `--scope user` | Environment override | Status | Source |
|---|---|---|---|---|---|
| Claude Code | `.claude/skills` | `~/.claude/skills` | Not stated; none implemented | confirmed | [Claude Code skills](https://code.claude.com/docs/en/skills) ("Personal" `~/.claude/skills/<skill-name>/SKILL.md`) |
| OpenCode | `.agents/skills` (documented compatibility location) | `~/.agents/skills` (documented compatibility location; native path is `~/.config/opencode/skills`) | `skills` entries in `opencode.json`; no environment variable stated | confirmed | [OpenCode skills](https://opencode.ai/docs/skills/) |
| Hermes Agent | `.agents/skills` (requires `hermes skills trust`) | `~/.hermes/skills` ("the primary directory") | `skills.external_dirs` in `~/.hermes/config.yaml`; `HERMES_HOME` relocation not confirmed from the page text, none implemented | confirmed | [Hermes skills](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills) |
| OpenAI Codex | `.agents/skills` (REPO scope: scanned from the working directory up to the repository root) | `~/.agents/skills` (USER: `$HOME/.agents/skills`); admin location `/etc/codex/skills` is not used | Not stated; none implemented | confirmed | [Codex skills](https://developers.openai.com/codex/skills), which redirects to [learn.chatgpt.com/docs/build-skills](https://learn.chatgpt.com/docs/build-skills), retrieved 30 November 2026 |
| OpenClaw 2026.11.12 | `<workspace>/.agents/skills` (documented project root) | `~/.agents/skills` (documented personal root; OpenClaw states it applies in the default state only) | `skills.load.extraDirs` in `~/.openclaw/openclaw.json` adds directories; `~/.openclaw/skills` is the shared managed folder used by `openclaw skills install --global`, not the installer's target | confirmed (docs), project scope targets the workspace root | [OpenClaw skills](https://docs.openclaw.ai/tools/skills) (loading order table; retrieved 30 November 2026). Codex's `$CODEX_HOME/skills` is documented as not an OpenClaw root. |
| T3 Code | the selected provider's project root, inside the server workspace | not supported | n/a | not applicable | T3 runs a provider; use `--scope project` |

## Rules the installer follows

- User scope resolves the home directory from `USERPROFILE` on Windows and `HOME` elsewhere, then appends the documented path. It never reads or edits client settings files.
- Codex reads `$HOME/.agents/skills` as its user scope, so `--client codex --scope user` writes `~/.agents/skills`. `--client opencode --scope user` writes the same folder, which Codex also reads, so those installs share one ownership file and one set of files.
- A client with no confirmed user root still fails with an actionable error; update this table and `USER_ROOTS` in `scripts/install.py` together when one is documented.
- Hermes uses different roots in the two scopes (`.agents/skills` in a project, `~/.hermes/skills` for the user).
- Project and user installs keep their own ownership file (`.hermes-pack-owned.json`) in the skills root they write to.
- Documentation changes. Re-check this table before each release and record the new retrieval date.
