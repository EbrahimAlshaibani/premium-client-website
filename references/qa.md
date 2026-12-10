# QA loop

Run this before calling anything finished, and again after every round of design changes.

## 1. Automated

- **Feature tests** (PHPUnit / Django TestCase): every public page in every locale returns 200 with the right `dir`; content appears in the requested language; the language switcher points to the same page; `/` redirects by `Accept-Language`; unknown pages 404; hidden items are not public; the contact form stores a message, requires a way to reply, drops honeypot submissions and is rate limited; saving content clears the page cache; the sitemap lists every locale; every dashboard page renders; saving translated fields keeps all languages. Seed with the real seeders, with uploads faked.
- **Overflow:** `node scripts/overflow.mjs <baseUrl> <paths…>` reports elements wider than a 375 px viewport per page (ignores marquees and parallax art). Must be empty.
- **Restraint:** `python scripts/restraint.py <full-page 1440 shot> <full-page 390 shot>` reports, per screen, the share of strong colour, the number of hue families and whether the canvas is tinted (cream, pastel, brand-coloured). More than one screen over budget means the page is too loud: tone it down per the restraint rule before anything else. A flagged screen that is a real photograph is fine; look at it.
- **Build:** the production asset build passes and the core JS stays within budget (note gzip sizes for the brief).

## 2. Screenshots

The Claude browser pane is often too narrow to judge design, and hidden tabs freeze animations. Use the local Chrome through `playwright-core` (no browser download):

```bash
# once per machine (fetches playwright-core only; it drives the installed Chrome):
cd <skill>/scripts && npm install
# full-page layout shots (reduced motion, lazy images loaded):
MSYS_NO_PATHCONV=1 node <skill>/scripts/shot.mjs <outDir> 1440 900 full /ar /en /ar/services
MSYS_NO_PATHCONV=1 node <skill>/scripts/shot.mjs <outDir> 390 844 full /ar
# motion on, viewport shots at scroll positions:
STOPS=0,900,1800 MSYS_NO_PATHCONV=1 node <skill>/scripts/shot.mjs <outDir> 1440 900 motion /en
# a static mock file: BASE_URL=file:///D:/path/to/folder  then the path /hero.html
```

Plain headless Chrome flags cannot make a window narrower than ~500 px, so phone shots taken with `--window-size=390,…` are wrong; the script sets a real 390 px viewport.

`MSYS_NO_PATHCONV=1` stops Git Bash on Windows from rewriting `/ar` into a Windows path; it also stops it converting the script path, so write that one Windows-style (`C:/Users/…/scripts/shot.mjs`, not `/c/Users/…`). Set `BASE_URL` for a non-default host.

Crop full pages into readable pieces (`python scripts/contact_sheet.py crop <png> <y> <height> <out>`) and look at each one.

## 3. What to look for

- First, the distance test: shrink the first screen to a thumbnail next to a respected site in the same sector. If yours is the louder one (more colour, bigger type, more labels, chips or decoration), turn the dials down before fixing details.
- Text collisions, a single word alone on a headline line, buttons whose labels run too long
- Half-empty sections (a lonely card, an empty right half of a hero)
- Grids that leave a gap in the last row
- Images that do not match their caption, or white strips where a frame is taller than its image
- Every language: Arabic letter joining after animation, Latin words and numbers in the right place inside Arabic sentences, arrows pointing the reading direction, Chinese line breaks
- Mobile: no horizontal scroll, tap targets ≥ 44 px, the main action reachable in the first screen
- Dashboard: the logo renders inside the panel, every page loads, labels are translated

## 4. Report honestly

State what was checked, what was not (and why), and any content still marked DRAFT.
