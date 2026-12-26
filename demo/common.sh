# Cấu hình dùng chung cho setup.sh và start.sh.
REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ODOO_DIR="$REPO_DIR/OdooCE20"
# Nhánh 20.0 ngày 22/12/2026. Ghim commit để lần dựng nào cũng chạy cùng một bản Odoo.
ODOO_COMMIT="6f8e8e43d095e1d3f2a822e932acabb9f3e25aae"
WKHTMLTOPDF_URL="https://github.com/wkhtmltopdf/packaging/releases/download/0.12.6.1-3/wkhtmltox_0.12.6.1-3.jammy_amd64.deb"
WKHTMLTOPDF_SHA256="4f723b2691ad8638a9df960e0421d346d7315083e3583a334f33362280ddba15"
RUN_DIR="$REPO_DIR/demo/.run"
VENV="$RUN_DIR/venv"
DB="streamline_demo"
# Bản sao sạch, reset.sh dùng để đưa dữ liệu về như lúc mới dựng.
DB_GOC="${DB}_goc"
PORT=8069
ACCOUNTS="$RUN_DIR/tai-khoan.txt"

SUDO=""
[ "$(id -u)" -eq 0 ] || SUDO="sudo"

start_postgres() {
    $SUDO service postgresql start
    for _ in $(seq 30); do
        pg_isready -q && return 0
        sleep 1
    done
    echo "PostgreSQL chưa chạy được." >&2
    return 1
}

odoo() {
    (cd "$ODOO_DIR" && "$VENV/bin/python" odoo-bin "$@")
}

ODOO_ARGS=(
    --addons-path="addons,odoo/addons,$REPO_DIR/05-source-code/custom_addons"
    --data-dir="$RUN_DIR/data"
    -d "$DB"
)

# Odoo tìm wkhtmltopdf trong PATH.
export PATH="/usr/local/bin:$PATH"
