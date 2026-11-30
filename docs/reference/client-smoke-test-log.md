---
title: Client Smoke-Test Log
summary: Evidence template and checklist for real-client verification of the native installs.
---

# Client Smoke-Test Log

Record one entry per scenario. Use a disposable project and, for user scope, an isolated user profile. Use non-sensitive sample content and never publish externally during tests. Do not record secrets or private project content.

## Checklist for each client and scope

1. Install a representative skill and command with `python scripts/install.py --client <client> --scope <project|user> ...`.
2. Restart or refresh the client as its documentation says.
3. Confirm the skill is discovered (listed by the client).
4. Invoke it explicitly; where supported, pass an argument and confirm it is received.
5. Confirm it can read an included `references/` file.
6. Pre-create a user skill with the same name; confirm the installer reports `CONFLICT` and the client's precedence behaves as documented.
7. Repeat with the source checkout unavailable to prove installed dependencies are complete.
8. Run `--uninstall` and confirm only pack-owned, unmodified files are removed.
9. For T3 Code, repeat each claimed provider through T3 and record T3 and provider versions, the server workspace and the effective profile.

## Entry template

```text
Date:
Operating system:
Client and version:
Provider and version (T3 only):
Scope and workspace path:
Command:
Expected:
Actual:
Sanitized evidence:
Result: pass | fail | not tested
```

## Entries

### 2026-11-30 Claude Code, project scope: pass (headless)

```text
Date: 2026-11-30
Operating system: Windows 11 Pro 10.0.26300
Client and version: Claude Code 2.1.332, headless `claude -p`
Scope and workspace path: project; disposable folder in the system temp directory, outside the pack checkout
Command: python scripts/install.py --client claude --scope project --project-root <temp>; then claude -p in <temp>
Expected: installed skills are discovered, a skill can be invoked, an included reference can be read, uninstall removes pack files
Actual:
  - Discovery: asked without tools for skills named design-studio or brand-master; reply "FOUND: design-studio, brand-master". PASS
  - Invocation and reference access: asked to invoke design-studio with the Skill tool and read references/knowledge-base-art-direction.md; reply "REF_OK: Art Direction Framework" (installed copy only; the project did not contain the pack checkout). PASS
  - Uninstall: --uninstall removed all pack files; only an empty .claude/skills folder remained. PASS
  - Collision: a user skill named brand-master (sentinel text) was kept by the installer (CONFLICT, skipped 1) and still contained the sentinel. PASS for the installer. Client precedence INCONCLUSIVE: Claude listed brand-master but could not state its description without loading it.
Not covered: slash invocation and argument handling in the interactive UI, user scope, a different OS.
Result: pass (project scope, discovery, headless invocation, reference access); collision precedence not determined
```

### 2026-11-30 OpenAI Codex 0.172.0, project scope: inconclusive (blocked by client policy)

```text
Date: 2026-11-30, 17:51 local
Operating system: Windows 11 Pro 10.0.26300
Client and version: Codex CLI 0.172.0, `codex exec --sandbox read-only`
Scope and workspace path: project; disposable git repository in the system scratchpad
Command: python scripts/install.py --client codex --scope project --project-root <scratchpad>/smoke-codex; codex exec "<prompt>" inside it
Expected: skills in .agents/skills are discovered, a skill loads, an included reference can be read
Actual: the earlier usage-limit block had cleared. Codex's own shell tool was rejected by client policy ("blocked by policy") when it tried to read .agents/skills/design-studio/SKILL.md, and it replied "CODEX_FAIL: Unable to read the skill file". The run did not show whether the skills were listed. The installer step succeeded (122 files).
Not covered: discovery, invocation, reference access, user scope.
Result: inconclusive. The failure came from Codex's command policy, not from the installed files. Not counted as a pass or a fail for the pack; a retry needs the policy to allow reading files in this project.
```

### 2026-11-30 Hermes Agent, project scope: discovery pass, invocation not recorded

