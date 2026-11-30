# Client Integration Completion Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Finish the native client installer so it is safe to re-run, uninstall and roll back, supports user scope and multiple clients, and has the evidence scaffolding the release gate needs.

**Architecture:** Keep `scripts/install.py` as the single entry point. Split it into three phases: build the full operation list, validate it, then apply it. Record every written file in an ownership manifest next to the installed skills so conflict detection, uninstall and rollback can tell pack-owned files from user files. Real-client smoke tests stay manual; the plan delivers the checklist, evidence log and compatibility matrix, not fake automation.

**Tech Stack:** Python 3 standard library, `unittest`, existing `install.sh` / `install.bat` wrappers.

**Spec:** `docs/plans/client-compatibility-plan.md`, `docs/plans/client-integration-implementation-plan.md`, `docs/plans/client-verification-plan.md`

## Global Constraints

- Portable mode (`--dir`) stays the default; `--dry-run`, `--force`, `--no-skills`, `--dir` keep their current behavior.
- `--dir` is rejected with any native option; native options are rejected without `--client`.
- T3 uses the selected provider's adapter (`--client t3 --provider claude|codex|opencode`); Hermes via T3 is unsupported.
- Native skill roots: Claude (and T3+claude) `.claude/skills`; Codex, Hermes, OpenCode (and T3+codex/opencode) `.agents/skills`.
- Dry-run creates no files or directories.
- Skip existing files by default; `--force` backs up first as `<name>.bak.<timestamp>`.
- Never overwrite unrelated client settings; never auto-install dependencies; never delete user-edited files.
- A user root that cannot be established from official documentation is an error, not a guess.
- A client or provider combination is labeled **not tested** until its verification-plan scenario passes. Generated files are never evidence.
- Python 3 only; no third-party packages.

## Review Focus

- A pre-existing user skill with the same name as a pack skill, not written by the pack: installer must not silently replace it; with `--force` it must back it up.
- `.agents/skills` (or a skill subfolder) is a symlink pointing outside the project root: installer must refuse, not write through it.
- Two clients sharing `.agents/skills` installed in one run: each file written once, no duplicate-destination error.
- Uninstall after the user edited an installed `SKILL.md`: that file must be kept and reported.
- A write fails halfway (read-only file): the report lists written, skipped and failed paths and exits non-zero; backups remain.
- Re-running `--force` twice: backups accumulate but never overwrite an earlier backup.

---

## File Structure

- Modify `scripts/install.py`: operation building, validation, apply, ownership manifest, uninstall, user scope.
- Modify `tests/test_install.py`: keep existing tests; new behavior goes in the two new files below.
- Create `tests/test_install_safety.py`: preflight, conflicts, symlinks, multi-client, partial failure.
- Create `tests/test_install_lifecycle.py`: ownership manifest, uninstall, rollback, user scope, wrapper parity.
- Create `docs/reference/client-skill-roots.md`: confirmed roots, env overrides, doc URLs and retrieval date.
- Create `docs/reference/client-compatibility-matrix.md`: one row per client/provider/scope, all initially **not tested**.
- Create `docs/reference/client-smoke-test-log.md`: evidence entry template.
- Modify `docs/plans/client-*.md`: update status lines when the tasks land.

## Task 1: Split installer into build, validate, apply

**Files:**
- Modify: `scripts/install.py`
- Test: `tests/test_install_safety.py`

**Interfaces:**
- Produces: `Operation = namedtuple('Operation', 'src dest content client')`
- Produces: `build_operations(client, provider, target, manifest) -> list[Operation]` (portable mode uses `client=None`)
- Produces: `validate_operations(ops, target_roots: list[Path]) -> None` raising `ValueError` naming the offending path
- Produces: `apply_operations(ops, force: bool, dry_run: bool) -> Report` where `Report` has lists `written`, `skipped`, `failed` (each entry `(path, reason)`) and `backups`

