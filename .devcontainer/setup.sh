#!/usr/bin/env bash
# Runs once when the codespace is created (postCreateCommand). Safe to run again:
# every step skips what is already there.
#   1. Clone Odoo 20.0 at the commit the project was built on, into OdooCE20/.
#   2. Create OdooCE20/.venv and install Odoo's requirements.
#   3. Write .codespace-data/odoo.conf (not in git).
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
ODOO="$REPO/OdooCE20"
DATA="$REPO/.codespace-data"
ODOO_COMMIT=a84a2d9daaf3868925109f26e160dea1ded8e71d

if [ ! -f "$ODOO/odoo-bin" ]; then
    echo "==> Cloning Odoo 20.0 (commit ${ODOO_COMMIT:0:7}, shallow)"
    git init -q "$ODOO"
    git -C "$ODOO" remote add origin https://github.com/odoo/odoo.git
    git -C "$ODOO" fetch --depth 1 origin "$ODOO_COMMIT"
    git -C "$ODOO" checkout -q -B 20.0 FETCH_HEAD
fi

if [ ! -x "$ODOO/.venv/bin/python" ]; then
    echo "==> Creating the Python environment"
    python3 -m venv "$ODOO/.venv"
fi
echo "==> Installing Odoo's Python requirements"
"$ODOO/.venv/bin/pip" install --quiet --upgrade pip wheel
"$ODOO/.venv/bin/pip" install --quiet -r "$ODOO/requirements.txt"

mkdir -p "$DATA/data" "$DATA/backup"
if [ ! -f "$DATA/odoo.conf" ]; then
    echo "==> Writing $DATA/odoo.conf"
    cat > "$DATA/odoo.conf" <<EOF
[options]
addons_path = $ODOO/addons,$ODOO/odoo/addons,$REPO/05-source-code/custom_addons
db_host = localhost
db_port = 5432
db_user = odoo
db_password = odoo
db_name = streamline_vn
data_dir = $DATA/data
http_port = 8069
; Codespaces serves the ports through an HTTPS proxy.
proxy_mode = True
list_db = False
admin_passwd = $(python3 -c 'import secrets; print(secrets.token_urlsafe(24))')
smtp_server = 127.0.0.1
EOF
fi

echo "==> Waiting for PostgreSQL"
for _ in $(seq 1 30); do
    pg_isready -q -h localhost -U odoo && break
    sleep 2
done
pg_isready -h localhost -U odoo

cat <<'EOF'

Setup done. Next steps (details in .devcontainer/README.md):
  1. Upload the backup files into .codespace-data/backup/
  2. bash .devcontainer/restore.sh
  3. bash .devcontainer/odoo.sh shop        (port 8069)
     bash .devcontainer/odoo.sh elearning   (port 8070, in a second terminal)
EOF
