"""Bundle approved views. Usage: python build-character-pack.py manifest.json new-pack.zip (requires Pillow)."""
import argparse
import io
import json
import math
import zipfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('archive', type=Path)
    args = parser.parse_args()
    record = json.loads(args.manifest.read_text(encoding='utf-8-sig'))
    if not all(record.get(k) for k in ('id','version','approved','usage','views')) or record['approved'] is not True:
        parser.error('Supply id, version, approved=true, usage and at least one labeled view.')
    assets = []
    cols = min(3, len(record['views']))
    sheet = Image.new('RGB', (320*cols, 350*math.ceil(len(record['views'])/cols)), 'white')
    draw = ImageDraw.Draw(sheet)
    for i, view in enumerate(record['views']):
        label = view['label']
        path = args.manifest.parent / view['file']
        with Image.open(path) as image:
            tile = ImageOps.contain(ImageOps.exif_transpose(image).convert('RGB'), (310,310))
        x, y = (i % cols)*320, (i // cols)*350
        sheet.paste(tile, (x+(320-tile.width)//2, y))
        draw.text((x+6,y+315), label, fill='black')
        view['file'] = f'views/{i+1:02d}{path.suffix.lower()}'
        assets.append((path, view['file']))
    preview = io.BytesIO()
    sheet.save(preview, format='JPEG', quality=92)
    payload = io.BytesIO()
    with zipfile.ZipFile(payload, 'w', zipfile.ZIP_DEFLATED) as bundle:
        bundle.writestr('manifest.json', json.dumps(record, ensure_ascii=False, indent=2))
        bundle.writestr('contact-sheet.jpg', preview.getvalue())
        for path, dest in assets:
            bundle.write(path, dest)
    with args.archive.open('xb') as output:
        output.write(payload.getbuffer())


if __name__ == '__main__':
    main()
