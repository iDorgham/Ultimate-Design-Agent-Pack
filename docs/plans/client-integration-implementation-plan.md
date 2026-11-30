---
title: Client Integration Implementation Plan
summary: Work packages for safe native installation and client-specific adapters.
---

# Client Integration Implementation Plan

**Status:** Implemented: native project and user (Claude Code, OpenCode, Hermes) installs, repeatable `--client`, build/validate/apply phases with failure reporting, ownership file with conflict detection, uninstall and `--restore-backups`, and packaging checks in `scripts/check_pack.py`. Not done: Codex user scope (no documented root), the Unix wrapper smoke test, and real-client discovery and invocation evidence. Dependencies and acceptance evidence are in the [compatibility plan](client-compatibility-plan.md) and [verification plan](client-verification-plan.md).

## 1. Inventory and source contracts

- Inventory every pack skill, command and supporting reference; resolve name collisions such as `design-studio` before generating client artifacts. Keep one authoritative source and map each command to a unique adapter name or an explicitly shared skill, preserving its behavior.
- Define a build manifest that maps canonical source, adapter kind, destination and dependent references. Validate that copied skills can resolve their included resources without the source checkout; replace repository-relative references with skill-relative resources or documented installed paths.
- Confirm current official client formats, precedence, reserved names, project and user roots, environment overrides and refresh behavior. Record documentation version/date; do not implement a capability that cannot be established.

## 2. Installer interface and safety

- Preserve the current portable installation as the default. Add explicit `--client` selection for `hermes`, `claude`, `codex` and `opencode`, plus `--scope project|user`; allow multiple client selections. T3 uses the selected provider's adapter, not a separate filesystem target. Require an explicit project root for project scope and resolve user roots from documented client configuration.
- Retain `--dry-run`, `--force`, `--no-skills` and `--dir` compatibility; define `--dir` for the existing portable mode and reject incompatible native options with an actionable error rather than guessing a destination. Dry-run reports every destination, collision, generated adapter, shared dependency and backup without changes.
- Build and validate the full operation list before writing. Detect duplicate destinations and unsafe paths; skip existing files by default, back up forced replacements, and report partial failures with the affected paths. Deduplicate identical shared destinations and reject conflicting writes. Never overwrite unrelated settings or automatically install dependencies.
- Generate native skills/commands using client-supported formats; ensure the installed file includes the original prompt's meaning and required references. Expose only features a client supports. Keep the portable prompt available as the fallback for unsupported command mechanisms.

## 3. Migration, docs and release

- Leave existing `.commands/`, `.workflows/` and `.skills/` copies intact. Document how to compare and manually remove old pack-owned copies after testing a native installation; do not delete or replace user edits automatically.
- Document per-client setup, exact scope, invocation and refresh steps; explain T3's provider and server-side workspace, including the difference between project and user roots. Record tested versions in a compatibility matrix and list untested combinations as such.
- Implement in small increments: packaging and path validation; one native adapter at a time; T3 provider workflows; then documentation and release checks. A client is supported only after its corresponding scenarios in the verification plan pass.
