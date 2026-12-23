#!/usr/bin/env bash
# Restore the databases and filestores made by backup-local.ps1.
#
#   bash .devcontainer/restore.sh                    restore both databases
#   bash .devcontainer/restore.sh streamline_vn      restore one
#   bash .devcontainer/restore.sh --force ...        drop and replace a database that exists
#
# Expects, in .codespace-data/backup/, for each database <db>:
#   <db>.dump                 pg_dump -Fc
#   <db>_filestore.tar.gz     the folder filestore/<db>
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
DATA="$REPO/.codespace-data"
BACKUP="$DATA/backup"
FILESTORE="$DATA/data/filestore"
export PGHOST=localhost PGUSER=odoo PGPASSWORD=odoo

FORCE=0
if [ "${1:-}" = "--force" ]; then
    FORCE=1
    shift
fi
DBS=("$@")
[ ${#DBS[@]} -gt 0 ] || DBS=(streamline_vn streamline_elearning)

# Port each database is served on, see odoo.sh.
port_of() {
    case "$1" in
        streamline_elearning) echo 8070 ;;
        *) echo 8069 ;;
    esac
}

mkdir -p "$FILESTORE"
for db in "${DBS[@]}"; do
    dump="$BACKUP/$db.dump"
    fs="$BACKUP/${db}_filestore.tar.gz"
    if [ ! -f "$dump" ] || [ ! -f "$fs" ]; then
        echo "!! $db: missing $dump or $fs, skipped"
        continue
    fi

    if psql -d postgres -tAc "SELECT 1 FROM pg_database WHERE datname = '$db'" | grep -q 1; then
        if [ "$FORCE" = 1 ]; then
            echo "==> $db: dropping the existing database"
            dropdb "$db"
        else
            echo "!! $db: database already exists, skipped (use --force to replace it)"
            continue
        fi
    fi

    echo "==> $db: restoring the database"
    createdb "$db"
    pg_restore --no-owner --no-privileges -d "$db" "$dump"

    echo "==> $db: restoring the filestore"
    rm -rf "${FILESTORE:?}/$db"
    tar --warning=no-unknown-keyword -xzf "$fs" -C "$FILESTORE"
    [ -d "$FILESTORE/$db" ] || { echo "!! $db: $fs does not contain a folder named $db"; exit 1; }

    port="$(port_of "$db")"
    # PDF reports are rendered by fetching pages from the server itself.
    psql -q -d "$db" -c "UPDATE ir_config_parameter SET value = 'http://127.0.0.1:$port' WHERE key = 'report.url'"
    # Links in emails and on the website use the forwarded HTTPS address of the codespace.
    if [ -n "${CODESPACE_NAME:-}" ] && [ -n "${GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN:-}" ]; then
        url="https://$CODESPACE_NAME-$port.$GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN"
        psql -q -d "$db" -c "UPDATE ir_config_parameter SET value = '$url' WHERE key = 'web.base.url'"
        echo "    web.base.url = $url"
    fi
    echo "    done: $(psql -d "$db" -tAc 'SELECT count(*) FROM ir_attachment') attachments"
done
