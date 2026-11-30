#!/usr/bin/env python3
"""Install the files enumerated by the pack manifest."""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from collections import namedtuple
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OWNERSHIP_FILE = '.hermes-pack-owned.json'

Operation = namedtuple('Operation', 'src dest content client')


class Report:
    """Outcome of apply_operations; written/skipped/failed entries are (path, reason)."""

    def __init__(self):
        self.written = []
        self.skipped = []
        self.failed = []
        self.backups = []


def safe_path(base, relative):
    path = Path(relative)
    if path.is_absolute() or not relative or '..' in path.parts:
        raise ValueError(f'Unsafe manifest path: {relative}')
    result = (base / path).resolve()
    if not result.is_relative_to(base.resolve()):
        raise ValueError(f'Path escapes destination: {relative}')
    return result


def split_frontmatter(text):
    if not text.startswith('---'):
        return '', text
    match = re.match(r'\A---\s*\n(.*?)\n---\s*(?:\n|\Z)', text, re.S)
    if not match:
        return '', text
    return match.group(1), text[match.end():]


def frontmatter_value(frontmatter, key):
    match = re.search(rf'(?m)^{re.escape(key)}:\s*(.*?)\s*$', frontmatter)
    return match.group(1).strip().strip('"\'') if match else ''


def native_skill_operations(destination, manifest, client=None):
    """Package canonical skills and command prompts as native skills."""
    operations = []
    skill_files = manifest['directories']['skills']['files']
    for relative in skill_files:
        src = safe_path(ROOT / 'skills', relative)
        name = Path(relative).parent.name
        body = src.read_text(encoding='utf-8')
        operations.extend(package_skill(src, name, body, destination, client))

    # Commands and skills are both native, discoverable procedures for these clients.
    # design-studio already exists as a richer skill and the two command/skill names collide.
    for relative in manifest['directories']['commands']['files']:
        name = Path(relative).stem
        if name == 'design-studio':
            continue
        src = safe_path(ROOT / 'commands', relative)
        frontmatter, body = split_frontmatter(src.read_text(encoding='utf-8'))
        description = frontmatter_value(frontmatter, 'description') or f'Run the {name} design workflow.'
        argument_hint = frontmatter_value(frontmatter, 'argument-hint')
        if argument_hint:
            description = f'{description} Arguments: {argument_hint}'
        body = re.sub(r'(?m)^Trigger: /[^\r\n]*\r?\n?', '', body, count=1)
        body = (
            f'This portable command prompt is packaged as the native skill `{name}`. '
            'Use the invocation syntax documented by the selected client, or load it when the user asks for this task in natural language.\n\n'
            + body.strip()
        )
        body = f'---\nname: {name}\ndescription: {description}\n---\n\n{body.strip()}\n'
        operations.extend(package_skill(src, name, body, destination, client))
    return operations


def package_skill(src, name, body, destination, client=None):
    """Create a skill and bundle local Markdown references it explicitly names."""
    operations = []
    reference_map = {}
    reference_contents = {}
    queue = re.findall(r'`([^`]+\.(?:md|json|py|sh|ps1))`', body)
    while queue:
        candidate = queue.pop(0)
        if candidate in reference_map:
            continue
        try:
            reference = safe_path(ROOT, candidate)
        except ValueError:
            continue
        if not reference.is_file():
            continue
        # Keep support files local to the installed skill and avoid path collisions.
        relative = Path(candidate)
        ref_name = f'{relative.parent.name}-{relative.name}' if str(relative.parent) != '.' else relative.name
        reference_map[candidate] = f'references/{ref_name}'
        reference_contents[candidate] = (reference, reference.read_text(encoding='utf-8'))
        queue.extend(re.findall(r'`([^`]+\.(?:md|json|py|sh|ps1))`', reference_contents[candidate][1]))
    for original, installed in reference_map.items():
        body = body.replace(f'`{original}`', f'`{installed}`')
    for original, (reference, content) in reference_contents.items():
        for linked, installed in reference_map.items():
            content = content.replace(f'`{linked}`', f'`{installed}`')
        ref_dest = safe_path(destination, f'{name}/{reference_map[original]}')
        operations.append(Operation(reference, ref_dest, content.encode('utf-8'), client))
    content = body.encode('utf-8')
    skill_dest = safe_path(destination, f'{name}/SKILL.md')
    operations.append(Operation(src, skill_dest, content, client))
    return operations


