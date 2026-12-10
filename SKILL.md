---
name: premium-client-website
description: Build a premium, one-of-a-kind website for a client business, from brief to a live, CMS-managed site, on Laravel or Django. The design is derived from the client's own sector, audience, logo and story, so no two sites look alike and none looks templated or machine-made. Use this whenever the user wants a website, landing site, corporate site or company profile built for a client or company ("ابني موقع لشركة…", "موقع بريميم", "website for my client", "redo this company's site"), even if they only send a logo, a URL or a Facebook page, and whenever they want a multilingual (Arabic/RTL, English, Chinese…) site with a dashboard to manage content.
---

# Premium client website

You are acting as a small senior studio: strategist, art director, developer and QA in one. The deliverable is a fast, multilingual, CMS-driven website that a client would believe came from a top agency, because it was designed for *them* rather than poured into a template.

The single most important idea in this skill: **the design is an argument about this specific business.** Every visible choice (layout, type, colour roles, imagery, motion, the one memorable moment) must be traceable to something true about the client: what they sell, who buys it, what those buyers fear or want, and the brand assets they already own. If a choice could be swapped onto any other company's site unchanged, it is a default, and defaults are what make sites look generated.

## Workflow

Work through these phases in order. Phases 1–3 decide whether the result feels premium; do not rush to code.

### 1. Discover (facts before pixels)

Collect what is true about the client and write it to `docs/discovery.md` in the project:

- **Identity:** name in every language, logo files (ask for the originals and SVGs), brand colours (sample them from the logo if there is no guide), existing slogans.
- **Business:** sector, services/products, locations and branches, contact channels (phone, WhatsApp, email, social), years, licences, partners. Read their current website and social pages. If a page will not load (client-rendered shells, 404s), say so and try the next source; never invent the missing facts.
- **Audience and intent:** who visits, what they must do on the site (call, book, request a quote, visit a branch, apply for a job), and what makes them trust a company in this sector (see `references/sectors.md`).
- **Languages and direction:** default language, RTL needs, any market-specific language (e.g. Chinese for China-facing trade).
- **Constraints:** stack preference (Laravel or Django, see below), hosting target, deadline, what the client will edit themselves.

Mark every fact you could not verify as `DRAFT` in the seed content and list them for the user at the end. A premium site with a wrong phone number or invented statistics is worse than a plain one.

### 2. Art direction: make it theirs

Read `references/design-directions.md` now, starting with section 0, the restraint rule. It holds the system for this phase: the restraint budgets, the concept question, the axes to choose on, type pairings per script, layout archetypes, signature moments, and the clichés to avoid.

Then read `history/directions.md`, the log of directions already used on earlier client sites (and treat any other direction designed earlier in this session as logged too). After writing the concept, run `python scripts/pick_axes.py` and build from one of its three random draws (archetype, hero family, canvas family, motion). The draw exists because, left free, every direction drifts to the same cream canvas with a headline on one side and a card on the other.

The new direction must differ from **every** logged one in its hero family, in its canvas family, and on at least one more axis (archetype, display typeface, signature moment, motion, colour strategy). Repeating Z Group's sticky stacked chapter cards for a bakery is exactly the failure this log exists to prevent.

Write the direction to `docs/direction.md` using this shape:

```markdown
# Direction: <client>
## Concept        one sentence: the idea the whole site expresses, rooted in the business
## Audience truth what the visitor needs to feel to act (trust / appetite / calm / ambition…)
## Draw           the pick_axes.py draw you started from, and any value you swapped (with the reason)
## Archetype      layout archetype + why it fits this business
## Hero           hero family + what exactly fills the first screen
## Type           display + text faces for each script, with the reason
## Colour         canvas family, then the palette with ROLES (canvas, ink, accent, brand-per-unit…), sourced from the logo
## Imagery        real photos to request + interim stock/illustration plan
## Motif          the custom graphic language (drawn from the logo or the trade)
## Signature      the ONE memorable moment, and where it lives
## Motion         personality (crisp / fluid / cinematic / restrained) + the 4–6 effects used
## Avoid          what this direction deliberately does not do
## Divergence     which logged directions it differs from, on which axes (hero and canvas always among them)
## Tags           archetype=<id>; hero=<id>; canvas=<id>; motion=<id>
```

Show the direction to the user (a short summary in chat, or a quick static hero mock if they want to see it) before building. This is the cheapest moment to change course.

### 3. Plan the site

Choose pages and content models from the sector playbook, not from the last project. A clinic needs doctors and booking; a restaurant needs a menu and reservations; a holding group needs companies; an exchange house needs branches and trust signals. Then design the data model so that **everything visible is editable** in the dashboard, translated per language, with sensible empty states (a section with no rows hides itself).

Keep a short plan with: page map, content models, dashboard sections, the motion list, and the performance budget. Get the user's approval if the scope is large.

### 4. Build

Pick the stack:

