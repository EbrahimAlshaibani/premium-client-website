# Motion (GSAP)

GSAP 3 with ScrollTrigger and SplitText (free for commercial use since 2025) plus Lenis for smooth scrolling. Motion is a layer on a page that already works: content must be readable, and every link usable, with JavaScript off or motion reduced.

## Contents
1. Loading strategy
2. Effect library (pick 4–6 per site)
3. Arabic, Chinese and RTL rules
4. Checking motion

## 1. Loading strategy

- An inline script in `<head>` adds `html.motion` only when `prefers-reduced-motion` is not set, plus a 4-second fallback that removes the class if the motion bundle never arrives.
- CSS hides only what will animate, and only under `html.motion` (`html.motion [data-reveal]{opacity:0}`).
- The core script dynamically imports the motion module (`import('./motion/index.js')`) so GSAP never blocks first paint. The module sets a ready flag, waits for `document.fonts.ready` (line splitting must measure final fonts), then starts each effect and calls `ScrollTrigger.refresh()`.
- One module per effect (`hero.js`, `reveals.js`, `counters.js`…) so a site only ships what its direction uses.
- Lenis: `lenis.on('scroll', ScrollTrigger.update)`, `gsap.ticker.add(t => lenis.raf(t * 1000))`, `gsap.ticker.lagSmoothing(0)`; stop it while the mobile menu is open.

## 2. Effect library

Choose by the direction's motion personality. Use each one with the same timing everywhere it appears.

| Effect | How | Suits |
|---|---|---|
| Line rise | `SplitText.create(el, { type: 'lines', mask: 'lines', autoSplit: true, onSplit: s => gsap.from(s.lines, { yPercent: 110, stagger: .09, ease: 'expo.out' }) })` | Headlines, fluid/cinematic |
| Word scrub | split words (chars for Chinese), `opacity .14 → 1` scrubbed between `top 80%` and `bottom 45%` | One large statement paragraph |
| Batch fade-up | `ScrollTrigger.batch('[data-reveal]', { onEnter: els => gsap.fromTo(els, {y:36, opacity:0}, {y:0, opacity:1, stagger:.08}) })` | Blocks and cards (use sparingly) |
| Stroke draw | set `strokeDasharray`/`offset` to `getTotalLength()`, animate offset to 0; fade dotted strokes instead of drawing them | Logos redrawn as SVG, motifs, routes |
| Stacked chapters | CSS `position: sticky`; previous card scales to ~.93 with a light veil while the next one arrives (scrub) | Multi-unit groups |
| Pinned horizontal | pin the section, translate the track by its overflow (flip the sign in RTL), `invalidateOnRefresh` | Timelines, routes |
| Clip reveal | `clipPath: inset(12% 8% round r) → inset(0)` scrubbed | Photos, plates |
| Parallax | inner element `yPercent -6 → 6` scrubbed, oversized by ~16% | Photos behind text |
| Counter | tween an object's value, write `Intl.NumberFormat` output | Real statistics only |
| Magnetic | `gsap.quickTo` x/y toward the pointer, only on `(hover: hover) and (pointer: fine)` | One or two primary CTAs |
| Marquee | pure CSS keyframes, two copies of the track, pause on hover | Partners, destinations |
| Flip board | per-character flip of a word or number (CSS 3D or GSAP) | Rates, departures (signature) |

## 3. Arabic, Chinese and RTL rules

- **Never split Arabic into characters.** Letters join; splitting breaks shaping. Lines or words only.
- Chinese has no spaces: split by characters for word-scrub effects.
- In RTL, horizontal travel flips: pinned horizontal tracks move by `+distance`, marquees run in reverse, "next" arrows point left (`scaleX(-1)` on directional icons only).
- Keep `dir="ltr"` islands (`<bdi>`) for phone numbers, prices, versions and Latin brand names inside Arabic text.

## 4. Checking motion

- A hidden or background browser tab does not run `requestAnimationFrame`: animations look "stuck" there. Verify with Playwright and the local Chrome, or bring the pane to front, before assuming a bug.
- Capture layout screenshots with reduced motion (everything visible), then a few viewport shots with motion on after waiting ~3 s.
- Test reduced motion explicitly: the page must look complete and nothing may stay hidden.
