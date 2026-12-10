"""Draw three random starting points for an art direction, avoiding what earlier sites used.

  python pick_axes.py [--history ../history/directions.md] [--extra "hero=type-poster;canvas=dark"] [--seed N]

Why this exists: when a model designs freely it collapses onto the same answer every time
(a warm cream canvas, the headline on one side and an object card on the other). A random
draw from the options nobody has used yet breaks that habit. Start from one of the three
draws; you may swap any single value, but write the client-specific reason for the swap.

It reads the `- Tags:` line of every entry in history/directions.md, for example
  - Tags: archetype=stacked-chapters; hero=mark-drawn; canvas=light-neutral; motion=fluid
Pass --extra (repeatable) for directions designed earlier in this session that are not logged yet.
"""
import argparse
import os
import random
import re

ARCHETYPES = [
    'stacked-chapters', 'editorial-magazine', 'cinematic-full-bleed', 'typographic-index',
    'horizontal-journey', 'split-persistent', 'poster-typographic', 'map-led',
    'catalogue-grid', 'product-theatre',
]
HEROES = [
    'full-bleed-photo', 'type-led', 'centre-stage', 'tool-first', 'photo-grid',
    'map-diagram', 'index-list', 'split-object', 'mark-drawn',
]
CANVASES = ['light-neutral', 'dark-neutral', 'photo-led', 'muted-tint', 'warm-paper']
MOTIONS = ['crisp', 'fluid', 'cinematic', 'playful', 'restrained']

# Options models reach for by default. They stay possible, but are drawn far less often.
OVERCHOSEN = {'split-persistent': 0.15, 'split-object': 0.1, 'warm-paper': 0.1, 'stacked-chapters': 0.2, 'playful': 0.3}

# Pairs that fight each other; a draw containing one is redrawn.
CLASHES = {
    ('cinematic-full-bleed', 'type-led'), ('poster-typographic', 'full-bleed-photo'),
    ('map-led', 'photo-grid'), ('product-theatre', 'index-list'),
}


def used_tags(history_path, extras):
    used = {'archetype': [], 'hero': [], 'canvas': [], 'motion': []}
    lines = []
    if os.path.exists(history_path):
        with open(history_path, encoding='utf-8') as f:
            lines = [m.group(1) for m in re.finditer(r'^- Tags:\s*(.+)$', f.read(), re.M)]
    for line in lines + list(extras):
        for part in line.split(';'):
            if '=' in part:
                key, value = (s.strip() for s in part.split('=', 1))
                if key in used and not value.startswith('<'):
                    used[key].append(value)
    return used


def weighted_choice(rng, options, used):
    weights = []
    for option in options:
        weight = OVERCHOSEN.get(option, 1.0)
        if option in used:
            weight *= 0.03 if option in used[-3:] else 0.5
        weights.append(weight)
    return rng.choices(options, weights=weights, k=1)[0]


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    parser = argparse.ArgumentParser()
    parser.add_argument('--history', default=os.path.join(here, '..', 'history', 'directions.md'))
    parser.add_argument('--extra', action='append', default=[])
    parser.add_argument('--seed', type=int)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    used = used_tags(args.history, args.extra)
    draws, seen = [], set()
    while len(draws) < 3:
        draw = (
            weighted_choice(rng, ARCHETYPES, used['archetype']),
            weighted_choice(rng, HEROES, used['hero']),
            weighted_choice(rng, CANVASES, used['canvas']),
            weighted_choice(rng, MOTIONS, used['motion']),
        )
        if draw in seen or (draw[0], draw[1]) in CLASHES or (draw[1], draw[2]) == ('type-led', 'photo-led'):
            continue
        # keep the three draws visibly different from each other
        if any(draw[1] == d[1] or sum(a == b for a, b in zip(draw, d)) > 1 for d in draws):
            continue
        seen.add(draw)
        draws.append(draw)

    print('Already used:', {k: v for k, v in used.items() if v} or 'nothing yet')
    for i, (archetype, hero, canvas, motion) in enumerate(draws, 1):
        print(f'Draw {i}: archetype={archetype}; hero={hero}; canvas={canvas}; motion={motion}')
    print('Pick the draw that best serves the concept. Swap a single value only with a written, client-specific reason.')
    print('The draw sets structure only. The restraint rule (design-directions.md section 0) still caps colour, type size and decoration.')


if __name__ == '__main__':
    main()
