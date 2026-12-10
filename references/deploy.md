# Deploy and CI/CD

The user's own server hosts many client sites (DigitalOcean Ubuntu, nginx, certbot, previews on `<client>.eshaibani.com`). It is shared production: **inspect first, change only what this site needs, and confirm with the user before installing system packages, editing another site's config or adding SSH keys.** Connect with `ssh -i ~/.ssh/<deploy_key> root@<server-ip>` (the real values are in `references/deploy.local.md` when it exists) and reuse connections: many quick SSH connections in a row get rate limited (time-outs for a minute).

## Contents
1. Before touching the server
2. Laravel on the server
3. Django on the server
4. Subdomain, nginx and SSL
5. CI/CD from a private GitHub repo
6. After deploy

## 1. Before touching the server

Read-only checks: OS, free disk (`df -h /`) and RAM, installed runtimes (`php -v`, `python3`, `node`), `ls /etc/nginx/sites-enabled`, existing `/var/www/*`, `ls /etc/letsencrypt/live`, and DNS for the planned host (`https://dns.google/resolve?name=<host>&type=A`; there is no wildcard record, so the user adds an A record per subdomain). Put the app in `/var/www/<client>`, never inside another project's folder.

## 2. Laravel on the server

- PHP from `ppa:ondrej/php` (Ubuntu 22.04 ships 8.1): `php8.4-fpm php8.4-cli` + sqlite3, mbstring, xml, curl, zip, gd, intl, bcmath, `unzip`; Composer to `/usr/local/bin/composer`.
- FPM pool `pm = ondemand`, `pm.max_children = 6`, `pm.process_idle_timeout = 20s` (RAM is tight); php.ini upload/post sizes and `memory_limit = 256M`.
- First install: upload a tarball (code + seeded `database/database.sqlite` after a WAL checkpoint + `storage/app/public` + built `public/build`), delete copied `bootstrap/cache/*.php` (they reference dev packages), write a production `.env` (`APP_ENV=production`, `APP_DEBUG=false`, `APP_URL=https://<host>`, `LOG_STACK=daily`, `SESSION_SECURE_COOKIE=true`, response cache on), `composer install --no-dev --optimize-autoloader`, `key:generate`, `migrate --force`, `storage:link`, `optimize`, `filament:optimize`; `chown -R www-data storage bootstrap/cache database`.
- nginx site: `root /var/www/<client>/public`, `try_files $uri $uri/ /index.php?$query_string`, PHP to `unix:/run/php/php8.4-fpm.sock`, long cache for `/build/`, 30 days for `/storage/`, deny dotfiles. Template: `assets/deploy/nginx-laravel.conf`.

## 3. Django on the server

As axover: a service user, `.venv` (uv), gunicorn as a systemd service on a unix socket, nginx `proxy_pass` with `X-Forwarded-Proto`, `/static/` and `/media/` aliases, `.env` read by the service, `migrate` and `collectstatic` on deploy.

## 4. Subdomain, nginx and SSL

1. User adds the A record `<client>` → server IP; verify it resolves.
2. Write `/etc/nginx/sites-available/<host>`, symlink it into `sites-enabled`, `nginx -t`, then `systemctl reload nginx` only if the test passes.
3. Check over HTTP with `curl --resolve <host>:80:<ip>` (local DNS may lag).
4. `certbot --nginx -d <host> --non-interactive --redirect`.
5. Verify every page over HTTPS, that no links use `http://`, and that HTTP redirects.

## 5. CI/CD from a private GitHub repo

The pattern (proven on axover and zgroup):

- **Server pulls with a read-only deploy key**: `ssh-keygen -t ed25519 -f /root/.ssh/<client>_deploy_key`, its public half added to the repo as a deploy key without write access.
- **GitHub Actions connects with its own key, locked to one script**: in `/root/.ssh/authorized_keys`, `command="/usr/local/bin/<client>-deploy",restrict ssh-ed25519 … github-actions-<client>-deploy`. The commit SHA arrives in `SSH_ORIGINAL_COMMAND`; anything else is refused. Prove it by trying `whoami` with that key.
- **The deploy script** (`assets/deploy/deploy-laravel.sh` or `deploy-django.sh`): validates the ref, takes a lock, `git fetch` + `reset --hard <sha>` (only tracked files change; `.env`, database, uploads, vendor and builds are ignored and survive), installs dependencies, migrates, rebuilds caches, reloads the app server, runs a health check and **rolls back to the previous commit if it fails**.
- **Front-end assets** are built in CI (the server may have no Node) and sent on the same SSH connection: `tar -czf - -C build . | ssh … "$GITHUB_SHA"`; the script unpacks stdin into the build folder, keeping the previous build for rollback.
- **Workflow** (`assets/deploy/ci-laravel.yml` / `ci-django.yml`): test job (dependencies, build, tests, upload the build artifact on main) → deploy job (download artifact, SSH, smoke test the live URLs) with `concurrency: production`.
- **Secrets:** `DEPLOY_SSH_KEY` (the Actions private key), `DEPLOY_KNOWN_HOSTS` (`ssh-keyscan` of the server), `DEPLOY_HOST`. Set them with `gh secret set NAME --repo owner/repo < file` so values never print, then delete the local private key copy.
- **First connection of an existing folder to the repo:** push first; while CI runs its tests, on the server `git init`, add the SSH remote, `fetch`, `reset --hard origin/main`, set `core.sshCommand` to the deploy key. Ignored files stay untouched.
- `gh` must be logged in by the user (`gh auth login --web`); never read stored git credentials to log it in.

## 6. After deploy

- Clear the page cache after the first HTTPS request (see the scheme trap in `laravel.md`).
- Screenshot the live site with the local Chrome using `--host-resolver-rules=MAP <host> <ip>` if local DNS lags, and collect console errors.
- Tell the user: the URL, what was installed on the server, that dashboard edits now live on the server (never re-upload the local database over them), and how to deploy next time.
