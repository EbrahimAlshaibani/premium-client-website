# Art direction system

Use this in phase 2. The goal is a direction that could only belong to this client. Work top to bottom: concept first, then the random draw, then each axis, then check divergence against `history/directions.md`.

**Start from a random draw.** Left alone, a model lands on the same site every time: a warm cream canvas, the headline at the reading start and an object or card on the other side. In testing, an exchange house, a dental clinic and a coffee roaster all came out that way. So after writing the concept, run `python scripts/pick_axes.py` (add `--extra "<tags>"` for any direction designed earlier in this session). Designing several directions in one session (alternatives for one client, or several clients)? Do them one after another, never in parallel agents, and pass each finished one's tags with `--extra`: parallel runs cannot see each other and will collide. It draws three combinations of archetype, hero, canvas and motion, weighted away from what the log already holds and from the over-chosen defaults. Pick the draw that best serves the concept and build the direction from it. You may swap one value, with a written reason that names something true about the client. "It feels more premium" or "it suits the sector" is not a reason; sector alone never decides a canvas.

## Contents
0. The restraint rule (read first)
1. Finding the concept
2. The axes (and the options on each)
   - Layout archetype
   - Hero composition
   - Canvas
   - Typography (Arabic, Latin, Chinese)
   - Colour strategy
   - Imagery and motif
   - Signature moment
   - Motion personality
3. Tells that make a site look templated or machine-made
4. Divergence check
5. Two worked examples

---

## 0. The restraint rule (read first)

A site looks machine-made from across the room not because of one wrong choice but because **every dial is turned up at once**: saturated brand colour over the whole screen, a headline as wide as the viewport, a crafted slogan with a full stop, a small label above every heading, chips and pills, a pattern in the background, a flat illustrated landscape, three colours fighting in one view. Testing proved it: forcing "different" directions without limits produced a green-and-gold poster, a mint-teal-sand ticker and a terracotta vector sunset. Each was different, and each looked generated.

Premium sites are quiet. The canvas is neutral, **photographs carry the colour**, one accent appears rarely, the type is confident but does not shout, and the copy states facts. Variety between clients comes from the concept, the composition, the photography and the typeface, never from louder colour.

Budgets. Check every screen against them; they override any draw or direction.