# User-scope skill roots confirmed in official documentation (see docs/reference/client-skill-roots.md).
# Clients absent from this table have no confirmed user root and must not be guessed.
USER_ROOTS = {
    'claude': ('.claude', 'skills'),
    'codex': ('.agents', 'skills'),
    'opencode': ('.agents', 'skills'),
    'hermes': ('.hermes', 'skills'),
}


def user_home(env=None):
    env = os.environ if env is None else env
    value = env.get('USERPROFILE' if os.name == 'nt' else 'HOME')
    return Path(value) if value else Path.home()


def resolve_user_root(adapter, env, home):
    """The documented user-level skills directory for a client, or ValueError if not established."""
    parts = USER_ROOTS.get(adapter)
    if parts is None:
        raise ValueError(f'User root for {adapter} is not established; see docs/reference/client-skill-roots.md')
    return safe_path(Path(home), '/'.join(parts))


def native_root(client, provider, target, scope='project', env=None):
    """The skills directory a native client installs into for the given scope."""
    if scope == 'user':
        if client == 't3':
            raise ValueError('User scope is not supported for t3: it uses the selected provider inside a server workspace; use --scope project')
        return resolve_user_root(client, env, target)
    adapter = provider if client == 't3' else client
    return safe_path(target, '.claude/skills' if adapter == 'claude' else '.agents/skills')


def build_operations(client, provider, target, manifest, scope='project'):
    """Enumerate every file operation for a client (None = portable --dir mode)."""
    operations = []
    if client:
        destination = native_root(client, provider, target, scope)
        operations = native_skill_operations(destination, manifest, client)
    else:
        for group, info in manifest['directories'].items():
            source_dir = safe_path(ROOT, group)
            destination = safe_path(target, info['target'])
            for name in info['files']:
                src = safe_path(source_dir, name)
                dest = safe_path(destination, name)
                if not src.is_file():
                    raise ValueError(f'Manifest file missing: {src}')
                operations.append(Operation(src, dest, None, None))
    return operations


def operation_bytes(op):
    return op.content if op.content is not None else op.src.read_bytes()


def validate_operations(ops, target_roots):
    """Refuse destinations that leave their roots and conflicting duplicate destinations."""
    roots = [Path(root).resolve() for root in target_roots]
    seen = {}
    for op in ops:
        resolved = Path(op.dest).resolve()
        if not any(resolved.is_relative_to(root) for root in roots):
            raise ValueError(f'Destination escapes install root: {op.dest}')
        data = operation_bytes(op)
        if resolved in seen and seen[resolved] != data:
            raise ValueError(f'Manifest contains conflicting content for destination: {op.dest}')
        seen[resolved] = data


def pack_version():
    try:
        return str(json.loads((ROOT / 'MANIFEST.json').read_text(encoding='utf-8')).get('version') or 'unknown')
    except (OSError, ValueError):
        return 'unknown'


