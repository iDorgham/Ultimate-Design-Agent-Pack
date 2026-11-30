#!/usr/bin/env python3
"""Check release inventory, metadata and local Markdown links."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
GROUPS = ('commands', 'workflows', 'knowledge-base', 'tutorials', 'templates', 'skills', 'examples')


def check(root=ROOT):
    errors = []
    manifest = json.loads((root / 'MANIFEST.json').read_text(encoding='utf-8'))
    json.loads((root / 'docs' / 'reference' / 'mcp-config.example.json').read_text(encoding='utf-8'))
    for group in GROUPS:
        actual = {
            p.relative_to(root / group).as_posix()
            for p in (root / group).rglob('*')
            if p.is_file() and '__pycache__' not in p.parts and p.suffix not in ('.pyc', '.pyo')
        }
        listed = manifest['directories'].get(group, {}).get('files', [])
        if len(listed) != len(set(listed)):
            errors.append(f'{group}: duplicate manifest entries')
        for name in sorted(actual - set(listed)):
            errors.append(f'{group}: unlisted file {name}')
        for name in sorted(set(listed) - actual):
            errors.append(f'{group}: missing file {name}')
    evaluation_files = {p.name for p in (root / 'evaluation').iterdir() if p.is_file()}
    listed_evaluation = manifest['directories'].get('evaluation', {}).get('files', [])
    if evaluation_files != set(listed_evaluation):
        errors.append('evaluation: manifest entries do not match markdown files')
    for skill in (root / 'skills').glob('*/SKILL.md'):
        text = skill.read_text(encoding='utf-8')
        header = re.match(r'\A---\s*\n(.*?)\n---\s*\n', text, re.S)
        if not header:
            errors.append(f'{skill}: missing frontmatter')
            continue
        name = re.search(r'^name:\s*(.+?)\s*$', header.group(1), re.M)
        desc = re.search(r'^description:\s*(\S.*)$', header.group(1), re.M)
        if not name or name.group(1) != skill.parent.name or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name.group(1)) or len(name.group(1)) > 64:
            errors.append(f'{skill}: invalid or mismatched name')
        if not desc:
            errors.append(f'{skill}: missing description')
    paths = [root / 'README.md', *(root / 'docs').rglob('*.md'), root / 'research' / 'README.md']
    for group in GROUPS:
        paths.extend((root / group).rglob('*.md'))
    for path in paths:
        content = re.sub(r'```.*?```', '', path.read_text(encoding='utf-8'), flags=re.S)
        for link in re.findall(r'(?<!!)\[[^\]]+\]\(([^)\s]+)(?:\s+[^)]*)?\)', content):
            link = unquote(link.split('#', 1)[0])
            if not link or re.match(r'^[a-zA-Z][\w+.-]*:', link):
                continue
            if not (path.parent / link).exists():
                errors.append(f'{path.relative_to(root)}: broken link {link}')
    return errors


REPO_PATH = re.compile(r'`((?:knowledge-base|workflows|templates|commands|skills|tutorials|examples)/[^`\s]+\.(?:md|json|py|sh|ps1))`')
INSTALLED_REFERENCE = re.compile(r'`(references/[^`\s]+)`')
NATIVE_ADAPTERS = ('claude', 'codex', 'hermes', 'opencode')


def check_native_packaging(adapter, root=ROOT):
    """Build the native packages for an adapter in memory and report self-containment problems."""
    import install
    problems = []
    manifest = json.loads((root / 'MANIFEST.json').read_text(encoding='utf-8'))
    operations = install.build_operations(adapter, None, Path('.').resolve(), manifest)
    files = {}
    for op in operations:
        relative = Path(op.dest).relative_to(install.skills_root(op.dest)).as_posix()
        data = install.operation_bytes(op)
        if relative in files and files[relative] != data:
            problems.append(f'{adapter}: conflicting content for {relative}')
        files[relative] = data
    for relative, data in sorted(files.items()):
        parts = relative.split('/')
        if parts[-1] != 'SKILL.md' or len(parts) != 2:
            continue
        header = re.match(r'\A---\s*\n(.*?)\n---\s*\n', data.decode('utf-8'), re.S)
        if not header:
            problems.append(f'{adapter}: {relative} missing frontmatter')
            continue
        name = re.search(r'^name:\s*(.+?)\s*$', header.group(1), re.M)
        desc = re.search(r'^description:\s*(\S.*)$', header.group(1), re.M)
        if not name or name.group(1) != parts[0]:
            problems.append(f'{adapter}: {relative} name does not match its folder')
        if not desc:
            problems.append(f'{adapter}: {relative} missing description')
    for relative, data in sorted(files.items()):
        if not relative.endswith('.md'):
            continue
        skill = relative.split('/')[0]
        text = data.decode('utf-8')
        for reference in INSTALLED_REFERENCE.findall(text):
            if f'{skill}/{reference}' not in files:
                problems.append(f'{adapter}: {relative} references missing {reference}')
        for leftover in REPO_PATH.findall(text):
            problems.append(f'{adapter}: {relative} still names repository path {leftover}')
    return problems


if __name__ == '__main__':
    try:
        failures = check()
        for adapter in NATIVE_ADAPTERS:
            failures.extend(check_native_packaging(adapter))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        failures = [str(exc)]
    for failure in failures:
        print(f'ERROR: {failure}')
    print(f'Pack validation: {len(failures)} error(s)')
    sys.exit(bool(failures))
