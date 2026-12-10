"""Measure colour restraint in screenshots (needs Pillow).

  python restraint.py <screenshot.png> [more.png …] [--screen 900]

For each viewport-high slice of a full-page shot it reports:
  strong %  share of pixels that are clearly coloured (saturation > 0.35 and not near-black),
            excluding nothing: photos count too, so a photo hero full of colour will show up;
  hues      how many distinct hue families (saturation > 0.12, so sand and pastels count) cover
            at least 3% of the slice;
  canvas    the slice's most common colour, flagged "tinted" when it is cream, pastel or coloured
            (saturation > 0.06) rather than a neutral white, grey or charcoal.

Budgets from the restraint rule: strong <= 20% on most screens (one band per page may exceed it),
hues <= 2 per screen, canvas neutral except on the page's one band. A slice over budget is marked with !. Photos legitimately carry colour:
if a flagged slice is a photograph, look at it and decide; flat colour fields and pastels are the
usual culprits.
"""
import colorsys
import sys

from PIL import Image


def analyse(img):
    small = img.convert('RGB').resize((160, max(1, int(160 * img.height / img.width))))
    strong = 0
    hues = [0] * 12
    pixels = list(small.getdata())
    for r, g, b in pixels:
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        if s > 0.35 and v > 0.25:
            strong += 1
        if s > 0.12 and v > 0.25:
            hues[int(h * 12) % 12] += 1
    total = len(pixels)
    families = sum(1 for count in hues if count / total >= 0.03)
    quantised = small.quantize(colors=8).convert('RGB')
    canvas = max(quantised.getcolors(), key=lambda c: c[0])[1]
    _, sat, val = colorsys.rgb_to_hsv(*(c / 255 for c in canvas))
    tinted = sat > 0.06 and val > 0.35  # a brand dark greyed to near-black is a neutral dark canvas
    return 100 * strong / total, families, '#%02X%02X%02X' % canvas, tinted


def main():
    args = sys.argv[1:]
    screen = 900
    if '--screen' in args:
        i = args.index('--screen')
        screen = int(args[i + 1])
        del args[i:i + 2]
    if not args:
        sys.exit(__doc__)
    over = 0
    for path in args:
        img = Image.open(path)
        scale = img.width / 1440 if img.width > 1000 else img.width / 390
        step = max(1, int(screen * scale))
        print(path)
        flagged = 0
        for top in range(0, img.height, step):
            part = img.crop((0, top, img.width, min(img.height, top + step)))
            if part.height < step * 0.3:
                continue
            pct, families, canvas, tinted = analyse(part)
            bad = pct > 20 or families > 2 or tinted
            flagged += bad
            note = '  ! tinted canvas' if tinted else ('  !' if bad else '')
            print(f"  screen {top // step + 1}: strong {pct:5.1f}%  hues {families}  canvas {canvas}{note}")
        over += flagged > 1
        if flagged > 1:
            print('  more than one screen over budget: the page is too loud')
    sys.exit(1 if over else 0)


if __name__ == '__main__':
    main()