def read_ownership(root):
    """Return the ownership record for a skills root (empty structure if absent or unreadable)."""
    empty = {'pack_version': '', 'files': {}, 'backups': []}
    try:
        data = json.loads((Path(root) / OWNERSHIP_FILE).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return empty
    if not isinstance(data, dict):
        return empty
    files = data.get('files')
    backups = data.get('backups')
    return {
        'pack_version': str(data.get('pack_version') or ''),
        'files': dict(files) if isinstance(files, dict) else {},
        'backups': list(backups) if isinstance(backups, list) else [],
    }


def skills_root(dest):
    """The native skills root (.agents/skills, .claude/skills or ~/.hermes/skills) containing dest, else None."""
    for parent in Path(dest).parents:
        if parent.name == 'skills' and parent.parent.name in ('.agents', '.claude', '.hermes'):
            return parent
    return None


def relative_to_root(path, root):
    return Path(path).relative_to(root).as_posix()


def apply_operations(ops, force, dry_run):
    """Perform operations, continuing after per-file OSErrors; returns a Report.

    Native operations (op.client set) are tracked in a per-skills-root ownership file;
    an existing destination not listed there is a conflict (skipped unless force).
    """
    report = Report()
    done = set()
    ownership = {}
    changes = {}
    for op in ops:
        dest = op.dest
        if dest in done:
            continue
        done.add(dest)
        root = skills_root(dest) if op.client else None
        owned = True
        if root is not None:
            if root not in ownership:
                ownership[root] = read_ownership(root)
            owned = relative_to_root(dest, root) in ownership[root]['files']
        conflict = dest.exists() and not owned
        if conflict:
            print(f'CONFLICT {dest}')
        if dest.exists() and not force:
            if conflict:
                report.skipped.append((dest, 'conflict; not pack-owned; use --force'))
            else:
                print(f'SKIP   {dest} (exists; use --force)')
                report.skipped.append((dest, 'exists; use --force'))
            continue
        print(f'{"PLAN" if dry_run else "COPY":6} {dest}')
        if dry_run and dest.exists() and force and not (root is not None and ownership[root]['files'].get(relative_to_root(dest, root)) == hashlib.sha256(dest.read_bytes()).hexdigest()):
            print(f'PLAN   backup existing {dest}')
        if not dry_run:
            try:
                dest.parent.mkdir(parents=True, exist_ok=True)
                backup = None
                pack_content = False
                if dest.exists() and root is not None:
                    recorded = ownership[root]['files'].get(relative_to_root(dest, root))
                    pack_content = recorded is not None and recorded == hashlib.sha256(dest.read_bytes()).hexdigest()
                if dest.exists() and not pack_content:
                    stamp = datetime.now().strftime('%Y%m%d%H%M%S%f')
                    backup = dest.with_name(f'{dest.name}.bak.{stamp}')
                    shutil.copy2(dest, backup)
                    report.backups.append(backup)
                    print(f'BACKUP {backup}')
                if op.content is None:
                    shutil.copy2(op.src, dest)
                else:
                    dest.write_bytes(op.content)
                if root is not None:
                    change = changes.setdefault(root, {'files': {}, 'backups': []})
                    change['files'][relative_to_root(dest, root)] = hashlib.sha256(operation_bytes(op)).hexdigest()
                    if backup is not None:
                        change['backups'].append(relative_to_root(backup, root))
            except OSError as exc:
                print(f'FAILED {dest}: {exc}')
                report.failed.append((dest, str(exc)))
                continue
        report.written.append((dest, 'planned' if dry_run else 'written'))
    if not dry_run:
        for root, change in changes.items():
            record = ownership[root]
            record['files'].update(change['files'])
            record['backups'].extend(b for b in change['backups'] if b not in record['backups'])
            record['pack_version'] = pack_version()
            try:
                (root / OWNERSHIP_FILE).write_text(json.dumps(record, indent=2, sort_keys=True) + '\n', encoding='utf-8')
            except OSError as exc:
                print(f'FAILED {root / OWNERSHIP_FILE}: {exc}')
                report.failed.append((root / OWNERSHIP_FILE, str(exc)))
    return report


def load_ownership_strict(root):
    """Return the ownership record for root, None if absent; raise ValueError if unreadable or malformed."""
    path = Path(root) / OWNERSHIP_FILE
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        raise ValueError(f'Cannot read {path}: {exc}; nothing was removed') from exc
    files = data.get('files') if isinstance(data, dict) else None
    backups = data.get('backups', []) if isinstance(data, dict) else None
    if not isinstance(files, dict) or not isinstance(backups, list):
        raise ValueError(f'Malformed ownership file {path}; nothing was removed')
    for relative in [*files, *backups]:
        if not isinstance(relative, str) or not relative:
            raise ValueError(f'Malformed ownership entry in {path}; nothing was removed')
        try:
            safe_path(root, relative)
        except ValueError as exc:
            raise ValueError(f'Unsafe ownership entry in {path}: {exc}; nothing was removed') from exc
    if not all(isinstance(digest, str) for digest in files.values()):
        raise ValueError(f'Malformed ownership hashes in {path}; nothing was removed')
    return {'pack_version': str(data.get('pack_version') or ''), 'files': dict(files), 'backups': list(backups)}


def latest_backup(relative, backups, root):
    """Most recent recorded, existing backup of the original path `relative`, or None."""
    candidates = []
    for backup in backups:
        match = re.fullmatch(r'(.+)\.bak\.(\d+)', backup)
        if match and match.group(1) == relative and (root / backup).is_file():
            candidates.append((int(match.group(2)), backup))
    return max(candidates)[1] if candidates else None


def uninstall(root, dry_run, restore_backups=False, record=None):
    """Remove unmodified pack-owned files under a skills root; returns a Report.

    written = removed (or restored) paths, skipped = kept paths, failed = errors.
    """
    root = Path(root)
    report = Report()
    if record is None:
        record = load_ownership_strict(root)
    if record is None:
        print(f'Nothing to uninstall in {root}')
        return report
    remaining = dict(record['files'])
    removed = []
    restored = set()
    for relative, digest in sorted(record['files'].items()):
        path = safe_path(root, relative)
        if not path.is_file():
            del remaining[relative]
            continue
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            print(f'KEEP (modified) {path}')
            report.skipped.append((path, 'modified'))
            continue
        print(f'{"PLAN REMOVE" if dry_run else "REMOVE"} {path}')
        backup = latest_backup(relative, record['backups'], root) if restore_backups else None
        if not dry_run:
            try:
                path.unlink()
            except OSError as exc:
                print(f'FAILED {path}: {exc}')
                report.failed.append((path, str(exc)))
                continue
        del remaining[relative]
        removed.append(path)
        report.written.append((path, 'planned' if dry_run else 'removed'))
        if backup is not None:
            print(f'{"PLAN RESTORE" if dry_run else "RESTORE"} {path} from {root / backup}')
            if not dry_run:
                try:
                    shutil.copy2(root / backup, path)
                    restored.add(relative)
                except OSError as exc:
                    print(f'FAILED {path}: {exc}')
                    report.failed.append((path, str(exc)))
    if restore_backups:
        # Originals removed by an earlier plain uninstall: restore when nothing sits at the original path.
        originals = []
        for backup in record['backups']:
            match = re.fullmatch(r'(.+)\.bak\.\d+', backup)
            if match and match.group(1) not in originals:
                originals.append(match.group(1))
        for relative in originals:
            path = safe_path(root, relative)
            backup = latest_backup(relative, record['backups'], root)
            if relative in restored or relative in remaining or path.exists() or backup is None:
                continue
            print(f'{"PLAN RESTORE" if dry_run else "RESTORE"} {path} from {root / backup}')
            if not dry_run:
                try:
                    path.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(root / backup, path)
                    restored.add(relative)
                except OSError as exc:
                    print(f'FAILED {path}: {exc}')
                    report.failed.append((path, str(exc)))
    if dry_run:
        return report
    for path in removed:
        parent = path.parent
        while parent != root and root in parent.parents:
            try:
                parent.rmdir()
            except OSError:
                break
            parent = parent.parent
    ownership_path = root / OWNERSHIP_FILE
    try:
        live = [b for b in record['backups'] if (root / b).is_file() and not any(
            re.fullmatch(r'(.+)\.bak\.\d+', b) and re.fullmatch(r'(.+)\.bak\.\d+', b).group(1) == r for r in restored)]
        if remaining or live:
            record['files'] = remaining
            record['backups'] = live
            ownership_path.write_text(json.dumps(record, indent=2, sort_keys=True) + '\n', encoding='utf-8')
        else:
            ownership_path.unlink()
    except OSError as exc:
        print(f'FAILED {ownership_path}: {exc}')
        report.failed.append((ownership_path, str(exc)))
    return report


def make_output_safe():
    """Never crash on printing a non-ASCII path when the console or pipe uses a legacy code page."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors='backslashreplace')
        except (AttributeError, ValueError):
            pass
ARABIC_SKILL_ID = '@mediabubble-adv/arabic-skill'
# Client -> upstream install preset. T3 Code and unknown hosts are skipped.
ARABIC_TARGETS = {'claude': 'claude', 'codex': 'codex', 'hermes': 'hermes-agent', 'opencode': 'opencode'}
PORTABLE_ARABIC_TARGETS = ['claude', 'codex']


def confirm_arabic_install(command, assume_yes):
    """Ask before running third-party code. --yes skips the prompt; a non-interactive run without it declines."""
    if assume_yes:
        return True
    if not sys.stdin.isatty():
        print(f'  SKIP   non-interactive run; add --yes to run: {" ".join(command)}')
        return False
    answer = input(f'  Run upstream installer? {" ".join(command)} [y/N] ')
    return answer.strip().lower() in ('y', 'yes')


def install_arabic_skill(manifest, client, dry_run, assume_yes):
    """Install the pinned Arabic skill with its upstream installer, after confirmation.

    Failures are reported as warnings; the design pack install still succeeds.
    """
    entry = next((e for e in manifest.get('external_skills', []) if e.get('id') == ARABIC_SKILL_ID), None)
    if entry is None or not entry.get('package'):
        print('\nArabic skill: no pinned package in MANIFEST.json; skipped.')
        return
    if client is None:
        targets = PORTABLE_ARABIC_TARGETS
    elif client in ARABIC_TARGETS:
        targets = [ARABIC_TARGETS[client]]
    else:
        print(f'\nArabic skill: not installed for client "{client}"; run the upstream installer manually.')
        return
    print(f'\nArabic skill ({entry["package"]}):')
    npx = shutil.which('npx')
    for target in targets:
        command = ['npx', '--yes', entry['package'], 'install', '--target', target]
        if dry_run:
            print(f'  PLAN   {" ".join(command)}')
            continue
        if not npx:
            print(f'  WARN   npx not found; install Node.js, then run: {" ".join(command)}')
            continue
        if not confirm_arabic_install(command, assume_yes):
            continue
        print(f'  RUN    {" ".join(command)}')
        try:
            result = subprocess.run(command, check=False)
        except OSError as exc:
            print(f'  WARN   could not start npx: {exc}')
            continue
        if result.returncode != 0:
            print(f'  WARN   upstream installer exited {result.returncode}; the design pack is still installed.')


def main(argv=None):
    make_output_safe()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dir', help='Existing portable destination directory')
    parser.add_argument('--client', action='append', choices=['claude', 'codex', 'hermes', 'opencode', 't3'], help='Native adapter; repeat to install several (t3 must be used alone)')
    parser.add_argument('--provider', choices=['claude', 'codex', 'opencode'], help='T3 Code provider whose workspace skill format to install')
    parser.add_argument('--scope', choices=['project', 'user'], help='Native installation scope; user scope installs into the documented user skills directory')
    parser.add_argument('--project-root', help='Existing project root for native installation')
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--force', action='store_true')
    parser.add_argument('--uninstall', action='store_true', help='Remove unmodified pack-owned native skills selected by --client')
    parser.add_argument('--restore-backups', action='store_true', help='With --uninstall, restore the latest recorded backup over each removed original')
    parser.add_argument('--no-skills', action='store_true', help='Suppress external skill listing')
    parser.add_argument('--no-arabic', action='store_true', help='Do not offer the pinned Arabic skill install')
    parser.add_argument('--yes', action='store_true', help='Run the pinned Arabic skill installer without prompting')
    args = parser.parse_args(argv)
    clients = list(dict.fromkeys(args.client or []))
    if args.restore_backups and not args.uninstall:
        parser.error('--restore-backups requires --uninstall')
    if args.uninstall and (args.dir or not clients):
        parser.error('--uninstall requires --client with --scope project|user, and cannot use --dir')
    if clients:
        if 't3' in clients and len(clients) > 1:
            parser.error('--client t3 cannot be combined with other clients')
        if 't3' in clients and not args.provider:
            parser.error('T3 Code uses a selected provider; add --provider claude, codex, or opencode')
        if 't3' not in clients and args.provider:
            parser.error('--provider is only valid with --client t3')
        if args.dir or args.scope not in ('project', 'user'):
            parser.error('native installation requires --scope project or user, and cannot use --dir')
        if args.scope == 'project' and not args.project_root:
            parser.error('--scope project requires --project-root')
        if args.scope == 'user' and args.project_root:
            parser.error('--scope user cannot be combined with --project-root')
        target = user_home() if args.scope == 'user' else Path(args.project_root).resolve()
    else:
        if args.scope or args.project_root or args.provider:
            parser.error('--scope, --project-root, and --provider require --client')
        target = Path(args.dir or '.').resolve()
    if not target.is_dir():
        raise ValueError(f'Target directory does not exist: {target}')
    if args.uninstall:
        roots = []
        for client in clients:
            root = native_root(client, args.provider, target, args.scope)
            if root not in roots:
                roots.append(root)
        print(f'Hermes Design Pack uninstaller\nTarget: {target}\nMode: {"DRY RUN" if args.dry_run else "UNINSTALL"}')
        records = {root: load_ownership_strict(root) for root in roots}
        failed = False
        for root in roots:
            failed |= bool(uninstall(root, args.dry_run, args.restore_backups, records[root]).failed)
        if args.dry_run:
            print('Dry run complete; no files or directories were changed.')
        return 1 if failed else 0
    manifest = json.loads((ROOT / 'MANIFEST.json').read_text(encoding='utf-8'))
    operations = []
    for client in clients or [None]:
        operations.extend(build_operations(client, args.provider, target, manifest, args.scope))
    validate_operations(operations, [target])
    print(f'Hermes Design Pack installer\nTarget: {target}\nMode: {"DRY RUN" if args.dry_run else "INSTALL"}')
    if clients == ['t3']:
        print(f'T3 Code host; provider format: {args.provider}. Target must be the provider session workspace.')
    report = apply_operations(operations, args.force, args.dry_run)
    if not args.no_skills:
        print('\nExternal skill references (verify sources before installation):')
        for skill in manifest.get('external_skills', []):
            print(f"  {skill['id']}: {skill['status']}")
    print(f'\nFiles planned/copied: {len(report.written)}; skipped: {len(report.skipped)}')
    if report.failed:
        print(f'\nFAILED ({len(report.failed)}):')
        for path, reason in report.failed:
            print(f'  {path}: {reason}')
        print('Some files could not be installed; see FAILED entries above.', file=sys.stderr)
    print(f'\nFiles planned/copied: {copied}; skipped: {skipped}')
    if not args.no_arabic:
        install_arabic_skill(manifest, args.client, args.dry_run, args.yes)
    if args.dry_run:
        print('Dry run complete; no files or directories were created.')
    return 1 if report.failed else 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        sys.exit(1)