- [ ] **Step 1: Write failing tests** in `tests/test_install_safety.py`: `test_symlinked_skills_root_outside_project_is_refused` (create `.agents` symlink to a temp dir outside the project, run codex install, assert non-zero exit, stderr contains `escapes`, outside dir empty; skip if symlinks cannot be created on this OS) and `test_partial_failure_is_reported` (mark one destination file read-only, run install with `--force`, assert non-zero exit and stderr/stdout lists that path under `FAILED` while other files were written).
- [ ] **Step 2: Run** `python -m unittest tests.test_install_safety -v`. Expected: both FAIL.
- [ ] **Step 3: Refactor** existing `main` body into the three functions above with no behavior change; `validate_operations` resolves each destination with symlinks followed and requires it to stay inside its root, and rejects two operations with the same destination but different content (identical content is deduplicated, not an error). `apply_operations` continues after a per-file `OSError`, records it in `failed`, and `main` exits 1 if `failed` is non-empty after printing the full report.
- [ ] **Step 4: Run** `python -m unittest discover -s tests -v`. Expected: all pass, including the original `tests/test_install.py`.
- [ ] **Step 5: Commit** `refactor: split installer into build, validate and apply phases`

## Task 2: Repeatable `--client` with deduplication

**Files:**
- Modify: `scripts/install.py` (`--client` becomes `action='append'`)
- Test: `tests/test_install_safety.py`

**Interfaces:**
- Consumes: `build_operations`, `validate_operations` (Task 1)
- Produces: CLI `--client codex --client hermes --client opencode` builds one operation list with duplicate identical destinations collapsed

- [ ] **Step 1: Write failing test** `test_multi_client_dedupes_shared_agents_root`: install `--client codex --client hermes --client opencode --client claude` into a temp project; assert `.agents/skills/design-studio/SKILL.md` and `.claude/skills/design-studio/SKILL.md` exist and stdout reports each `.agents/skills` destination exactly once. Add `test_t3_cannot_be_combined_with_other_clients` asserting a usage error for `--client t3 --client codex`.
- [ ] **Step 2: Run** the two tests. Expected: FAIL (`--client` accepts one value).
- [ ] **Step 3: Implement** the repeatable option; `t3` must be the only `--client` when present and still requires `--provider`.
- [ ] **Step 4: Run** `python -m unittest discover -s tests -v`. Expected: all pass.
- [ ] **Step 5: Commit** `feat: allow multiple native clients in one install`

## Task 3: Ownership manifest and conflict detection

**Files:**
- Modify: `scripts/install.py`
- Test: `tests/test_install_lifecycle.py`

**Interfaces:**
- Consumes: `Report` (Task 1)
- Produces: `OWNERSHIP_FILE = '.hermes-pack-owned.json'` written in each skills root; format `{"pack_version": str, "files": {relative_path: sha256_hex}, "backups": [relative_path]}`
- Produces: `read_ownership(root: Path) -> dict` (empty structure if absent)
- Produces: conflict rule in `apply_operations`: an existing destination not listed in the ownership manifest is a **conflict** (printed `CONFLICT`, skipped, counted in `skipped`); `--force` backs it up and replaces it; an existing destination that is owned and unchanged is overwritten silently only with `--force`, as today.

- [ ] **Step 1: Write failing tests**: `test_install_writes_ownership_manifest` (hashes match installed bytes, manifest path itself excluded), `test_unowned_same_name_skill_is_conflict_not_overwritten` (pre-create `.agents/skills/brand-master/SKILL.md` with "mine"; install; file unchanged, output contains `CONFLICT`), `test_force_backs_up_unowned_skill` (same setup with `--force`; backup contains "mine"), `test_repeated_force_keeps_every_backup` (run `--force` twice; two distinct `.bak.*` files).
- [ ] **Step 2: Run** `python -m unittest tests.test_install_lifecycle -v`. Expected: FAIL.
- [ ] **Step 3: Implement** ownership recording after a successful non-dry-run apply, merging with any existing manifest. Dry-run prints `CONFLICT` lines but writes nothing.
- [ ] **Step 4: Run** `python -m unittest discover -s tests -v`. Expected: all pass.
- [ ] **Step 5: Commit** `feat: record pack-owned files and detect skill name conflicts`

## Task 4: Uninstall and rollback

**Files:**
- Modify: `scripts/install.py` (`--uninstall` flag; same client/scope arguments as install)
- Test: `tests/test_install_lifecycle.py`

