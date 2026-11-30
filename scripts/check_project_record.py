#!/usr/bin/env python3
"""Check a filled design project record before it is handed off.

A record must keep its four sections, fill the required fields, and back each
research row with a direct-inspection flag and an observation. Run it on a
copy of templates/project-record.md once the project has real content.
"""
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = ['## Brief', '## Research and direction', '## Review and verification', '## Delivery']
REQUIRED_FIELDS = {
    '## Brief': [
        'Goal and primary audience or task',
        'Success criteria and scope',
        'Known facts, assumptions and unresolved questions',
    ],
    '## Delivery': [
        'Source of truth and actual artifact paths',
        'Checks performed and evidence; checks not performed',
        'Open issues, owners, next actions and acceptance decision',
    ],
}
INSPECTED_VALUES = {'yes', 'no', 'unknown'}


def split_sections(text):
    sections = {}
    current = None
    for line in text.splitlines():
        if line.startswith('## '):
            current = line.strip()
            sections[current] = []
        elif current is not None:
            sections[current].append(line)
    return sections


def tables(lines):
    """Return each Markdown table in a section as a list of data rows (header and separator skipped)."""
    found, block = [], []
    for line in lines + ['']:
        if line.strip().startswith('|'):
            block.append(line)
            continue
        if block:
            found.append([[c.strip() for c in row.strip().strip('|').split('|')] for row in block[2:]])
            block = []
    return found


def field_value(lines, label):
    for line in lines:
        match = re.match(r'^- (.+?):\s*(.*)$', line)
        if match and match.group(1).strip() == label:
            return match.group(2).strip()
    return None


def check(text):
    errors = []
    sections = split_sections(text)
    for heading in REQUIRED_SECTIONS:
        if heading not in sections:
            errors.append(f'missing section: {heading}')
    for heading, labels in REQUIRED_FIELDS.items():
        if heading not in sections:
            continue
        for label in labels:
            value = field_value(sections[heading], label)
            if value is None:
                errors.append(f'{heading}: missing field "{label}"')
            elif not value:
                errors.append(f'{heading}: empty field "{label}"')
    research = sections.get('## Research and direction', [])
    found = tables(research)
    sources = found[0] if found else []
    if not sources:
        errors.append('research: no source rows; record at least one source or state none was used')
    for row in sources:
        if len(row) != 5:
            errors.append('research source row has the wrong number of cells')
            continue
        flag = row[1].lower()
        if flag not in INSPECTED_VALUES:
            errors.append(f'research row "{row[0]}": "Directly inspected?" must be yes, no or unknown')
        elif flag == 'yes' and not row[2]:
            errors.append(f'research row "{row[0]}": marked inspected but has no observation')
    return errors


def main(argv):
    if len(argv) != 2:
        print('usage: check_project_record.py RECORD.md', file=sys.stderr)
        return 2
    errors = check(Path(argv[1]).read_text(encoding='utf-8'))
    for error in errors:
        print(f'ERROR {error}')
    print(f'Project record: {len(errors)} error(s)')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
