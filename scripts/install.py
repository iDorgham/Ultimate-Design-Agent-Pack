#!/usr/bin/env python3
"""Install the files enumerated by the pack manifest."""
import argparse
import json
import re
import shutil
import sys
from collections import namedtuple
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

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


def build_operations(client, provider, target, manifest):
    """Enumerate every file operation for a client (None = portable --dir mode)."""
    operations = []
    if client:
        adapter = provider if client == 't3' else client
        destination = safe_path(target, '.claude/skills' if adapter == 'claude' else '.agents/skills')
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


def apply_operations(ops, force, dry_run):
    """Perform operations, continuing after per-file OSErrors; returns a Report."""
    report = Report()
    done = set()
    for op in ops:
        dest = op.dest
        if dest in done:
            continue
        done.add(dest)
        if dest.exists() and not force:
            print(f'SKIP   {dest} (exists; use --force)')
            report.skipped.append((dest, 'exists; use --force'))
            continue
        print(f'{"PLAN" if dry_run else "COPY":6} {dest}')
        if dry_run and dest.exists() and force:
            print(f'PLAN   backup existing {dest}')
        if not dry_run:
            try:
                dest.parent.mkdir(parents=True, exist_ok=True)
                if dest.exists():
                    stamp = datetime.now().strftime('%Y%m%d%H%M%S%f')
                    backup = dest.with_name(f'{dest.name}.bak.{stamp}')
                    shutil.copy2(dest, backup)
                    report.backups.append(backup)
                    print(f'BACKUP {backup}')
                if op.content is None:
                    shutil.copy2(op.src, dest)
                else:
                    dest.write_bytes(op.content)
            except OSError as exc:
                print(f'FAILED {dest}: {exc}')
                report.failed.append((dest, str(exc)))
                continue
        report.written.append((dest, 'planned' if dry_run else 'written'))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dir', help='Existing portable destination directory')
    parser.add_argument('--client', action='append', choices=['claude', 'codex', 'hermes', 'opencode', 't3'], help='Native project-scope adapter; repeat to install several (t3 must be used alone)')
    parser.add_argument('--provider', choices=['claude', 'codex', 'opencode'], help='T3 Code provider whose workspace skill format to install')
    parser.add_argument('--scope', choices=['project'], help='Native installation scope')
    parser.add_argument('--project-root', help='Existing project root for native installation')
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--force', action='store_true')
    parser.add_argument('--no-skills', action='store_true', help='Suppress external skill listing')
    args = parser.parse_args(argv)
    clients = list(dict.fromkeys(args.client or []))
    if clients:
        if 't3' in clients and len(clients) > 1:
            parser.error('--client t3 cannot be combined with other clients')
        if 't3' in clients and not args.provider:
            parser.error('T3 Code uses a selected provider; add --provider claude, codex, or opencode')
        if 't3' not in clients and args.provider:
            parser.error('--provider is only valid with --client t3')
        if args.dir or args.scope != 'project' or not args.project_root:
            parser.error('native installation requires --scope project and --project-root, and cannot use --dir')
        target = Path(args.project_root).resolve()
    else:
        if args.scope or args.project_root or args.provider:
            parser.error('--scope, --project-root, and --provider require --client')
        target = Path(args.dir or '.').resolve()
    if not target.is_dir():
        raise ValueError(f'Target directory does not exist: {target}')
    manifest = json.loads((ROOT / 'MANIFEST.json').read_text(encoding='utf-8'))
    operations = []
    for client in clients or [None]:
        operations.extend(build_operations(client, args.provider, target, manifest))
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
    if args.dry_run:
        print('Dry run complete; no files or directories were created.')
    return 1 if report.failed else 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        sys.exit(1)
