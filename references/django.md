# Django stack

Follows the user's existing Django projects (axover: Django 6.1, django-unfold, WhiteNoise, Pillow, gunicorn, SQLite). Confirm versions with `pip show` before relying on an API, and check the Unfold and Django docs for anything version-specific.

## Contents
1. Packages
2. Architecture
3. Dashboard (Unfold admin)
4. Performance
5. Traps

## 1. Packages

```
Django
django-unfold
whitenoise
pillow
gunicorn
```

Keep dependencies this small unless the user approves more. Use `uv` or a `.venv` with `requirements.txt` pinned to exact versions.

## 2. Architecture

- **Project layout:** `config/` (settings, urls, `unfold.py` for admin branding/navigation), one app per domain area (`core`, plus e.g. `companies`, `catalog`, `branches`, `leads`), `templates/`, `static/`, `locale/`.
- **Locales:** `LANGUAGE_CODE`, `LANGUAGES`, `LOCALE_PATHS`, `LocaleMiddleware`, and `i18n_patterns(...)` for public URLs; `set_language` view for the switcher; `{% get_current_language_bidi %}` drives `dir` on `<html>`. UI strings via `{% translate %}` and `.po` files (`makemessages -l ar -l en`, `compilemessages`).
- **Translated content (the user's convention):** each translatable field is stored per language, `name_ar`, `name_en` (add `_zh` etc. as needed), and exposed through a small helper:

  ```python
  def translated(field):
      def getter(self):
          lang = (get_language() or 'ar')[:2]
          value = getattr(self, f'{field}_{lang}', '')
          if value:
              return value
          return next((getattr(self, f'{field}_{l}', '') for l, _ in settings.LANGUAGES if getattr(self, f'{field}_{l}', '')), '')
      getter.__name__ = field
      return property(getter)

  class Service(Ordered):
      name_ar = models.CharField('الاسم (عربي)', max_length=150)
      name_en = models.CharField('الاسم (إنجليزي)', max_length=150, blank=True)
      name = translated('name')
  ```

  Abstract `Ordered` (`order` field + Meta ordering) and `Timestamped` bases, as in axover's `core/i18n.py`.
- **Site settings:** a singleton model (or key/value model) for page copy, contacts, socials and SEO, cached and invalidated on `post_save`.
- **Views/templates:** function views per page, a base template with SEO meta, hreflang alternates (loop over `LANGUAGES` with `translate_url`), canonical, OG and JSON-LD blocks; includes per section; template tags for responsive images and icons.
- **Images:** generate WebP variants with Pillow on upload (in `save()` or a signal) into `media/_v/<width>/`, with a template tag returning `src`/`srcset`/`width`/`height`.
- **Static & fonts:** WhiteNoise with `CompressedManifestStaticFilesStorage` in production; self-hosted woff2 fonts in `static/fonts/` with `@font-face` and `font-display: swap`; front-end built with Vite or a simple esbuild step into `static/`.
- **Contact:** a form view with a honeypot, a rate limit (cache-based counter per IP), messages stored in a `leads` app and shown in the admin with read/unread.
- **Sitemap:** `django.contrib.sitemaps` with `i18n = True` and `alternates = True`.

## 3. Dashboard (Unfold admin)

- Configure branding, colours, sidebar navigation and dashboard in `config/unfold.py` (`UNFOLD = {...}`), imported at the end of settings; admin language Arabic with RTL.
- Group the per-language fields side by side or in fieldsets/tabs per language so editors see every language of a record together.
- Use inlines for children (services, branches, photos), `list_editable` order fields or a sortable inline, image previews in list displays.
- A settings singleton admin that redirects the changelist to the single object.
- Feature tests: every admin changelist and change form returns 200 for a staff user; saving a translated field persists all languages.

## 4. Performance

- Per-view caching (`cache_page` on public views, varied by language through the URL prefix) or a template-fragment cache, invalidated on model save. Do not cache views that render form errors.
- Production settings: `DEBUG=False`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `SECURE_PROXY_SSL_HEADER` (behind nginx), secure cookies; run `manage.py check --deploy`.
- SQLite in WAL mode for small sites (`init_command` or a connection signal executing `PRAGMA journal_mode=wal`).
- gunicorn behind nginx on a unix socket; static via WhiteNoise or nginx `alias`.

## 5. Traps

1. **`dir` and fonts:** set `dir` from `get_current_language_bidi`; Arabic needs its own font stack and no letter-spacing, like any stack.
2. **`i18n_patterns` and the cache:** cache keys must include the language. URL-prefixed languages already do; cookie-based switching does not.
3. **Scheme behind a proxy:** without `SECURE_PROXY_SSL_HEADER` (and nginx sending `X-Forwarded-Proto`), Django builds `http://` URLs and CSRF fails on HTTPS.
4. **`collectstatic` on every deploy**, or the manifest storage raises on missing hashed files.
5. **Media is not static:** uploaded files under `MEDIA_ROOT` are served by nginx `alias`, never committed, and survive deploys.
6. **`makemigrations --check`** in CI catches model changes that were not migrated.
