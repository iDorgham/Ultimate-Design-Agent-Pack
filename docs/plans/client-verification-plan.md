---
title: Client Integration Verification and Release Plan
summary: Reproducible evidence for native adapters and T3 provider integrations.
---

# Client Integration Verification and Release Plan

**Status:** Installer packaging, dry run, client and user path selection (Claude Code, Codex, OpenCode, Hermes), repeat/skip/force backup, ownership, uninstall/restore, wrapper parity on Windows, and unusual-root checks have automated tests. Claude Code 2.1.332 passed headless project-scope discovery, invocation and reference access on Windows 11 on 30 November 2026; Hermes v0.23.5 listed the skills as project skills after `hermes skills trust`, with invocation not recorded; OpenCode 1.19.6 passed headless project-scope discovery, invocation and reference access; Codex (blocked by a usage limit), user scope and T3 remain unverified; the [matrix](../reference/client-compatibility-matrix.md) lists every combination as not tested and the [smoke-test log](../reference/client-smoke-test-log.md) holds the checklist and entry template. Record date, operating system, client and provider versions, scope, workspace, command, expected result, actual result and sanitized evidence. Never record secrets or private project content.

## Automated installer and packaging checks

- Validate manifest coverage, skill metadata, generated client formats, supporting-file references and absence of conflicting destination writes.
- For every adapter and scope, use isolated temporary directories and test dry-run with no writes, first install, repeated install, existing modified files, forced replacement and recoverable backups. Include spaces and Unicode in paths, invalid roots, traversal and symlink escape attempts, missing sources, duplicate destinations and simulated write failures.
- Verify portable mode and existing flags still behave as documented; verify invalid option combinations fail clearly. Confirm that multi-client installs deduplicate identical destinations and reject incompatible generated content.
- Run the Windows and Unix wrappers in their native environments, including Bash syntax and preview checks, and compare their resulting files for the same portable manifest.

## Real client smoke tests

In a clean disposable project and a separate isolated user profile, install a representative skill and command for each adapter. Restart or refresh as documented; verify discovery, explicit invocation, argument handling where supported, and access to an included reference. Confirm collision and precedence behavior with a pre-existing user skill. Repeat with the source checkout unavailable to prove installed dependencies are complete.

| Target | Required evidence before a native support claim |
|---|---|
| Hermes Agent | Skill list and invocation; slash command where documented; project and profile scope; refresh behavior. |
| Claude Code | Project and user discovery; skill invocation; generated command invocation and argument handling. |
| Codex | Project and user skill discovery and explicit invocation; document command alternatives instead of claiming unsupported slash features. |
| OpenCode | Project and user skill discovery, permissions, command invocation and argument handling. |
| T3 Code | Repeat provider-specific smoke tests through T3 for each claimed provider: Claude, Codex and OpenCode. Record T3 and provider versions, server workspace and effective profile; verify what appears in the UI. Hermes via T3 is not a supported combination until documented and tested. |

If a client, platform, user profile or provider is unavailable, mark the row **not tested**, provide manual loading instructions, and do not infer success from generated files or another client. Use non-sensitive sample content and avoid external publishing during tests.

## Release gate and rollback

Release only the combinations with passing evidence and documented setup, limitations, version and scope. Check that installed supporting references work, no unrelated configuration changes occur, and the user can recover original files from backups. Publish an updated compatibility matrix and changelog; mark failed or unavailable scenarios explicitly. To roll back, restore the recorded backup files and remove only files positively identified as pack-owned and unchanged since installation.
