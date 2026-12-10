# Imagery

## Contents
1. Logos
2. Client photography
3. Interim stock photos (Unsplash) and visual verification
4. Serving images

## 1. Logos

- Ask for SVG or high-resolution originals. If only JPG/PNG on white exist, trim the margins (`scripts/trim_logo.py`) and convert to WebP; show them on white tiles so the white background is intentional.
- Redraw the primary mark as SVG paths when it is geometric (Z Group's frame and Z): it then scales crisply, takes CSS colours, and can be stroke-animated. Compare the redraw with the original at large size before using it.
- Measure crop coordinates on the original file, not on an already trimmed copy.
- Generate the favicon, Apple touch icon and an OG image (1200×630) from the real logo.

## 2. Client photography

Real photos of the client's people, branches, products and work beat any stock. Put a "photos to request" list in the direction and in the final report. Make every photo slot editable in the dashboard.

## 3. Interim stock photos

Only with the user's go-ahead (downloading files needs permission). Unsplash photos are free for commercial use; avoid Unsplash+ (premium) images.

The Unsplash site and API may block automated access, but the image CDN works with known photo IDs:

```
https://images.unsplash.com/photo-<id>?w=360&h=240&fit=crop&q=60&fm=jpg    # preview
https://images.unsplash.com/photo-<id>?w=1800&q=82&fm=jpg                  # final
```

**Verify every photo visually before using it.** For a quick look without downloading anything, hotlink the candidates in a throwaway HTML contact sheet and screenshot it with `scripts/shot.mjs`; downloading the finals into the project still needs the user's go-ahead. Download small previews, build a labelled contact sheet (`scripts/contact_sheet.py`), and look at it. Remembered IDs are often wrong: on Z Group, a "Makkah" ID was actually Madinah and a "Geneva" ID was a mountain valley. Reject photos that:

- show a different place, object or religion-sensitive site than the caption claims;
- contain other companies' brand marks (payment apps, airlines unless they are a named partner);
- would mislead about what the client does (e.g. the Great Wall for an exchange shop called "Beijing").

When no correct photo exists, use an honest substitute (a country landscape for a city card, labelled by country) or a brand-coloured plate with a motif, and tell the user.

Convert finals to WebP (max 1600 px wide, quality ~78) and seed them from `database/seeders/photos/` (Laravel) or a fixtures folder (Django), so a fresh install has them.

## 4. Serving images

- Responsive variants (480/960/1600 WebP) with `srcset`/`sizes`, explicit width/height, `loading="lazy"` except the hero (`fetchpriority="high"`).
- Under brand colour washes, photos become part of the identity: `bg-[color-mix(in srgb, var(--accent) 78%, transparent)] mix-blend-multiply` over the image, plus a lighter tint layer.
- A file-backed image cache keyed by path + modification time, so replacing an upload regenerates variants.