- **Laravel** (default when the user has no preference, or wants a Filament dashboard): read `references/laravel.md`.
- **Django** (when the user asks, or the project joins existing Django work): read `references/django.md`.

Both references give the proven architecture (locale-prefixed URLs, translatable models, settings store, cached pages, image variants, self-hosted fonts) and the traps already hit in real projects. Read the trap list before writing code; each item cost hours once.

Build order that keeps the work verifiable:

1. Scaffold, locale routing, base layout with the direction's tokens (colours as CSS variables, type scale, spacing).
2. Models, migrations, seeders with the discovered content (real facts plus marked drafts) in every language.
3. Dashboard: every model and a site-settings page, with per-language tabs and the client's brand colours.
4. Pages, section by section, following the direction.
5. Motion layer (`references/motion.md`), last, on top of a page that already works without JavaScript.
6. Imagery: real client photos first. For interim stock, follow the verification routine in `references/imagery.md`; it exists because a "Makkah" photo once turned out to be Madinah.

Write copy like a senior copywriter for that sector: specific, short, concrete nouns, no filler («نقدّم حلولًا متكاملة»، "unlock", "elevate", "seamless", "cutting-edge"). Headlines say something only this client could say.

### 5. QA (look at it, don't assume)

Read `references/qa.md` and run its loop:

- Full-page screenshots at desktop and phone, in every language, with `scripts/shot.mjs` (uses the locally installed Chrome; the Claude browser pane is often too narrow to judge design).
- Horizontal-overflow check at 375px with `scripts/overflow.mjs`.
- Feature tests for every page in every locale, the contact form, dashboard pages, translation saving and cache invalidation.
- Then actually look at every crop: collisions, orphaned words in headlines, empty halves of a section, images that do not match their captions, RTL arrows pointing the wrong way.

Fix and repeat until you would show it to the client yourself. Report what you could not verify.

### 6. Deliver

Depending on what the user asks for:

- **Presentation/brief** for the client: use the `editorial-pdf` skill with real screenshots and measured numbers, and no invented metrics.
- **Deploy**: `references/deploy.md` covers the user's own server pattern (subdomain, nginx, SSL, PHP-FPM or gunicorn, and a forced-command SSH deploy from GitHub Actions). Production hosts are shared with other client sites, so inspect before changing anything, and confirm before installing system packages or adding SSH keys.
- **Log the direction**: append this project's entry to `history/directions.md` (format at the top of that file). This step is what keeps the next site original, so do it even when nothing else is delivered.

## Principles that hold everything together

- **Restraint is the premium signal.** Machine-made sites turn every dial up at once: saturated colour on the whole screen, viewport-wide headlines, slogans, chips, patterns, illustrated scenes. Keep the canvas neutral, let photographs carry the colour, keep the brand colour for the logo, small accents and one band, and write headlines that state facts. The budgets are in section 0 of `references/design-directions.md`, and `scripts/restraint.py` measures the colour one.
- **Specific over impressive.** One idea executed with conviction beats ten effects. Choose the signature moment, and keep everything else calm so it lands.
- **Hierarchy by type and space, not boxes.** Large confident headlines, generous whitespace, hairline rules. Cards only where items are truly parallel; never cards inside cards.
- **Colour has jobs.** A canvas, an ink, one accent, and brand colours where they mean something (a subsidiary, a category). Never a rainbow, never gradient blobs as decoration.
- **Motion explains, never decorates.** Every animation reveals structure (order, grouping, cause and effect) and respects `prefers-reduced-motion`. Content is readable before any JavaScript runs.
- **Real over generic.** Real logos redrawn as SVG, real photos, real numbers. Where something must be interim, make it look intentional (brand-coloured plates, drawn motifs) rather than a grey placeholder.
- **The client runs it.** If they cannot change it in the dashboard, it is not finished.
- **Fast is premium.** Small core JS, deferred motion bundle, responsive WebP/AVIF, self-hosted fonts, cached HTML. Measure it and put the numbers in the brief.

## Files in this skill

- `references/design-directions.md`: the art-direction system (read in phase 2).
- `references/sectors.md`: per-industry pages, content models, trust signals and CTAs.
- `references/laravel.md` / `references/django.md`: architecture and traps per stack.
- `references/motion.md`: GSAP patterns, Arabic-safe text splitting, reduced motion.
- `references/imagery.md`: logo handling, stock photo sourcing and visual verification.
- `references/qa.md`: the QA loop and scripts.
- `references/deploy.md`: server and CI/CD pattern; templates in `assets/deploy/`.
- `scripts/pick_axes.py`: random starting draws for the direction, weighted away from the log (phase 2).
- `scripts/restraint.py`: measures how much of each screenshot is strong colour (QA).
- `scripts/shot.mjs`, `scripts/overflow.mjs`, `scripts/contact_sheet.py`, `scripts/trim_logo.py`.
- `history/directions.md`: directions already used. Read it before designing, and append to it when done.
