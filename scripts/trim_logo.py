"""Trim the white/transparent margin around a logo and save it as WebP (needs Pillow).

  python trim_logo.py <in> <out.webp> [padding] [threshold]

Pixels lighter than `threshold` (default 235 on every channel) or mostly transparent count as
background. Logos with a thin frame line around the whole image will not trim: crop those by hand,
measuring coordinates on the original file.
"""
import sys

from PIL import Image


def trim(src, out, pad=8, threshold=235):
    im = Image.open(src).convert('RGBA')
    px = im.load()
    w, h = im.size
    xs, ys = [], []
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a > 30 and (r < threshold or g < threshold or b < threshold):
                xs.append(x)
                ys.append(y)
    if not xs:
        sys.exit('nothing to keep: is the logo white on white?')
    box = (max(0, min(xs) - pad), max(0, min(ys) - pad), min(w, max(xs) + pad + 1), min(h, max(ys) + pad + 1))
    im.crop(box).save(out, 'WEBP', quality=92)
    print(f'{out} {box[2] - box[0]}x{box[3] - box[1]}')


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    trim(sys.argv[1], sys.argv[2], *(int(a) for a in sys.argv[3:5]))
