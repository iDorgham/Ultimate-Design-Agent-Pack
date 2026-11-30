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
| OpenAI Codex | `.agents/skills` | not established | Not stated | **unconfirmed** | [Skills guide](https://developers.openai.com/api/docs/guides/tools-skills) describes the API shell tool, not a Codex CLI user directory |
| T3 Code | the selected provider's project root, inside the server workspace | not supported | n/a | not applicable | T3 runs a provider; use `--scope project` |

## Rules the installer follows

- User scope resolves the home directory from `USERPROFILE` on Windows and `HOME` elsewhere, then appends the documented path. It never reads or edits client settings files.
- User scope with `--client codex` fails until Codex documents a user skills directory; update this table and `USER_ROOTS` in `scripts/install.py` together when that happens.
- Hermes uses different roots in the two scopes (`.agents/skills` in a project, `~/.hermes/skills` for the user).
- Project and user installs keep their own ownership file (`.hermes-pack-owned.json`) in the skills root they write to.
- Documentation changes. Re-check this table before each release and record the new retrieval date.
