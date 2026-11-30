#!/usr/bin/env python3
"""Install the files enumerated by the pack manifest."""
import argparse
import json
import re
import shutil
import subprocess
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


def native_skill_operations(destination, manifest):
    """Package canonical skills and command prompts as native skills."""
    operations = []
    skill_files = manifest['directories']['skills']['files']
    for relative in skill_files:
        src = safe_path(ROOT / 'skills', relative)
        name = Path(relative).parent.name
        body = src.read_text(encoding='utf-8')
        operations.extend(package_skill(src, name, body, destination))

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
        operations.extend(package_skill(src, name, body, destination))
    return operations


def package_skill(src, name, body, destination):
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
        operations.append((reference, ref_dest, content.encode('utf-8')))
    content = body.encode('utf-8')
    skill_dest = safe_path(destination, f'{name}/SKILL.md')
    operations.append((src, skill_dest, content))
    return operations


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
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dir', help='Existing portable destination directory')
    parser.add_argument('--client', choices=['claude', 'codex', 'hermes', 'opencode', 't3'], help='Native project-scope adapter')
    parser.add_argument('--provider', choices=['claude', 'codex', 'opencode'], help='T3 Code provider whose workspace skill format to install')
    parser.add_argument('--scope', choices=['project'], help='Native installation scope')
    parser.add_argument('--project-root', help='Existing project root for native installation')
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--force', action='store_true')
    parser.add_argument('--no-skills', action='store_true', help='Suppress external skill listing')
    parser.add_argument('--no-arabic', action='store_true', help='Do not offer the pinned Arabic skill install')
    parser.add_argument('--yes', action='store_true', help='Run the pinned Arabic skill installer without prompting')
    args = parser.parse_args(argv)
    if args.client:
        if args.client == 't3' and not args.provider:
            parser.error('T3 Code uses a selected provider; add --provider claude, codex, or opencode')
        if args.client != 't3' and args.provider:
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
    if args.client:
        adapter = args.provider if args.client == 't3' else args.client
        destination = safe_path(target, '.claude/skills' if adapter == 'claude' else '.agents/skills')
        operations = native_skill_operations(destination, manifest)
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
    if args.client == 't3':
        print(f'T3 Code host; provider format: {args.provider}. Target must be the provider session workspace.')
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
    if not args.no_arabic:
        install_arabic_skill(manifest, args.client, args.dry_run, args.yes)
    if args.dry_run:
        print('Dry run complete; no files or directories were created.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        sys.exit(1)
