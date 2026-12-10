// Finds elements wider than a phone viewport (horizontal scroll bugs).
//   node overflow.mjs <baseUrl> <path...>        e.g. node overflow.mjs http://localhost:8000 /ar /en /zh
// Env: WIDTH (default 375), CHROME. Ignores decorative layers (marquees, parallax art, split-text masks).
// Exits 1 when any page overflows.
import { chromium } from 'playwright-core';
import { existsSync } from 'node:fs';

const [base, ...paths] = process.argv.slice(2);
const width = +(process.env.WIDTH || 375);
const chrome = process.env.CHROME || [
    'C:/Program Files/Google/Chrome/Application/chrome.exe',
    'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/usr/bin/google-chrome',
].find((p) => existsSync(p));

const browser = await chromium.launch({ executablePath: chrome });
const ctx = await browser.newContext({ viewport: { width, height: 812 }, isMobile: true, hasTouch: true, reducedMotion: 'reduce' });
let failed = false;

for (const p of paths) {
    const page = await ctx.newPage();
    await page.goto(base + p, { waitUntil: 'networkidle' });
    const result = await page.evaluate((width) => {
        const ignore = '.marquee,[data-parallax],.motif,.split-line-mask,[aria-hidden="true"]';
        const offenders = [...document.querySelectorAll('body *')]
            .filter((e) => {
                const r = e.getBoundingClientRect();
                return r.width && (r.right > width + 1 || r.left < -1) && !e.closest(ignore);
            })
            .slice(0, 6)
            .map((e) => `${e.tagName.toLowerCase()}.${String(e.className.baseVal ?? e.className).trim().split(/\s+/).slice(0, 4).join('.')}`);
        return { scrollWidth: document.documentElement.scrollWidth, offenders };
    }, width);
    const bad = result.scrollWidth > width || result.offenders.length;
    failed ||= bad;
    console.log(`${bad ? 'OVERFLOW' : 'ok      '} ${p}  scrollWidth=${result.scrollWidth}${bad ? '  ' + result.offenders.join('  ') : ''}`);
    await page.close();
}

await browser.close();
process.exit(failed ? 1 : 0);
