# Laravel stack

Proven on Z Group (Laravel 13, PHP 8.4, Filament 5, Tailwind 4, Vite 8). Confirm installed versions with `composer show --direct` and `package.json` before relying on an API: major versions move fast and Filament 4→5 changed namespaces (Schemas instead of Forms layouts).

## Contents
1. Packages
2. Architecture
3. Dashboard (Filament)
4. Performance
5. Traps already hit (read before coding)

## 1. Packages

```bash
composer create-project laravel/laravel .
composer require filament/filament spatie/laravel-translatable spatie/laravel-responsecache intervention/image owenvoke/blade-fontawesome
php artisan filament:install --panels
npm install gsap lenis
```

On Windows without PHP: `winget install PHP.PHP.8.4`, then write a `php.ini` from `php.ini-development` enabling curl, fileinfo, gd, intl, mbstring, openssl, pdo_sqlite, sqlite3, zip, exif, sodium; download `composer.phar` next to it. Do not add packages beyond these without the user's approval.

## 2. Architecture

- **Locales:** `config/site.php` lists locales with name, short label, dir, hreflang, og locale. Routes live in `Route::prefix('{locale}')->where(...)` with a `SetLocale` middleware that sets the app locale, calls `URL::defaults(['locale' => …])` and forgets the `locale` parameter so controllers receive only models. `/` redirects by `Accept-Language`. A `Locales::url($code)` helper rebuilds the current route in another language (language switcher, hreflang).
- **Content:** every visible text is a JSON column handled by `spatie/laravel-translatable` (`$translatable = [...]`). Group-wide copy lives in a key/value `settings` table (`Setting::get()`, `Setting::t()` for translated values, cached forever, flushed on save).
- **Sort + flush traits:** a `Sortable` trait (`scopeOrdered`) and a `FlushesSiteCache` trait whose `saved`/`deleted` hooks clear the settings cache and `ResponseCache::clear()`.
- **Views:** one Blade layout (SEO meta, hreflang, canonical, OG, JSON-LD stack, an inline script that adds `html.motion` unless reduced motion), partials per section, small components (`<x-glyph>` icons, `<x-img>` responsive image, the brand mark as SVG).
- **Design tokens:** Tailwind v4 `@theme` in `resources/css/app.css` (colours with roles, fonts), type scale classes (`.t-display`, `.t-h1`…), with `:lang(ar)` / `:lang(zh)` overrides that remove tracking and raise line-height. Logical utilities only (`ms-`, `pe-`, `start-`, `border-s`) so RTL comes for free.
- **Fonts:** self-host through Laravel's Vite font plugin: `import { google } from 'laravel-vite-plugin/fonts'`, `google('IBM Plex Sans Arabic', { alias, weights, subsets: ['arabic','latin'], preload: [...] })`, then `@fonts([...aliases])` in the layout, choosing aliases per locale so Arabic pages do not load the Latin family twice.
- **Images:** an `Images::responsive($path)` service that builds 480/960/1600 WebP variants with Intervention on first use into `storage/app/public/_v/{w}/`, cached by path + mtime, and returns `src`, `srcset`, `width`, `height`. Uploads and seeded logos live on the `public` disk (seeders copy them from `database/seeders/<folder>/` because `storage/app/public` is git-ignored).
- **Contact:** POST outside the response cache, honeypot field, `RateLimiter::for('contact')` (3/min, 20/day), message stored with locale and company; a dashboard inbox with an unread badge.
- **SEO:** a sitemap controller listing every page × locale with `xhtml:link` alternates; Organization JSON-LD on the home page.

## 3. Dashboard (Filament)

