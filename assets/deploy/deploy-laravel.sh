#!/usr/bin/env bash
# Deploy a commit of github.com/OWNER/REPO to /var/www/CLIENT.
# Installed on the server as /usr/local/bin/CLIENT-deploy (root). Called by:
#   - GitHub Actions over SSH with a key locked to this script: the commit SHA arrives in
#     SSH_ORIGINAL_COMMAND and the built front-end (public/build as a .tar.gz) on stdin;
#   - a person on the server:  CLIENT-deploy            (latest main, keeps the current front-end build)
#                              CLIENT-deploy <sha>      (a specific commit, e.g. to roll back)
# Only tracked files change: .env, vendor/, public/build, database/*.sqlite and the uploads in
# storage/ are git-ignored and left alone, so content edited in the dashboard survives every deploy.
set -euo pipefail

APP=/var/www/CLIENT
HOST=CLIENT.eshaibani.com
export GIT_SSH_COMMAND="ssh -i /root/.ssh/CLIENT_deploy_key -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"
export COMPOSER_ALLOW_SUPERUSER=1 COMPOSER_NO_INTERACTION=1
git() { command git -C "$APP" -c safe.directory="$APP" "$@"; }
artisan() { php "$APP/artisan" "$@"; }

REF="${SSH_ORIGINAL_COMMAND:-${1:-origin/main}}"
[[ "$REF" =~ ^([0-9a-f]{7,40}|origin/main)$ ]] || { echo "refusing ref '$REF' (want a commit SHA or origin/main)" >&2; exit 2; }

exec 9>/run/lock/CLIENT-deploy.lock
flock -w 300 9 || { echo "another deploy is still running" >&2; exit 3; }

# A new front-end build from CI arrives on stdin; unpack it now, swap it in after the code.
BUILD_NEW=""
if [ ! -t 0 ]; then
  BUILD_NEW=$(mktemp -d /var/tmp/CLIENT-build.XXXXXX)
  tar -xzf - -C "$BUILD_NEW"
  [ -f "$BUILD_NEW/manifest.json" ] || { rm -rf "$BUILD_NEW"; echo "no manifest.json in the uploaded build" >&2; exit 4; }
fi

healthy() {
  for _ in 1 2 3 4 5 6 7 8 9 10; do
    code=$(curl -s -o /dev/null -w '%{http_code}' --resolve "$HOST:443:127.0.0.1" "https://$HOST/ar" || true)
    [ "$code" = 200 ] && return 0
    sleep 1
  done
  return 1
}
activate() {
  cd "$APP"
  composer install --no-dev --optimize-autoloader --no-progress --quiet
  artisan migrate --force
  artisan filament:assets >/dev/null
  artisan optimize >/dev/null
  artisan filament:optimize >/dev/null
  artisan responsecache:clear >/dev/null
  # PHP runs as www-data: it writes only to storage, the cache and the SQLite folder, and reads .env.
  chown -R www-data:www-data storage bootstrap/cache database
  chown root:www-data .env && chmod 640 .env
  systemctl reload php8.4-fpm
}
use_build() { # $1: directory that becomes public/build; the live one is kept as build.prev
  rm -rf "$APP/public/build.prev"
  if [ -d "$APP/public/build" ]; then mv "$APP/public/build" "$APP/public/build.prev"; fi
  mv "$1" "$APP/public/build" && chmod 755 "$APP/public/build"
}

git fetch --quiet origin main
PREV=$(git rev-parse HEAD)
git reset --hard --quiet "$REF"
NEW=$(git rev-parse HEAD)
echo "deploying ${NEW:0:7} (was ${PREV:0:7})"
if [ -n "$BUILD_NEW" ]; then use_build "$BUILD_NEW"; fi
activate

if healthy; then
  echo "ok: ${NEW:0:7} is live on https://$HOST"
else
  echo "health check failed: rolling back to ${PREV:0:7}" >&2
  tail -n 20 "$APP"/storage/logs/laravel-*.log >&2 2>/dev/null || true
  git reset --hard --quiet "$PREV"
  if [ -n "$BUILD_NEW" ] && [ -d "$APP/public/build.prev" ]; then
    rm -rf "$APP/public/build" && mv "$APP/public/build.prev" "$APP/public/build"
  fi
  activate
  healthy && echo "rolled back to ${PREV:0:7}" >&2
  exit 1
fi
