"""Image helpers for QA and photo selection (needs Pillow).

  python contact_sheet.py sheet <dir> <out.png> [columns]
      Labelled grid of every .jpg/.png/.webp in <dir>: use it to verify stock photos
      actually show what their names claim before using them.

  python contact_sheet.py crop <in.png> <y> <height> <out.png> [x] [width]
      Crop a region of a full-page screenshot so it can be inspected at full resolution.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw


def sheet(folder, out, columns=4, cell=(360, 240), label_h=24):
    files = sorted(p for p in Path(folder).iterdir() if p.suffix.lower() in {'.jpg', '.jpeg', '.png', '.webp'})
    if not files:
        sys.exit(f'no images in {folder}')
    rows = (len(files) + columns - 1) // columns
    canvas = Image.new('RGB', (columns * cell[0], rows * (cell[1] + label_h)), 'white')
    draw = ImageDraw.Draw(canvas)
    for i, f in enumerate(files):
        x, y = (i % columns) * cell[0], (i // columns) * (cell[1] + label_h)
        with Image.open(f) as im:
            im = im.convert('RGB')
            im.thumbnail(cell)
            canvas.paste(im, (x + (cell[0] - im.width) // 2, y + label_h))
        draw.text((x + 6, y + 5), f.stem, fill='black')
    canvas.save(out)
    print(f'{len(files)} images -> {out}')


def crop(src, y, height, out, x=0, width=None):
    with Image.open(src) as im:
        width = width or im.width - x
        im.crop((x, y, x + width, min(im.height, y + height))).save(out)
    print(out)


if __name__ == '__main__':
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    cmd, *args = sys.argv[1:]
    if cmd == 'sheet':
        sheet(args[0], args[1], int(args[2]) if len(args) > 2 else 4)
    elif cmd == 'crop':
        crop(args[0], int(args[1]), int(args[2]), args[3], *(int(a) for a in args[4:6]))
    else:
        sys.exit(__doc__)
