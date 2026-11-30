"""Render an authored production JSON into a new production folder. Python 3.9+."""
import argparse
import csv
import json
import re
import shutil
import tempfile
from pathlib import Path


def identifier(value):
    if not re.fullmatch(r'[A-Za-z][A-Za-z0-9-]{0,62}', value) or value.upper() in {'CON','AUX','NUL','PRN', *(f'COM{i}' for i in range(10)), *(f'LPT{i}' for i in range(10))}:
        raise ValueError(f'Invalid ID: {value}')
    return value


def render(plan, root):
    def put(path, content):
        dest = root / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content.rstrip() + '\n', encoding='utf-8')

    def dump(obj):
        return json.dumps(obj, ensure_ascii=False, indent=2)

    put('production.json', dump(plan))
    put('00-brief.md', plan['brief'])
    put('01-creative-direction.md', plan['direction'])
    refs = plan['references']
    usage = {key: [] for key in refs}
    seen = set()
    batch = []
    counts = {'image': 0, 'video': 0}
    rows = []
    for key, details in refs.items():
        identifier(key)
        if key.casefold() in seen:
            raise ValueError(f'Duplicate reference: {key}')
        seen.add(key.casefold())
        put(f'references/{key}.md', details)
    seen.clear()
    for item in plan['deliverables']:
        key = identifier(item['id'])
        kind = item['type']
        counts[kind] += 1
        if key.casefold() in seen:
            raise ValueError(f'Duplicate deliverable: {key}')
        seen.add(key.casefold())
        base = f'{kind}s/{key}'
        shots = item['shots']
        if not shots or (kind == 'image' and len(shots) != 1):
            raise ValueError(f'Invalid coverage: {key}')
        elapsed = 0
        board = []
        ids = set()
        for shot in shots:
            sid = identifier(shot['id'])
            if sid.casefold() in ids:
                raise ValueError(f'Duplicate shot: {sid}')
            ids.add(sid.casefold())
            path = base if kind == 'image' else f'{base}/shots/{sid}'
            uid = f'{key}/{sid}'
            notes = []
            for ref in shot['refs']:
                usage[ref].append(uid)
                notes.append(f'{ref}: {refs[ref]}')
            description = shot['description']
            prompt = '\n\n'.join([plan['direction'], item['format'], shot['prompt'], *notes])
            put(path + '/shot.md', f"# {uid} — {item['title']}\n\n{description}\n\nReferences: " + ', '.join(shot['refs']))
            provider = shot.get('provider_prompt', '')
            put(path + '/prompt.md', prompt + ('\n\nProvider version\n\n' + provider if provider else ''))
            batch.append(dict(id=uid, method=shot['method'], refs=shot['refs'], prompt=prompt, provider_prompt=provider))
            if 'previs' in shot:
                put(f'previs/{key}-{sid}/scene-and-camera.md', shot['previs'])
            if kind == 'video':
                duration = shot['seconds']
                if not 0 < duration < float('inf'):
                    raise ValueError(f'Invalid duration: {uid}')
                board.append(f'## {elapsed:g}–{elapsed+duration:g}s · {sid}\n\n{description}')
                elapsed += duration
        if kind == 'video':
            if abs(elapsed - item['seconds']) > 0.000001:
                raise ValueError(f'Board timing differs from requested duration: {key}')
            put(base + '/storyboard.md', '\n\n'.join(board))
            put(base + '/edit-and-sound.md', item['edit'])
            put(base + '/treatment.md', item['title'] + '\n\n' + item['purpose'])
        rows.append([key, kind, item['title'], item['purpose'], item['format'], elapsed, 'planned'])
    if counts != plan['counts']:
        raise ValueError(f'Expected {plan["counts"]}, found {counts}')
    with (root / '02-deliverables.csv').open('w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['id','type','title','purpose','format','seconds','status'])
        writer.writerows(rows)
    put('references/usage.json', dump(usage))
    put('exports/prompt-batch.json', dump(batch))
    put('exports/handoff.md', plan['handoff'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan', type=Path)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    plan = json.loads(args.plan.read_text(encoding='utf-8-sig'))
    target = args.destination.resolve()
    if target.exists():
        parser.error('Choose a new production or revision directory.')
    target.parent.mkdir(parents=True, exist_ok=True)
    temp = Path(tempfile.mkdtemp(dir=target.parent))
    try:
        render(plan, temp)
        temp.rename(target)
    finally:
        if temp.exists():
            shutil.rmtree(temp)


if __name__ == '__main__':
    main()