**Interfaces:**
- Consumes: `read_ownership` (Task 3)
- Produces: `uninstall(root: Path, dry_run: bool) -> Report`; removes only files whose current sha256 equals the recorded hash, prints `KEEP (modified)` for the rest, removes empty pack directories, deletes the ownership file only when no owned files remain, and restores nothing automatically. `--uninstall --restore-backups` additionally copies each recorded backup back over a removed original.

- [ ] **Step 1: Write failing tests**: `test_uninstall_removes_unchanged_pack_files` (install, uninstall, tree empty of pack files, user file `.agents/skills/mine/SKILL.md` untouched), `test_uninstall_keeps_user_edited_file` (edit one `SKILL.md`; it remains and is reported `KEEP`), `test_uninstall_dry_run_changes_nothing`, `test_restore_backups_recovers_original` (pre-existing unowned skill, install `--force`, uninstall `--restore-backups`, original content back).
- [ ] **Step 2: Run** the four tests. Expected: FAIL.
- [ ] **Step 3: Implement** `uninstall`; `--uninstall` is rejected with `--dir`, and with a missing ownership file prints `Nothing to uninstall` and exits 0.
- [ ] **Step 4: Run** `python -m unittest discover -s tests -v`. Expected: all pass.
- [ ] **Step 5: Commit** `feat: add safe uninstall and backup restore`

## Task 5: User scope with confirmed roots

**Files:**
- Create: `docs/reference/client-skill-roots.md`
- Modify: `scripts/install.py` (`--scope project|user`)
- Test: `tests/test_install_lifecycle.py`

**Interfaces:**
- Produces: `resolve_user_root(adapter: str, env: Mapping[str, str], home: Path) -> Path` raising `ValueError('User root for <adapter> is not established; see docs/reference/client-skill-roots.md')` for any adapter whose root is not recorded as confirmed in the table.

- [ ] **Step 1: Confirm roots from official documentation** linked in `docs/plans/client-compatibility-plan.md` (Claude Code, Codex, OpenCode, Hermes). Write `docs/reference/client-skill-roots.md` with a table: client, project root, user root, environment override (if documented), source URL, date retrieved, status `confirmed` or `unconfirmed`. Candidates to check, not to assume: `~/.claude/skills` (override `CLAUDE_CONFIG_DIR`), `~/.agents/skills` for Codex, `~/.config/opencode/skills` or `~/.agents/skills` for OpenCode, and the Hermes user skills directory. Mark anything not found in the docs `unconfirmed`.
- [ ] **Step 2: Write failing tests**: `test_user_scope_installs_under_fake_home` (run with `HOME`/`USERPROFILE` set to a temp dir and the override variable where documented; files land only under the fake home), `test_user_scope_does_not_touch_real_home` (assert real-home path listing unchanged by using only fake-home env), `test_unconfirmed_user_root_is_an_error` (for each adapter marked `unconfirmed`, expect non-zero exit and the message above), `test_user_scope_rejects_project_root_and_dir`.
- [ ] **Step 3: Implement** `--scope user` (no `--project-root`) using `resolve_user_root`; project scope still requires `--project-root`. Validation from Task 1 applies with the user root as the allowed root.
- [ ] **Step 4: Run** `python -m unittest discover -s tests -v`. Expected: all pass.
- [ ] **Step 5: Commit** `feat: add user-scope native install for clients with confirmed roots`

## Task 6: Packaging integrity checks

**Files:**
- Modify: `scripts/check_pack.py`
- Test: `tests/test_install_lifecycle.py`

**Interfaces:**
- Produces: `check_native_packaging(adapter: str) -> list[str]` returning human-readable problems; empty list means clean.