| Dial | Budget |
|---|---|
| Neutral area | At least 80% of every screen is canvas, photograph or ink. |
| Brand colour | A full-width brand-colour field at most **once per page** (one band, the footer, or one statement), never the first screen by default. Logo colours at full strength are for the logo and small accents; large areas use a darkened, greyed version. At most 3 non-neutral colours on the whole page. |
| Display type | Arabic display ~56–96 px on desktop, never sized to fill the viewport; one display weight; the hero headline is one or two lines. Body 17–19 px. |
| First screen | Logo, navigation, one headline, one sentence, at most two actions, one photograph or object. No label line above the headline, no badges, chips or pills, no stats row, no "last updated" pill, no scroll hint text. |
| Decoration | No background patterns, no illustrated scenery or people, no blobs. A motif is a few thin lines with a meaning, used in two or three places, not everywhere. |
| Softeners | Choose at most one of: pill-shaped buttons, rounded cards, soft shadows. |
| Copy | Headlines say what the business is or offers, in plain words: «صرافة وتحويلات في عدن منذ ١٩٩٨», «عيادة أسنان للعائلة في شارع حدة». One crafted line per page at most, never in every heading. No rhetorical pairs («من… إلى…»), no «لا X. فقط Y», no slogan full stops on every heading. |
| Imagery | When a direction needs an image, it is a **photograph** (the client's, or verified stock per `references/imagery.md`). Vector illustrations of places, food, people or teeth read as generated at once. |

**Reference check.** Name one or two real, respected sites from the client's sector or a neighbouring one (a national bank, a well-known clinic group, a serious roaster) and ask: from two metres away, does this page sit comfortably beside them, or does it look like a template demo? If it looks more *designed* than *owned*, turn the dials down until it looks owned.

---

## 1. Finding the concept

Answer these about the client, in writing, before choosing any visual:

1. **What do they move, make, protect or transform?** (goods across borders, money between people, travellers to places, food from kitchen to table, health, buildings…)
2. **What object does their customer hold in this transaction?** A receipt, a boarding pass, a bill of lading, a prescription, a key, a menu, a contract, a banknote. Objects from the trade are the richest source of original graphic language.
3. **What does the visitor need to feel to act?** Trust and safety (finance, health, law), appetite (food), aspiration (real estate, luxury), momentum (logistics, tech), calm (clinics, spas), belonging (education, community).
4. **What would their best salesperson say in one sentence?** That sentence, refined, is usually the hero headline.
5. **What do they already own visually?** The logo's geometry, its colours, a mascot, a building, a signature dish. Redraw and extend these instead of importing new decoration.

The **concept** is one sentence joining 1–3, e.g. "Every transfer is a journey we track for you" (exchange house), "Cargo seen as routes, not boxes" (logistics), "The menu is the hero" (restaurant). Every later choice should serve it.

## 2. The axes

Choose one option per axis and write the reason next to it. The reason must mention the client. "Because it looks premium" is not a reason.

### Layout archetype

| Archetype | What it is | Fits | Watch out |
|---|---|---|---|
| **Stacked chapters** | Full-height cards that pin and stack as you scroll, one per unit | Groups with several companies/products | Used for Z Group; check the log |
| **Editorial magazine** | Asymmetric columns, large serif display, numbered sections, pull quotes | Law, consulting, culture, luxury, journalism | Needs real writing to carry it |
| **Cinematic full-bleed** | Edge-to-edge photo/video scenes, text over imagery, dark palette | Travel, hospitality, real estate, events | Needs great photography |
| **Typographic index** | The page is a list: big rows of names that reveal an image on hover | Portfolios, architecture, brands with many projects | Weak on mobile without care |
| **Horizontal journey** | A pinned section scrolls sideways like a route or timeline | Logistics, history-rich firms, processes | One per site, not every section |
| **Split persistent** | One half stays fixed (image/brand/form), the other scrolls | Clinics, single-product, booking-led sites | Collapse cleanly on mobile |
| **Poster typographic** | Type-led pages, large but measured headlines, very few images, one strong band | Firms whose words are the product, events, agencies | Easy to overdo: keep the restraint budgets |
| **Map-led** | A map or network diagram is the navigation | Branch networks, exchange, shipping, NGOs | Must work as plain list too |
| **Catalogue grid** | Product/menu items as the main structure with filters | Restaurants, retail, menus, fleets | Avoid identical card grids: vary scale |
| **Product theatre** | One object staged large, rotating/zooming with specs | Manufacturers, devices, cars, perfume | Needs a hero object |

You can combine a primary archetype with one secondary moment, never three.

**Choose the archetype by elimination, not attraction.** Shortlist three archetypes that could express the concept, write one line on how each would look for this client, and say why two lose. In testing, **split persistent** was picked for an exchange house, a dental clinic and a coffee roaster in the same batch: a pinned panel is the easy answer whenever the signature is an object (a rate board, a booking card, a label). Treat split persistent and stacked chapters as the two most over-chosen archetypes: use one only when the visitor's main action truly needs a panel that never leaves the screen, and otherwise put the signature object *inside* a different archetype (a rate board as the hero of a map-led site, a roast label as the cover of an editorial page). When several directions are designed in one session, each counts as a logged direction for the next.

### Hero composition

The first screen is where generated sites look most alike, so the hero is chosen as a *family*, not a variation. Ids are what `pick_axes.py` and the history log use.

| Id | What the first screen is | Strong for |
|---|---|---|
| `full-bleed-photo` | One photo or muted video edge to edge, the headline laid over it low at the reading start, almost no UI | Travel, hospitality, food, real estate, any client with one great image |
| `type-led` | No image: a measured headline and one sentence on a calm canvas with generous space, maybe one thin rule | Law, consulting, finance, firms whose words are the product |
| `centre-stage` | One photographed object in the middle, symmetric, type above or below it | Products, a signature item |
| `tool-first` | A plain headline, then the working tool as a quiet full-width bar or table (rate table, booking bar, tracking box) | Exchange, clinics, logistics, any visit that starts with a task |
| `photo-grid` | Two to four photographs in an asymmetric grid with the headline beside or below them | Food, retail, clinics with real rooms, multi-product brands |
| `map-diagram` | A muted map, route or plan in thin lines with the headline set inside it | Branch networks, logistics, real estate, NGOs |
| `index-list` | The headline, then a ruled list (services, rates, lots, destinations) set like a printed index, each row a link | Exchange, menus, roasters, travel |
| `split-object` | Headline at the reading start, a staged object or card on the other side | **Over-chosen.** Only when no other family can carry the concept, and never twice in the log |
| `mark-drawn` | Large headline with the brand mark drawn on screen | Used for Z Group |

Pick by the visitor's first need (a clinic visitor wants to book, an exchange customer wants a rate, a holding group's visitor wants to know who they are), then express that need through the drawn family. A rate board can be an `index-list`, a `tool-first` table or the subject of a `full-bleed-photo` of the real counter. It does not have to be a card beside a headline.

