// Screenshots with the locally installed Chrome (needs `npm install playwright-core` in the folder you run from).
//   node shot.mjs <outDir> <width> <height> <full|motion> <path...>
//   full   = reduced motion, lazy images loaded, full-page PNG per path
//   motion = animations on; captures the viewport at each scroll offset in STOPS (default "0")
// Env: BASE_URL (default http://localhost:8000), STOPS ("0,900,1800"), CHROME (path to chrome/msedge),
//      RESOLVE ("host ip" to map a hostname to an IP when local DNS lags).
// On Git Bash for Windows prefix with MSYS_NO_PATHCONV=1 so "/ar" is not rewritten into a path.
import { chromium } from 'playwright-core';
import { existsSync, mkdirSync } from 'node:fs';

const [outDir, w, h, mode, ...paths] = process.argv.slice(2);
if (!outDir || !w || !h || !paths.length) {
    console.error('usage: node shot.mjs <outDir> <width> <height> <full|motion> <path...>');
    process.exit(2);
}
mkdirSync(outDir, { recursive: true });

const base = process.env.BASE_URL || 'http://localhost:8000';
const stops = (process.env.STOPS || '0').split(',').map(Number);
const chrome = process.env.CHROME || [
    'C:/Program Files/Google/Chrome/Application/chrome.exe',
    'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/usr/bin/google-chrome',
].find((p) => existsSync(p));

const args = process.env.RESOLVE ? [`--host-resolver-rules=MAP ${process.env.RESOLVE}`] : [];
const browser = await chromium.launch({ executablePath: chrome, args });
const phone = +w < 768;
const ctx = await browser.newContext({
    viewport: { width: +w, height: +h },
    deviceScaleFactor: phone ? 2 : 1,
    reducedMotion: mode === 'full' ? 'reduce' : 'no-preference',
    isMobile: phone,
    hasTouch: phone,
});

for (const p of paths) {
    const page = await ctx.newPage();
    const errors = [];
    page.on('console', (m) => m.type() === 'error' && errors.push(m.text()));
    await page.goto(base + p, { waitUntil: 'networkidle' });
    const name = p.replace(/\W+/g, '_').replace(/^_|_$/g, '') || 'root';

    if (mode === 'full') {
        // Scroll through once so lazy images load, then capture from the top.
        await page.evaluate(async () => {
            for (let y = 0; y < document.body.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 60)); }
            window.scrollTo(0, 0);
        });
        await page.waitForTimeout(800);
        await page.screenshot({ path: `${outDir}/${name}-${w}.png`, fullPage: true });
    } else {
        await page.waitForTimeout(2500);
        for (const y of stops) {
            await page.evaluate((y) => window.scrollTo(0, y), y);
            await page.waitForTimeout(1800);
            await page.screenshot({ path: `${outDir}/${name}-${w}-y${y}.png` });
        }
    }
    console.log(`${p}: ok${errors.length ? ` (console errors: ${errors.length})` : ''}`);
    await page.close();
}

await browser.close();