- [ ] **Step 1: Write failing tests**: `test_every_installed_skill_has_valid_frontmatter` (each installed `SKILL.md` has `name` equal to its folder and a non-empty `description`), `test_installed_references_resolve_without_source_checkout` (install to a temp dir, then scan every backticked `references/...` path in installed Markdown and assert the file exists inside that skill folder), `test_no_repository_relative_paths_remain` (no installed file contains `knowledge-base/`, `workflows/` or `templates/` as a backticked path outside `references/`), `test_name_collisions_resolved` (no two operations share a destination; `design-studio` command and skill produce one skill).
- [ ] **Step 2: Run** the tests. Expected: FAIL only where real defects exist; if all pass, keep them as regression tests and note that in the commit message.
- [ ] **Step 3: Implement** `check_native_packaging` in `scripts/check_pack.py` by running the build and validate phases against a temp directory and applying the checks above; wire it into the script's existing exit code.
- [ ] **Step 4: Run** `python scripts/check_pack.py` and `python -m unittest discover -s tests -v`. Expected: exit 0, all pass.
- [ ] **Step 5: Commit** `test: verify native skill packaging is self-contained`

## Task 7: Wrapper parity and invalid-input coverage

**Files:**
- Test: `tests/test_install_lifecycle.py`

- [ ] **Step 1: Write tests**: `test_unix_wrapper_matches_python_installer` (skip unless `bash` is on PATH; run `install.sh --client codex --scope project --project-root <tmp> --no-skills` and compare the file tree and hashes with a direct `python scripts/install.py` run into a second temp dir), `test_windows_wrapper_matches_python_installer` (skip unless `os.name == 'nt'`; same comparison via `install.bat`), `test_unicode_and_space_project_root`, `test_missing_and_non_directory_project_root_fail_clearly`, `test_traversal_in_project_root_flag_resolves_inside_allowed_root` (a `--project-root` containing `..` is resolved first, then validated).
- [ ] **Step 2: Run** `python -m unittest tests.test_install_lifecycle -v`. Expected: PASS where the platform applies, SKIP otherwise.
- [ ] **Step 3: Fix** any real defect these expose in the wrappers or `main`.
- [ ] **Step 4: Run** the full suite. Expected: all pass.
- [ ] **Step 5: Commit** `test: cover wrappers and unusual project roots`

## Task 8: Verification evidence scaffolding and docs

**Files:**
- Create: `docs/reference/client-compatibility-matrix.md`, `docs/reference/client-smoke-test-log.md`
- Modify: `docs/plans/client-compatibility-plan.md`, `docs/plans/client-integration-implementation-plan.md`, `docs/plans/client-verification-plan.md`, `README.md` (installation section)

- [ ] **Step 1: Create the matrix**: rows for Hermes, Claude Code, Codex, OpenCode, and T3 with provider Claude, Codex, OpenCode; columns project scope, user scope, discovery, invocation, reference access, collision behavior. Every cell starts `not tested`, with a link to the log.
- [ ] **Step 2: Create the smoke-test log** with an entry template: date, OS, client version, provider version, scope, workspace path, command, expected, actual, sanitized evidence, result (`pass`, `fail`, `not tested`). Add the checklist from the verification plan (discovery, explicit invocation, argument handling, reference access, source checkout removed, pre-existing user skill precedence).
- [ ] **Step 3: Document** per-client install, invoke, refresh, uninstall, and `--restore-backups` steps in `README.md`, including the difference between project and user roots and T3's server-side workspace. State that migration from `.commands/`, `.workflows/`, `.skills/` copies is manual and never automatic.
- [ ] **Step 4: Update status lines** in the three plan documents to reflect what Tasks 1 to 7 implemented (ownership, uninstall, multi-client, user scope for confirmed clients) and what remains unverified (live discovery and invocation).
- [ ] **Step 5: Run** `python scripts/check_pack.py` and `python -m unittest discover -s tests -v`. Expected: both pass. Commit `docs: add compatibility matrix, smoke-test log and install lifecycle guide`

## Task 9: Manual real-client smoke tests (human-run, evidence only)

**Files:**
- Modify: `docs/reference/client-smoke-test-log.md`, `docs/reference/client-compatibility-matrix.md`

- [ ] **Step 1:** For each client available on the machine, install into a disposable project and a fake user profile, follow the Task 8 checklist, and log one entry per scenario. Clients that cannot start (OpenCode on this Windows host, Hermes executable absent) stay `not tested`.
- [ ] **Step 2:** Update only the matrix cells that have a passing log entry; link each to its entry.
- [ ] **Step 3:** Update the three plan status lines and the release changelog to list tested versions and untested combinations. Commit `docs: record client smoke-test evidence`.