The hero must also differ from every logged hero by family, not only by content. "A rate board beside a headline" and "a booking card beside a headline" are the same hero.

### Canvas

The page background sets the mood before anything is read. It stays **neutral**: variety comes from the photographs and type on it, not from painting the page in brand colours (see the restraint rule).

| Id | What it is | Note |
|---|---|---|
| `light-neutral` | White or a cool very light grey | Clinical, corporate, product-led (Z Group) |
| `dark-neutral` | Charcoal, near-black, or a brand dark greyed until it is almost neutral (green-black, navy-black, brown-black) | Finance with gravitas, coffee, hospitality at night; light type |
| `photo-led` | The first screens are photographs edge to edge; the rest of the page is white or charcoal | Travel, food, real estate, any client with strong photos |
| `muted-tint` | A light grey that leans slightly toward a brand hue (grey-green, grey-blue, stone) | Calm without pastel: never mint, blush, lilac or butter |
| `warm-paper` | Cream, ivory, sand, kraft, beige | **Over-chosen.** Only when the client's real material is paper, and not in the last three logged sites |

A brand-colour field is not a canvas: it is the one strong band the page is allowed (restraint rule).

The canvas family must differ from the last three logged directions. With so few neutral families, the difference between two sites on the same canvas comes from photography, type and composition.

### Typography

