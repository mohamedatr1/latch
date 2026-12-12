#!/usr/bin/env bash
# Latch Linux installer (Debian/Ubuntu-style, systemd).
# Usage (from the repository root, as root or with sudo):
#   sudo bash deploy/install.sh
# Environment overrides: APP_DIR (default /opt/latch), SERVICE_USER (default latch)
set -euo pipefail

APP_DIR="${APP_DIR:-/opt/latch}"
SERVICE_USER="${SERVICE_USER:-latch}"
SRC_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if [[ "$(id -u)" -ne 0 ]]; then
  echo "Please run with sudo/root." >&2
  exit 1
fi

command -v python3.12 >/dev/null 2>&1 || command -v python3 >/dev/null 2>&1 || {
  echo "Python 3.11+ is required but was not found." >&2
  exit 1
}
PYTHON_BIN="$(command -v python3.12 || command -v python3)"

if ! id -u "${SERVICE_USER}" >/dev/null 2>&1; then
  useradd --system --create-home --home-dir "${APP_DIR}" --shell /usr/sbin/nologin "${SERVICE_USER}"
fi

mkdir -p "${APP_DIR}"
cp -a "${SRC_DIR}/src" "${SRC_DIR}/alembic" "${SRC_DIR}/alembic.ini" \
      "${SRC_DIR}/pyproject.toml" "${SRC_DIR}/README.md" "${APP_DIR}/" 2>/dev/null || true
cp -a "${SRC_DIR}"/*.md "${APP_DIR}/" 2>/dev/null || true

if [[ ! -d "${APP_DIR}/.venv" ]]; then
  "${PYTHON_BIN}" -m venv "${APP_DIR}/.venv"
fi
"${APP_DIR}/.venv/bin/pip" install --upgrade pip
"${APP_DIR}/.venv/bin/pip" install "${APP_DIR}"

if [[ ! -f "${APP_DIR}/.env" ]]; then
  cp "${SRC_DIR}/.env.example" "${APP_DIR}/.env"
  echo "WARNING: created ${APP_DIR}/.env from the example — edit DATABASE_URL and secrets before starting." >&2
fi
chown -R "${SERVICE_USER}:${SERVICE_USER}" "${APP_DIR}"

set -a
# shellcheck disable=SC1090
source "${APP_DIR}/.env"
set +a
(cd "${APP_DIR}" && .venv/bin/alembic upgrade head)

if command -v systemctl >/dev/null 2>&1; then
  cp "${SRC_DIR}/deploy/systemd/latch-api.service" /etc/systemd/system/
  cp "${SRC_DIR}/deploy/systemd/latch-worker.service" /etc/systemd/system/
  systemctl daemon-reload
  systemctl enable --now latch-api latch-worker
  echo "Latch API and worker are enabled and running."
else
  echo "systemctl not found — start manually: ${APP_DIR}/.venv/bin/latch-server && ${APP_DIR}/.venv/bin/latch-worker"
fi

echo "Done. API: http://<host>:8000/health/ready  |  Web UI: build web/ and serve web/dist (see README)."
