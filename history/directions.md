# Directions already used

Every new client site must differ from each entry here on at least three axes (archetype, display type, hero, canvas, signature, motion, colour strategy), and its hero composition and canvas must each differ from every entry. Append one entry per finished project, newest last, in this format:

```
## <Client> · <sector> · <month year> · <stack>
- Concept:
- Archetype:
- Hero:
- Type (ar / en / zh):
- Colour strategy:
- Motif:
- Signature:
- Motion:
- Tags: archetype=<id>; hero=<id>; canvas=<id>; motion=<id>
- URL:
```

The `Tags` ids come from the lists in `references/design-directions.md`; `scripts/pick_axes.py` reads them.

---

## Z Group · holding group (logistics, exchange ×2, travel) · Nov 2026 · Laravel + Filament
- Concept: four companies, one standard; the group as a frame holding four brands
- Archetype: stacked chapters (sticky full-height company cards that scale back as the next arrives), plus a sector photo bento and a destination marquee
- Hero: oversized two-line headline at the reading start, the Z mark redrawn as SVG and stroke-drawn on load; company index row at the bottom
- Type: IBM Plex Sans Arabic / IBM Plex Sans / system CJK; no serif
- Colour strategy: brand-per-unit on an off-white canvas (navy #24477F + periwinkle frame; teal, royal blue, red, navy for the companies); one dark navy numbers band
- Motif: per-sector line art (shipping routes, overlapping currency circles, great-circle flight path, concentric frames)
- Signature: the mark drawing itself, then the company chapters stacking
- Motion: fluid (expo.out line rises, word-scrub statement, counters, clip reveals, magnetic CTA, Lenis)
- Tags: archetype=stacked-chapters; hero=mark-drawn; canvas=light-neutral; motion=fluid
- URL: https://zgroup.eshaibani.com

## smart menu · tech/SaaS (café menu + phone pager, Yemen) · Nov 2026 · Django
- Concept: the customer's own phone is the pager; show the real moment it rings
- Note: a first quiet version (type-led hero, horizontal journey, stone canvas) was rejected by the owner as too plain next to the competitors (devmenu.digital, pingloy.com). Lesson: for a SaaS sold against visually rich local competitors, the product UI itself must be on the first screen.
- Archetype: product theatre + scrollytelling (a sticky phone that changes screen with 4 steps) + bento of live mini-UIs + comparison table + pricing cards
- Hero: headline at the reading start; on the other side a dark stage with an orange glow, an iPhone lock screen where the «طلبك رقم 57 جاهز» notification drops in while a floating cashier card presses «جاهز» (7 s CSS loop)
- Type: Thmanyah Serif Display Bold (headlines) + Thmanyah Sans (text, UI, numbers)
- Colour strategy: near-white canvas #FAF9F7, charcoal #121419 stages, logo orange #B5471B accent + #FF7A2F glow, green only for «جاهز»
- Motif: signal arcs from the logo pulsing around the ready number; dark stages with a warm glow
- Signature: the hero loop (press → lock-screen notification → buzz → «جاي» on the board) and the sticky phone that follows the steps
- Motion: crisp/fluid mix, no libraries (line rise, CSS hero loop, IO-driven sticky phone, staggered reveals, live display tile, tile hover lift)
- Tags: archetype=product-theatre; hero=split-object; canvas=light-neutral; motion=crisp
- URL: local prototype (http://localhost:8456), not deployed

## Global Insurance Co. (Y.S.C) · insurance (Yemen) · Nov 2026 · static HTML via Python/Jinja generator (EN + AR, 35 pages)
- Note: two rejected versions. (1) dark aubergine glow/glass/orbit = "AI slop". (2) a quiet one-page "policy schedule" (restraint rule) = "worse than the old site": the owner wanted a big logo, photo hero, Font Awesome icons, stock photos, multi-page, rich footer. Then: "never gradients or glow buttons". Lesson: for a corporate client replacing a WordPress theme, restraint must not mean empty; solid colours, real photos, icons and full structure.
- Client rules: only services on their own site (no personal/family lines); parent group only in the footer, no group history.
- Archetype: classic corporate multi-page (home, about, services + 11 service pages, news, quote, contact)
- Hero: full-bleed photo slider (port, cranes, tower) with a solid plum overlay, headline + 2 buttons, quick-services strip overlapping the hero bottom
- Type (ar / en): Thmanyah Sans (self-hosted) / Plus Jakarta Sans; Font Awesome 6 solid icons
- Colour strategy: white + tint #F7F4FA sections, plum #512973 solid (buttons, icon tiles, CTA band), teal #00B1BD accent buttons and icons, dark plum #22102F footer; zero gradients, no coloured shadows
- Signature: services mega menu + photo cards with icon tiles; service pages with sticky quote sidebar that pre-fills the quote form
- Motion: hero crossfade + slow zoom, fade-up reveals, counters, card hover lift
- Tags: archetype=corporate-multipage; hero=full-bleed-photo; canvas=light-neutral; motion=fluid
- URL: local (D:/global/website), not deployed

## Tamm (تمّ) · tech/SaaS (work platform + AI assistant) · Nov 2026 · Django (app `website` inside the product)
- Concept: the request becomes the task: a sentence typed to Tamm turns into a card on the board
- Archetype: catalogue grid (seven workspaces as tiles of different scale on a light sheet, one dark photo tile) + features page with sticky index
- Hero: tool-first: two-line headline, one sentence, two actions, then the working tool full width (Tamm chat beside a three-column task board)
- Type (ar / en): Thmanyah Serif Display (headlines, both scripts) + Thmanyah Sans (text, UI)
- Colour strategy: dark-neutral green-black canvas #041B1E, off-white ink, logo green #00BB73 for small accents; one light sheet #EEF1EF for the catalogue and inner pages; one photo CTA
- Motif: the mark's parallelogram as list bullet; brand 3D renders as tile art
- Signature: hero loop (request typed word by word → «تمّ يكتب…» → reply with #155 chip → card lands in «لم تبدأ»), final state shown without JS / with reduced motion
- Motion: restrained (heading reveal, hero loop, FAQ, TOC spy; no libraries)
- Tags: archetype=catalogue-grid; hero=tool-first; canvas=dark-neutral; motion=restrained
- URL: local (/website/ on the appraisal app), not deployed

## Togits (توجذر) · tech / product company (6 products: school ERP, school finder, AI tutor, work platform, ERP, vehicle sales) · Nov 2026 · Django (app `website` in the existing repo)
- Concept: the maker behind products already running Yemeni schools, showrooms and companies; the site is their index and the map of how they belong together
- Archetype: map-led: a pinned dark band where an ecosystem diagram (Togits core → 3 groups on an inner orbit → 6 products on an outer orbit, computed from the data) draws itself on scroll; real product screens as scenes below on white stages
- Hero: index-list: two-line headline, one sentence, two actions, then a ruled product index beside a stage showing the selected product's real screen in a browser frame with its domain; auto-advances with a progress line (v1 hid screens behind hover: the owner's review asked for the product on the first screen, as with smart menu)
- Type (ar / en): Readex Pro 600 (display, both scripts) + IBM Plex Sans Arabic 400/500 (text, its Latin for English)
- Colour strategy: muted-tint canvas #F2F2F0, white stages, ink #151515; logo gold only for the mark, map lines and small markers (#7F6223 for text); one near-black band (the map) per page; product accents as dots only
- Motif: the logo's orbit arc and node dot: orbits and nodes on the map, a dot + hairline section marker
- Signature: the ecosystem map drawing itself while pinned; every node is a link, and on phones it becomes a plain grouped list
- Lesson: for a parent tech company whose products have richer sites, the parent must not look quieter than its products: real screens first screen, client logo wall + film right after the hero, three flagship scenes and compact cards for the rest, sticky WhatsApp bar on phones
- Motion: cinematic, no libraries (line rise on headlines, scrubbed stroke-draw of the map, clip-reveal + slight parallax on product screens, step line fill, index hover preview)
- Tags: archetype=map-led; hero=index-list; canvas=muted-tint; motion=cinematic
- URL: local (D:/websites/togits, http://127.0.0.1:8020/ar/), not deployed
- Rework (same day, owner feedback): v1 rejected as 'type too big, unclear, odd sections, bad Iqraa image, headline too specific'. v2: Thmanyah Serif Display headings + Thmanyah Sans text at a smaller scale (h1 ~48px, h2 ~34px), centred section titles with a small gold eyebrow, white/light-grey alternating sections, product grid with sector tabs, cards with gold icon boxes, real app screens in phone frames on a tinted panel (no annotated dashboard crops), general company headline from the profile ('حلول وأنظمة رقمية مستدامة للمؤسسات'), dark CTA band and dark footer; map, pinned scroll and index hero removed. Lesson: this owner wants conventional clarity first (clear titles, cards, icons, real screens), and never a sector- or country-specific headline for the parent company.
- Tags (v2): archetype=catalogue-grid; hero=split-object; canvas=light-neutral; motion=restrained

## Ahmed Abdulmalik Al-Shaibani · personal official site (businessman biography, Wikipedia source) · Nov 2026 · Laravel 13 + Filament 5 + SQLite
- Concept: a career read by its years; the year is the unit of the whole site
- Archetype: typographic index (draw 1): huge Newsreader year numerals as an index of the career, each darkening as it reaches the reading line
- Hero: photo grid of 35 years (2026 portrait tall, 2025 council, 1989/1991 prints, youth), year chips on each photo; name + role + one-line career at the reading start
- Type: Amiri (ar display) + Readex Pro (ar/en text) / Newsreader (en display and all numerals)
- Colour strategy: photo-led canvas (swapped from light-neutral, all logged); white ground, near-black ink, one accent #7A1C2B taken from the burgundy tie in his portraits, used only for rules, links and the hovered year
- Motif: none drawn; hairline rules and the year numerals are the graphic language
- Signature: the years index (1974 → 2026) on the home page
- Motion: crisp; mosaic staggered fade, rows reveal, years ink in on scroll, all CSS + IntersectionObserver (no GSAP)
- Tags: archetype=typographic-index; hero=photo-grid; canvas=photo-led; motion=crisp
- URL: https://ahmedalshaibani.com
- Lessons: PowerShell 5.1 `Set-Content -Encoding utf8` and pipes into native tools add a BOM (a BOM in bootstrap/providers.php broke every Livewire request; a BOM in a `gh secret set` pipe broke the SSH host) — write files with UTF8Encoding($false) and pass secrets with `--body`. Cache image URLs as disk-relative paths (APP_URL changes otherwise serve dead links). On an EOL Ubuntu with no PHP, a FrankenPHP static binary as a systemd service behind nginx avoids touching apt.

## YCTA (Yemen Club for Touring and Automobile) · motoring club / official documents (IDP, carnet) · Dec 2026 · static Node build (Laravel + Filament planned)
- Concept: the club's product is paper that opens borders; stage the two real documents as objects, then follow the carnet down one road from Sana'a and back
- Archetype: horizontal journey (one pinned dark band: a car follows an SVG road through 4 stations, customs stamps land as it passes), preceded by a pinned "document theatre" for the 3 services, then a dotted world map with arcs to agents
- Hero: centre stage; two-line headline, 2 CTAs, and the grey IDP + orange carnet typeset in HTML/CSS as tilted 3D specimens over a speedometer arc with an amber needle
- Type (ar / en): Thmanyah Sans for both + JetBrains Mono for numerals and labels (owner asked for Thmanyah over Alexandria, for identity)
- Colour strategy: cool paper canvas #F2F4F6, logo blue #015796 for CTAs and one contact band, night #04121D journey band and footer, amber only on needle / road progress / stamps; the documents carry their own real colours
- Motif: the speedometer arc from the logo (hero gauge, loader, scroll HUD) and round passport stamps
- Signature: the road journey with stamps
- Motion: fluid (line-mask headline, documents lift + pointer tilt, needle sweep, word scrub, 2 pinned scenes, map arcs, counters; GSAP + ScrollTrigger + SplitText + Lenis)
- Tags: archetype=horizontal-journey; hero=centre-stage; canvas=light-neutral; motion=fluid
- URL: not deployed yet (local preview)
- Lessons: GSAP overrides the CSS individual `rotate`/`translate` properties, and a CSS `transform` on an SVG element overrides the `transform` attribute GSAP writes with `svgOrigin` (the needle sat unrotated until the CSS transform was removed). `mix-blend-mode:multiply` on a logo stops working once a reveal animation leaves a transform on its parent; give the logo box its own canvas-coloured background. Dashes on `vector-effect:non-scaling-stroke` paths are measured in screen pixels, so `pathLength=1` and `getTotalLength()` both give wrong dash lengths. Chrome full-page screenshots repeat content past 16,384 device pixels; shoot long phone pages at DPR 1.
