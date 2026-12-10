#!/usr/bin/env bash
# Deploy a commit of github.com/OWNER/REPO to /var/www/CLIENT (Django + gunicorn).
# Installed on the server as /usr/local/bin/CLIENT-deploy (root). Called by:
#   - GitHub Actions over SSH with a key locked to this script: the commit SHA arrives in SSH_ORIGINAL_COMMAND;
#   - a person on the server:  CLIENT-deploy            (latest main)
#                              CLIENT-deploy <sha>      (a specific commit, e.g. to roll back)
# Only tracked files change: db.sqlite3, media/, .env, .venv and staticfiles are git-ignored and left alone.
# Pattern taken from the user's axover deploy. Replace CLIENT, the service user and the socket path.
set -euo pipefail

APP=/var/www/CLIENT
HOST=CLIENT.eshaibani.com
SERVICE=CLIENT                     # systemd unit running gunicorn
APP_USER=CLIENT                    # service user that owns the app
SOCKET=/run/CLIENT/CLIENT.sock
UV=/root/.local/bin/uv
export UV_PYTHON_INSTALL_DIR=/opt/uv-python
export GIT_SSH_COMMAND="ssh -i /root/.ssh/CLIENT_deploy_key -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"
git() { command git -C "$APP" -c safe.directory="$APP" "$@"; }

REF="${SSH_ORIGINAL_COMMAND:-${1:-origin/main}}"
[[ "$REF" =~ ^([0-9a-f]{7,40}|origin/main)$ ]] || { echo "refusing ref '$REF' (want a commit SHA or origin/main)" >&2; exit 2; }

exec 9>/run/lock/CLIENT-deploy.lock
flock -w 300 9 || { echo "another deploy is still running" >&2; exit 3; }

manage() { sudo -u "$APP_USER" env $(grep -v '^#' "$APP/.env" | xargs) "$APP/.venv/bin/python" "$APP/manage.py" "$@"; }
healthy() {
  for _ in 1 2 3 4 5 6 7 8 9 10; do
    code=$(curl -s -o /dev/null -w '%{http_code}' --unix-socket "$SOCKET" \
      -H "Host: $HOST" -H 'X-Forwarded-Proto: https' "http://$HOST/" || true)
    [ "$code" = 200 ] && return 0
    sleep 1
  done
  return 1
}
activate() {
  # Owned by the service user, readable by nginx (www-data), writable by nobody else on this shared server
  chown -R "$APP_USER":www-data "$APP" && chown root:root "$APP/.env" && chmod 600 "$APP/.env"
  find "$APP" \( -path "$APP/.venv" -o -path "$APP/.git" \) -prune -o \
    \( -type d -exec chmod 750 {} + \) -o \( -type f ! -name .env -exec chmod 640 {} + \)
  $UV pip install --python "$APP/.venv/bin/python" -r "$APP/requirements.txt" --quiet
  manage migrate --noinput
  manage collectstatic --noinput | tail -1
  systemctl restart "$SERVICE"
}

git fetch --quiet origin main
PREV=$(git rev-parse HEAD)
git reset --hard --quiet "$REF"
NEW=$(git rev-parse HEAD)
echo "deploying ${NEW:0:7} (was ${PREV:0:7})"
activate

if healthy; then
  echo "ok: ${NEW:0:7} is live on https://$HOST"
else
  echo "health check failed: rolling the code back to ${PREV:0:7}" >&2
  journalctl -u "$SERVICE" -n 20 --no-pager >&2 || true
  git reset --hard --quiet "$PREV"
  activate
  healthy && echo "rolled back to ${PREV:0:7}" >&2
  exit 1
fi
