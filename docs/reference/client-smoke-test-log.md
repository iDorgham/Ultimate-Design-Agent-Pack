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

No real-client entries have been recorded. Known environment limits when this log was created: the OpenCode executable could not start on the Windows development machine and the Hermes executable was absent, so those rows stay **not tested**.
