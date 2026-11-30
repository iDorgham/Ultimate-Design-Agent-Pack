---
title: Client Compatibility Matrix
summary: Tested status of each native install combination. Cells stay "not tested" until a smoke-test entry passes.
---

# Client Compatibility Matrix

A cell changes from **not tested** only when [the smoke-test log](client-smoke-test-log.md) contains a passing entry for that exact client version, provider, scope and operating system. Generated files and automated packaging tests are not evidence of discovery or invocation. Roots are documented in [client skill roots](client-skill-roots.md).

| Target | Project scope | User scope | Discovery | Explicit invocation | Reference access | Collision behavior |
|---|---|---|---|---|---|---|
| Hermes Agent | pass after `hermes skills trust`: v0.23.5, Windows 11 ([log](client-smoke-test-log.md)) | not tested | pass (trusted project) | not tested | not tested | not tested |
| Claude Code | pass: v2.1.332, Windows 11, headless ([log](client-smoke-test-log.md)) | not tested | pass (headless) | pass (headless Skill tool); slash and arguments not tested | pass (installed copy only) | installer pass; client precedence not determined |
| OpenAI Codex | inconclusive: 0.172.0, Windows 11, client policy blocked file read ([log](client-smoke-test-log.md)) | not tested | not tested | not tested | not tested | not tested |
| OpenCode | pass: v1.19.6, Windows 11, headless ([log](client-smoke-test-log.md)) | not tested | pass (headless) | pass (headless skill tool); commands and arguments not tested | pass | not tested |
| OpenClaw 2026.11.12 | not tested: workspace unset, needs approval to test ([log](client-smoke-test-log.md)) | not tested | not tested | not tested | not tested | not tested |
| T3 Code with Claude | not tested | not supported | not tested | not tested | not tested | not tested |
| T3 Code with Codex | not tested | not supported | not tested | not tested | not tested | not tested |
| T3 Code with OpenCode | not tested | not supported | not tested | not tested | not tested | not tested |
| T3 Code with Hermes | not supported | not supported | n/a | n/a | n/a | n/a |

## What automated tests already cover

These cover the installer, not the clients. Run `python -m unittest discover -s tests` and `python scripts/check_pack.py`.

- Dry run writes nothing; install, repeat, skip, `--force` with backups; ownership file, conflicts, uninstall and restore.
- Project scope for every adapter; user scope for Claude Code, Codex, OpenCode and Hermes using a temporary home directory.
- Packaging is self-contained: skill metadata, bundled references, no leftover repository paths.
- The Windows wrapper matches the Python installer. The Unix wrapper test is skipped where bash cannot find Python and remains **not tested** on Unix.