```text
Date: 2026-11-30
Operating system: Windows 11 Pro 10.0.26300
Client and version: Hermes Agent v0.23.5
Scope and workspace path: project; disposable git repository in the system temp directory
Command: python scripts/install.py --client hermes --scope project --project-root <temp>; hermes skills trust <temp>; hermes skills list (run inside <temp>)
Expected: project skills load only after trust
Actual:
  - Before trust: `hermes skills list` did not show design-studio or brand-master. PASS (matches documented trust requirement)
  - After trust: Hermes reported "26 project skill(s) will load"; `hermes skills list` showed brand-master, design-studio, logo-pro, logo-pro-concepts and logo-pro-stress-test as enabled project skills. PASS
  - Interactive session: the repository owner started `hermes` in the folder and reported seeing the pack's commands. This is a user report without captured output; which names, slash invocation, argument handling and reference access were not recorded.
Not covered: explicit invocation, arguments, reference access, user scope, project versus profile precedence with a same-named skill.
Result: pass for trusted project discovery; invocation not tested
```

### 2026-11-30 OpenCode 1.19.6, project scope: pass (headless)

```text
Date: 2026-11-30
Operating system: Windows 11 Pro 10.0.26300
Client and version: OpenCode 1.19.6, run through the platform binary (opencode-windows-x64/bin/opencode.exe) because the installed npm wrapper reports "postinstall script was not run"; no global package was modified
Scope and workspace path: project; disposable git repository in the system temp directory
Command: python scripts/install.py --client opencode --scope project --project-root <temp>; opencode run "<prompt>" inside <temp>
Expected: skills in .agents/skills are discovered, a skill loads, an included reference can be read
Actual: OpenCode called its Skill tool for "design-studio", then read .agents/skills/design-studio/references/knowledge-base-art-direction.md, and replied "OPENCODE_OK: design-studio, brand-master; # Art Direction Framework". PASS
Not covered: user scope, slash or command invocation and arguments, same-name collision precedence, the npm wrapper (it did not start on this machine).
Result: pass (project scope: discovery, invocation, reference access)
```

### 2026-11-30 OpenClaw 2026.11.12, project scope: not tested (needs a workspace setting)

```text
Date: 2026-11-30
Operating system: Windows 11 Pro 10.0.26300
Client and version: OpenClaw 2026.11.12
Command: python scripts/install.py --client openclaw --scope project --project-root <scratchpad>/smoke-openclaw; openclaw skills list; openclaw skills info design-studio
Expected: the project's <workspace>/.agents/skills skills are listed
Actual: installer wrote 122 files. `openclaw skills list` showed 59 skills from bundled, custodian and extra sources, none from the project. `openclaw skills info design-studio` reported "not found". The OpenClaw workspace is unset (`agents.defaults.workspace`), so OpenClaw does not look in the disposable folder. Setting that value changes your OpenClaw configuration; not done without approval.
Result: not tested. Needs approval to set the workspace for a trial, then rerun.
```

### 2026-11-30 OpenClaw, approved workspace trial: aborted, state unverified

The owner approved temporarily setting `agents.defaults.workspace` to a disposable folder. The attempt did not complete:
- `openclaw config get` could not read the config: "SQLite read-only worker exited with code 3221225773".
- The config path OpenClaw reported is under another account's profile (`C:\Users\G5-B8\.openclaw\openclaw.json`), which this session cannot read, and not this account's home. No attempt was made to read or change it.
- `openclaw config set` then crashed with "Out of memory: HashMap::Initialize". Whether it wrote anything could not be checked.
Result: **not tested**. The workspace setting needs checking by the owner before any trial is rerun.

### 2026-11-30 OpenClaw, workspace set by owner: config changed, pack not installed there

Owner asked for `D:\Work\AI\Projects` as the OpenClaw workspace. The config was readable on retry. Previous value: unset. Now `openclaw config get agents.defaults.workspace` returns `D:/Work/AI/Projects`. `openclaw skills info design-studio` reports not found, because the pack is not installed in that folder. Installing it there would write `.agents/skills` into a folder that holds many projects, so it has not been done without a separate yes.
Result: **not tested**. Reset with `openclaw config set agents.defaults.workspace <value>` to a value you choose, or unset it.

### 2026-11-30 Codex, third attempt: still blocked by client policy

Codex 0.172.0 again could not read `.agents/skills/design-studio/references/knowledge-base-art-direction.md`: "Filesystem read was blocked by policy". Result unchanged: **inconclusive**. Not retried further, and no workaround was attempted.

### Other

User scope for every client, T3 Code with any provider, and the Unix wrapper were not exercised. Results: **not tested**.
