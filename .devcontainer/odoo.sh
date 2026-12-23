#!/usr/bin/env bash
# Run Odoo in the codespace with .codespace-data/odoo.conf.
#
#   bash .devcontainer/odoo.sh shop                 Streamline Store (streamline_vn), port 8069
#   bash .devcontainer/odoo.sh elearning            course trial (streamline_elearning), port 8070
#   bash .devcontainer/odoo.sh shell <db> < f.py    run a script with odoo-bin shell
#   bash .devcontainer/odoo.sh <odoo-bin args...>   anything else, e.g. -u <module> --stop-after-init
#
# Extra arguments are passed to odoo-bin. Odoo runs from OdooCE20/, so the course scripts'
# relative paths (../00-input/sources/...) work as on the local machine.
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
CONF="$REPO/.codespace-data/odoo.conf"
cd "$REPO/OdooCE20"
PY=.venv/bin/python
export PYTHONUTF8=1

case "${1:-}" in
    shop)
        shift
        exec "$PY" odoo-bin server -c "$CONF" -d streamline_vn "$@"
        ;;
    elearning)
        shift
        exec "$PY" odoo-bin server -c "$CONF" -d streamline_elearning --http-port 8070 "$@"
        ;;
    shell)
        [ -n "${2:-}" ] || { echo "usage: odoo.sh shell <db> < script.py"; exit 2; }
        db="$2"
        shift 2
        exec "$PY" odoo-bin shell -c "$CONF" -d "$db" --no-http "$@"
        ;;
    "")
        sed -n '2,10p' "$0"
        exit 2
        ;;
    *)
        exec "$PY" odoo-bin -c "$CONF" "$@"
        ;;
esac
