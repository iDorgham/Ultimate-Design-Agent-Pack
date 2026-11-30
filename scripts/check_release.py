#!/usr/bin/env python3
"""Check additional release contracts without running external tools or installers."""
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def prompt_errors(path):
    text = path.read_text(encoding='utf-8-sig')
    body = re.sub(r'\A---\s*\n.*?\n---\s*\n', '', text, count=1, flags=re.S).lstrip()
    expected = 'Trigger: /' + path.stem
    errors = []
    if not body.startswith(expected + '\n'):
        errors.append(f'{path.name}: first prompt line must be {expected}')
    if len(re.findall(r'^Trigger:', body, re.M)) != 1:
        errors.append(f'{path.name}: require exactly one trigger')
    if not body.rstrip().endswith('?'):
        errors.append(f'{path.name}: end with a specific user question')
    if not re.search(r'\bYou are\b', body):
        errors.append(f'{path.name}: require a direct second-person role')
    return errors


def check(root=ROOT, check_git=True):
    errors = []
    for path in sorted((root / 'commands').glob('*.md')):
        errors.extend(prompt_errors(path))
    for group in ('commands', 'skills', 'workflows', 'knowledge-base', 'templates', 'examples', 'docs'):
        for path in (root / group).rglob('*.json'):
            try:
                json.loads(path.read_text(encoding='utf-8-sig'))
            except (OSError, ValueError) as exc:
                errors.append(f'{path.relative_to(root)}: {exc}')
    try:
        json.loads((root / 'MANIFEST.json').read_text(encoding='utf-8'))
        ET.parse(root / 'docs' / 'assets' / 'hermes-cover.svg')
    except (OSError, ValueError, ET.ParseError) as exc:
        errors.append(str(exc))
    index = (root / 'knowledge-base' / 'master-skill-index.md').read_text(encoding='utf-8')
    stripped = re.sub(r'\[[^\]]+\]\(https://github\.com/[^)]+\)', '', index)
    if 'https://github.com/' in stripped:
        errors.append('master-skill-index.md: GitHub source URLs must be clickable Markdown links')
    if check_git:
        result = subprocess.run(['git', 'ls-files', '-s', '--', 'install.sh'], cwd=root,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if result.returncode != 0 or not result.stdout.startswith('100755 '):
            errors.append('install.sh: Git executable mode must be 100755')
    return errors


if __name__ == '__main__':
    try:
        errors = check()
    except (OSError, ValueError) as exc:
        errors = [str(exc)]
    for error in errors:
        print('ERROR: ' + error)
    print(f'Release contracts: {len(errors)} error(s)')
    sys.exit(bool(errors))
