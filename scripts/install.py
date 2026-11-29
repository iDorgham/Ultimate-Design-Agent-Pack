#!/usr/bin/env python3
"""Install the files enumerated by the pack manifest."""
import argparse
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def safe_path(base, relative):
    path = Path(relative)
    if path.is_absolute() or not relative or '..' in path.parts:
        raise ValueError(f'Unsafe manifest path: {relative}')
    result = (base / path).resolve()
    if not result.is_relative_to(base.resolve()):
        raise ValueError(f'Path escapes destination: {relative}')
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dir', help='Existing portable destination directory')
    parser.add_argument('--client', choices=['codex'], help='Native client adapter (currently Codex only)')
    parser.add_argument('--scope', choices=['project'], help='Native installation scope')
    parser.add_argument('--project-root', help='Existing project root for native installation')
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--force', action='store_true')
    parser.add_argument('--no-skills', action='store_true', help='Suppress external skill listing')
    args = parser.parse_args(argv)
    if args.client:
        if args.dir or args.scope != 'project' or not args.project_root:
            parser.error('native Codex installation requires --scope project and --project-root, and cannot use --dir')
        target = Path(args.project_root).resolve()
    else:
        if args.scope or args.project_root:
            parser.error('--scope and --project-root require --client')
        target = Path(args.dir or '.').resolve()
    if not target.is_dir():
        raise ValueError(f'Target directory does not exist: {target}')
    manifest = json.loads((ROOT / 'MANIFEST.json').read_text(encoding='utf-8'))
    operations = []
    if args.client == 'codex':
        destination = safe_path(target, '.agents/skills')
        support = ('workflows/production-routing.md', 'templates/project-record.md', 'knowledge-base/art-direction.md')
        for name in manifest['directories']['skills']['files']:
            src = safe_path(ROOT / 'skills', name)
            if not src.is_file() or Path(name).name != 'SKILL.md':
                raise ValueError(f'Invalid skill source: {src}')
            skill_dir = Path(name).parent
            if len(skill_dir.parts) != 1:
                raise ValueError(f'Invalid skill directory: {name}')
            body = src.read_text(encoding='utf-8')
            dependencies = [item for item in support if f'`{item}`' in body]
            # Include cross-referenced support documents as one self-contained bundle.
            if dependencies:
                dependencies = list(support)
            for item in dependencies:
                body = body.replace(f'`{item}`', f'`references/{Path(item).name}`')
            operations.append((src, safe_path(destination, name), body.encode('utf-8')))
            for item in dependencies:
                reference = safe_path(ROOT, item)
                if not reference.is_file():
                    raise ValueError(f'Missing skill reference: {reference}')
                content = reference.read_text(encoding='utf-8')
                for linked in support:
                    content = content.replace(f'`{linked}`', f'`{Path(linked).name}`')
                dest = safe_path(destination, f'{skill_dir.as_posix()}/references/{reference.name}')
                operations.append((reference, dest, content.encode('utf-8')))
    else:
        for group, info in manifest['directories'].items():
            source_dir = safe_path(ROOT, group)
            destination = safe_path(target, info['target'])
            for name in info['files']:
                src = safe_path(source_dir, name)
                dest = safe_path(destination, name)
                if not src.is_file():
                    raise ValueError(f'Manifest file missing: {src}')
                operations.append((src, dest, None))
    if len({dest for _, dest, _ in operations}) != len(operations):
        raise ValueError('Manifest contains duplicate destination paths')
    copied = skipped = 0
    print(f'Hermes Design Pack installer\nTarget: {target}\nMode: {"DRY RUN" if args.dry_run else "INSTALL"}')
    for src, dest, content in operations:
        if dest.exists() and not args.force:
            print(f'SKIP   {dest} (exists; use --force)')
            skipped += 1
            continue
        print(f'{"PLAN" if args.dry_run else "COPY":6} {dest}')
        if args.dry_run and dest.exists() and args.force:
            print(f'PLAN   backup existing {dest}')
        if not args.dry_run:
            dest.parent.mkdir(parents=True, exist_ok=True)
            if dest.exists():
                stamp = datetime.now().strftime('%Y%m%d%H%M%S%f')
                backup = dest.with_name(f'{dest.name}.bak.{stamp}')
                shutil.copy2(dest, backup)
                print(f'BACKUP {backup}')
            if content is None:
                shutil.copy2(src, dest)
            else:
                dest.write_bytes(content)
        copied += 1
    if not args.no_skills:
        print('\nExternal skill references (verify sources before installation):')
        for skill in manifest.get('external_skills', []):
            print(f"  {skill['id']}: {skill['status']}")
    print(f'\nFiles planned/copied: {copied}; skipped: {skipped}')
    if args.dry_run:
        print('Dry run complete; no files or directories were created.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        sys.exit(1)