- **Translation tabs instead of a locale switcher:** fields named `"title.$locale"` inside a `Tabs` component (one tab per locale, with `dir`/`lang` attributes), so editors see all languages at once. Fill edit forms with `$record->getTranslations($attr)` in `mutateFormDataBeforeFill` (a `FillsTranslations` trait) and in modal edit actions via `EditAction::make()->mutateRecordDataUsing(...)`. Saving the `{ar, en, zh}` array works natively with HasTranslations.
- **Site settings page:** a custom Page with `public ?array $data`, `form()` with `statePath('data')`, fill from `Setting::cached()`, `save()` → `Setting::putMany()`. Outer tabs by page (Home, About, Contact & careers, Identity & SEO, Social), inner translation tabs.
- **Relation managers** for a parent's children (services, highlights, branches), with `reorderable('sort')`.
- **Icon picker:** a `Select` with `allowHtml()` whose labels embed `svg($icon)` previews.
- **Dashboard language:** a persistent `SetAdminLocale` middleware reading the session; user-menu actions switch Arabic/English.
- **Brand:** `brandLogo(fn () => view('filament.brand'))` with **inline styles** (see traps), panel `colors(['primary' => Color::hex(...)])`, an Arabic-capable `font()`.
- **Tests:** a feature test that GETs every dashboard page, plus Livewire tests that `fillForm(['name.ar' => …])->call('save')` and assert `getTranslations()`.

## 4. Performance

- `spatie/laravel-responsecache` on all public GET routes (not on pages with per-visitor state like the contact form). Saving anything flushes it.
- Core JS tiny (header, menu, disclosures); GSAP + Lenis in a dynamically imported chunk loaded only when `html.motion` is set.
- SQLite with `journal_mode=wal`, `synchronous=normal`, `busy_timeout=5000` in `config/database.php`.
- Production: `APP_DEBUG=false`, `php artisan optimize`, `filament:optimize`, OPcache, gzip/Brotli and long cache headers for `/build/`.

## 5. Traps already hit

1. **`<x-icon>` is taken.** Filament ships blade-icons, which owns `<x-icon>`. Name your icon component something else (`<x-glyph>`).
2. **Never mark the whole panel middleware list persistent.** `->middleware([...], isPersistent: true)` re-runs `StartSession`/`AuthenticateSession` on Livewire updates and logs the user out right after login. Mark only your own locale middleware persistent in a second `->middleware([...], isPersistent: true)` call.
3. **Filament's CSS does not contain your Tailwind classes or CSS variables.** Anything rendered inside the panel (brand logo, custom views) needs inline styles and hex fallbacks (`stroke="var(--color-navy, #24477f)"`).
4. **Response cache ignores the scheme.** A page first cached over HTTP is served over HTTPS with `http://` links. In `AppServiceProvider`: `if (str_starts_with(config('app.url'), 'https://')) URL::forceScheme('https');`, and clear the cache after deploy.
5. **Response cache + forms:** pages that show validation errors or flash messages must not be cached.
6. **`@section('title', $value)` is already escaped.** Decode it in the layout before echoing with `{{ }}`, or titles show `&amp;`.
7. **Lazy loading is disabled in dev** (`Model::preventLazyLoading`): eager-load relations used in partials (`with('company')`) or pages crash locally.
8. **Dynamic Tailwind classes** (`lg:grid-cols-{{ $n }}`) are not generated. Use fixed classes or conditional `@class`.
9. **Unlayered CSS beats Tailwind utilities.** Component CSS written outside `@layer` cannot be overridden by arbitrary utilities; use inline `style` or put the component in `@layer components`.
10. **Buttons with `white-space: nowrap`** and long labels overflow on phones. Let `.btn` wrap, use `min-height`, and give grids `grid-cols-1` (minmax(0,1fr)) on mobile.
11. **Route keys:** models with `getRouteKeyName() = 'slug'` use the slug in Filament URLs too (tests must use it).
12. **`.gitignore` excludes `public/css|js|fonts/filament`:** run `php artisan filament:assets` on deploy.
13. **WAL checkpoint before copying SQLite:** `PRAGMA wal_checkpoint(TRUNCATE)` before packaging the database for upload.