Choose one display and one text face per script. Pairing contrast (serif display + sans text, or geometric display + humanist text) gives hierarchy without extra decoration. Self-host the fonts (see the stack references). Check licences: everything below is free for commercial use (OFL or the publisher's free licence) at the time of writing; confirm for anything new.

**Arabic**

| Face | Character | Good for | Notes |
|---|---|---|---|
| IBM Plex Sans Arabic | Neutral, corporate, very legible | Finance, holding groups, tech | Used for Z Group |
| Thmanyah Sans / Serif Display / Serif Text | Contemporary Saudi editorial; the serif is elegant | Editorial, culture, premium briefs | Local files exist at `D:/websites/axover-cosmo/audit-2026-10-22/brief/fonts/` |
| Readex Pro | Rounded geometric, friendly, variable | Tech, education, startups | Strong in bold |
| Alexandria | Geometric modern with character | Real estate, fashion, architecture | Great display sizes |
| Noto Kufi Arabic | Sturdy Kufi, many weights | Signage feel, logistics, industry | Pairs with Noto Naskh for text |
| Noto Naskh Arabic | Classic book Naskh | Long reading, law, religion, heritage | Text face, not display |
| Amiri | Classical Naskh serif | Heritage, publishing, Islamic finance | Headlines need large sizes |
| Reem Kufi | Geometric Kufi display | Restaurants, culture, bold brands | Display only |
| El Messiri | Soft geometric display | Hospitality, cafés | Display only |
| Vazirmatn | Clean, open, excellent hinting | Dashboards, data-heavy pages | Very readable small |
| Aref Ruqaa | Calligraphic Ruqaa | One accent word or a signature only | Never body text |

Overused defaults that read as "generated" when used alone with no reason: Cairo, Tajawal, Almarai. They are fine fonts; just choose them deliberately if at all.

Arabic rules: no letter-spacing, no uppercase transforms, line-height ~1.3 for display and ~1.75 for text, and never split Arabic text into characters for animation (it breaks letter joining).

**Latin** (when the site has English)

- Serif display: Fraunces, Instrument Serif, Newsreader, DM Serif Display, Cormorant Garamond (luxury only)
- Grotesk/sans: IBM Plex Sans, Hanken Grotesk, Schibsted Grotesk, Familjen Grotesk, Bricolage Grotesque, Onest, Geist, Manrope
- Character display: Syne, Unbounded, Space Grotesk (use sparingly)
- Avoid Inter and Poppins as the only typeface: they are the default of most generated sites.

Match the Latin face to the Arabic one's skeleton (geometric with geometric, humanist with humanist) so bilingual pages feel like one brand.

**Chinese**: use the system stack (PingFang SC, Microsoft YaHei, Noto Sans SC) for body text to avoid multi-megabyte font files; for an editorial feel, Noto Serif SC on headlines only, subset. No negative tracking; line-height ~1.7.

### Colour strategy

Derive from the logo first. Then choose a strategy:

The canvas family is chosen above; the strategy decides what the other colours do on it.

- **Quiet canvas + brand accent**: a calm canvas, near-black ink, one accent from the logo. Corporate, finance, clinics.
- **Brand-per-unit**: neutral frame; each company/category carries its own colour (Z Group).
- **Dark luxe**: deep near-black or brand-dark canvas, light type, one metallic or warm accent. Luxury, hospitality, nightlife, premium cars.
- **One strong band**: the page stays neutral and one section (a statement, the contact band, the footer) is a field of the darkened brand colour.
- **Paper and ink**: paper, ink black, a single editorial red/blue. Law, publishing, heritage. (A colour strategy, not a licence for cream: cool white or grey paper works too.)
- **Duotone photography**: every photo tinted to two brand colours, giving a mixed photo set one voice. Useful when stock photos must stand in.

Define colours as tokens with roles (canvas, ink, ink-soft, line, accent, accent-2, dark, brand-unit-N), never as raw hexes sprinkled through templates. Check text contrast (4.5:1 body, 3:1 large).

### Imagery and motif

- **Motif**: a small custom graphic language drawn from the logo or the trade. Examples: route lines and ports (logistics), overlapping currency circles (exchange), dotted great-circle flight paths (travel), the brand frame repeated as concentric squares (Z Group), floorplan lines (real estate), stitch lines (fashion), steam or grain textures (food). Draw them as inline SVG with stroke animation potential.
- **Photography direction**: write what to shoot or request (their people, their branches, their product in use). Interim stock must be verified (`references/imagery.md`) and ideally unified by duotone or consistent crop.
- **Icons**: one family only (Font Awesome, Phosphor, Lucide or custom), at one stroke weight. Use icons to label, not to decorate empty space.

### Signature moment

Exactly one memorable interaction, placed where the concept is clearest. Draw it from the trade's own objects:

| Sector | Signature ideas |
|---|---|
| Exchange / remittance | A live rate board with flip digits; a transfer "travelling" between two cities on a line |
| Logistics | A route line drawing across a map as you scroll, with ports lighting up |
| Travel | A departure board that flips to the visitor's chosen city; a boarding pass that tears to reveal a destination |
| Restaurant / café | The menu as the hero: hover a dish name and its photo blooms; a steam/pour micro-animation |
| Clinic / health | A calm booking flow that is visible from the hero; doctor cards that open to availability |
| Real estate / architecture | A floorplan drawn in lines that fills into a photo |
| Law / consulting | A document that unfolds into the practice areas; a sealed-letter reveal for contact |
| Construction / industry | Blueprint lines wiping into the finished photo |
| Education | A timetable or path that fills as you scroll through programmes |
| Holding group | The group mark drawing itself, then dividing into the companies (Z Group) |

Everything else on the page stays calm so this moment lands.

### Motion personality

- **Crisp**: short durations (0.4–0.7s), power2/3 eases, small distances. Finance, law, clinics.
- **Fluid**: expo.out, 1–1.4s, line-by-line text reveals, smooth scroll. Corporate premium (Z Group).
- **Cinematic**: scrubbed scenes, parallax, pinned sequences. Travel, hospitality, real estate.
- **Playful**: springy overshoot, hover wobble, sticker-like elements. Food, kids, youth brands.
- **Restrained**: almost none; colour and type do the work. Heritage, luxury, minimal brands.

Choose 4–6 effects that serve the personality (see `references/motion.md`) and use them consistently. Uniform fade-up on every element is itself a tell.

## 3. Tells that make a site look templated or machine-made

Avoid these unless the direction gives a specific reason:

- Purple-to-blue gradients, glowing gradient blobs, glassmorphism on everything
- The default SaaS hero: centred headline, two buttons, a floating product screenshot
- The default "premium" hero of generated sites: a cream or beige canvas, a big headline at the reading start, and a card, panel or object on the other side
- A warm cream, sand or beige background chosen because it feels premium rather than because the client's material is paper
- Every dial turned up: full-screen saturated brand colour, viewport-wide headlines, two or three strong colours in one view (the restraint rule)
- A small label or dotted kicker line above every headline («صرافة وحوالات • منذ 1998»)
- Chips, pills and "DRAFT"/"new" badges sprinkled through the hero
- Flat vector illustrations of landscapes, food, people or body parts standing in for photographs
- Slogan headlines with a full stop on every section, rhetorical «من… إلى…» pairs, and headlines that are clever instead of clear
- Three identical icon cards as the main content, repeated section after section
- Emoji as icons; sparkle/AI icons; random 3D shapes
- Inter or Poppins (Latin) or Cairo/Tajawal (Arabic) as the only typeface, chosen by default
- Every element fading up the same way on scroll
- Generic stock heroes: handshakes, people pointing at laptops, globes with network lines
- Invented social proof: fake client logos, fake testimonials, round invented numbers ("+500 happy clients")
- Filler copy: «نقدم حلولًا متكاملة»، «رواد في مجالنا»، "Welcome to our website", "unlock", "elevate", "seamless", "cutting-edge", "solutions" with no noun
- Machine-translated Arabic or Chinese: write each language natively; mark anything that needs a native review
- RTL mistakes: arrows pointing the wrong way, numbers or Latin words breaking sentence order, letter-spaced Arabic
- Everything rounded-2xl with the same soft shadow; cards inside cards
- A "Lorem ipsum" or placeholder left anywhere, including alt text and meta descriptions

## 4. Divergence check

Before showing the direction to the user, fill the `Divergence` line of `docs/direction.md`:

1. The **hero family** must differ from the last three logged directions (and any designed earlier in this session).
2. The **canvas family** must differ from the last three.
3. Against **every** logged direction, at least three axes differ (archetype, hero, canvas, display typeface, signature moment, motion, colour strategy).

Divergence never justifies breaking the restraint rule. A quiet site that differs in photography, type and composition is the goal; a loud site that differs in colour is the failure.

If any check fails, change the direction, starting with the hero and the canvas: they are what a visitor sees first, and what makes two sites look like siblings in a screenshot.

Then do the squint test: picture the first screen of this direction next to the first screen of each logged site, shrunk to thumbnails. If the two thumbnails have the same light/dark balance and the same block layout, they are siblings. Change one of them.

Sector similarity is not an excuse: two exchange houses still deserve different sites. Different audiences, cities, histories and logos always offer a different concept.

## 5. Two worked examples

**A family-run Yemeni bakery chain with three branches.** They make bread and sweets daily; customers hold a warm paper bag; visitors need appetite and the nearest branch. Concept: "Baked this morning, five minutes from you." Archetype: catalogue grid (products) + map-led branch finder. Hero: `photo-grid`, the day's breads photographed on the counter in three frames, the headline «مخبوز اليوم، في ثلاثة فروع بصنعاء» beside them. Canvas: `light-neutral` white; the logo's orange appears only on prices and the "open now" mark, and once as the branch-finder band. Type: Reem Kufi display + IBM Plex Sans Arabic text, Bricolage Grotesque for English. Motif: wheat stalk lines and the paper-bag fold. Signature: hovering a product shows it fresh out of the oven (photo + steam micro-animation); on phones, a "nearest open branch" card in the hero. Motion: playful, springy. Avoid: dark luxe, editorial serif, stacked chapters.

**A boutique law firm in Riyadh.** Clients hold contracts; they need trust and discretion. Concept: "Every case, in writing." Archetype: editorial magazine. Hero: `type-led`, one measured sentence and the firm's name, nothing else. Canvas: `dark-neutral`, a green-black with off-white type; inner pages switch to white like a printed brief. Type: Thmanyah Serif Display + Thmanyah Sans, Newsreader + Hanken Grotesk for English. Colour: paper and ink, one brass accent. Motif: ruled lines and margin numbers like a legal document. Signature: practice areas presented as a document that unfolds section by section. Motion: crisp and minimal. Avoid: photos of gavels and handshakes, gradients, playful motion.
