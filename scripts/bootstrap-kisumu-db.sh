#!/usr/bin/env bash
# Create kisumu_db and restore from a pg_dump of the Machakos source database.
# Requires: PostgreSQL superuser once (CREATEDB), then gov_local_user can restore.
#
# Usage:
#   export PGPASSWORD='your_gov_local_user_password'
#   ./scripts/bootstrap-kisumu-db.sh
#
# Or with custom source DB:
#   SRC_DB=revised_gov_from_remote DEST_DB=kisumu_db ./scripts/bootstrap-kisumu-db.sh

set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC_DB="${SRC_DB:-revised_gov_from_remote}"
DEST_DB="${DEST_DB:-kisumu_db}"
HOST="${DB_HOST:-127.0.0.1}"
PORT="${DB_PORT:-5432}"
USER="${DB_USER:-gov_local_user}"
DUMP="${DUMP:-$ROOT/backups/revised_gov_from_remote.dump}"

if [[ -z "${PGPASSWORD:-}" ]]; then
  echo "Set PGPASSWORD for user ${USER} (e.g. export PGPASSWORD='...')" >&2
  exit 1
fi

exists() {
  psql -h "$HOST" -p "$PORT" -U "$USER" -d postgres -tAc \
    "SELECT 1 FROM pg_database WHERE datname='${1}'" | grep -q 1
}

if exists "$DEST_DB"; then
  echo "Database ${DEST_DB} already exists. Drop it first if you want a fresh clone, e.g.:"
  echo "  sudo -u postgres psql -c \"DROP DATABASE IF EXISTS ${DEST_DB};\""
  exit 1
fi

echo "==> Creating database ${DEST_DB} (needs superuser)..."
if command -v sudo >/dev/null 2>&1; then
  sudo -u postgres psql -c "CREATE DATABASE ${DEST_DB} OWNER ${USER} ENCODING 'UTF8' TEMPLATE template0;" \
    || { echo "sudo postgres failed; run manually: CREATE DATABASE ${DEST_DB} OWNER ${USER};" >&2; exit 1; }
else
  echo "Run as PostgreSQL superuser, then re-run this script:"
  echo "  CREATE DATABASE ${DEST_DB} OWNER ${USER} ENCODING 'UTF8' TEMPLATE template0;"
  exit 1
fi

if [[ -f "$DUMP" ]]; then
  echo "==> Restoring custom-format dump: $DUMP"
  pg_restore -h "$HOST" -p "$PORT" -U "$USER" -d "$DEST_DB" --no-acl --no-owner --verbose "$DUMP" || {
    echo "pg_restore reported warnings/errors; check output. If clean retry: dropdb ${DEST_DB} and run again." >&2
    exit 1
  }
else
  echo "==> No dump at $DUMP — streaming pg_dump from ${SRC_DB}"
  pg_dump -h "$HOST" -p "$PORT" -U "$USER" -Fc "$SRC_DB" | pg_restore -h "$HOST" -p "$PORT" -U "$USER" -d "$DEST_DB" --no-acl --no-owner --verbose
fi

echo "==> Done. Point kisumu api/.env DB_NAME=${DEST_DB} and start the stack."
