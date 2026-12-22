#!/usr/bin/env bash
# Dựng bản demo một lần: PostgreSQL, Odoo 20, bốn module và khóa học mẫu.
# Chạy lại sẽ xóa dữ liệu demo cũ và dựng lại từ đầu.
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

if [ -f "$RUN_DIR/odoo.pid" ] && kill -0 "$(cat "$RUN_DIR/odoo.pid")" 2>/dev/null; then
    echo "Odoo đang chạy. Tắt trước bằng: bash demo/stop.sh" >&2
    exit 1
fi

mkdir -p "$RUN_DIR"

echo "== 1/5 Cài gói hệ thống"
$SUDO apt-get update -qq
$SUDO env DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends \
    postgresql git build-essential python3.12-dev python3.12-venv libpq-dev libldap2-dev libsasl2-dev \
    libxml2-dev libxslt1-dev libffi-dev libjpeg-dev zlib1g-dev fonts-roboto curl ca-certificates >/dev/null
# Odoo cần wkhtmltopdf để tạo PDF đơn hàng. Thiếu nó thì đơn đã thanh toán vẫn nằm ở trạng thái nháp.
if [ ! -x /usr/local/bin/wkhtmltopdf ]; then
    deb="$RUN_DIR/wkhtmltox.deb"
    curl -fsSL -o "$deb" "$WKHTMLTOPDF_URL"
    echo "$WKHTMLTOPDF_SHA256  $deb" | sha256sum --check --quiet
    $SUDO env DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends "$deb" >/dev/null
fi

echo "== 2/5 Tải Odoo 20"
if [ ! -d "$ODOO_DIR/.git" ]; then
    git init -q "$ODOO_DIR"
    git -C "$ODOO_DIR" remote add origin https://github.com/odoo/odoo.git
fi
if [ "$(git -C "$ODOO_DIR" rev-parse -q --verify HEAD || true)" != "$ODOO_COMMIT" ]; then
    git -C "$ODOO_DIR" fetch -q --depth 1 origin "$ODOO_COMMIT"
    git -C "$ODOO_DIR" checkout -q "$ODOO_COMMIT"
fi

echo "== 3/5 Cài thư viện Python"
[ -x "$VENV/bin/python" ] || /usr/bin/python3.12 -m venv "$VENV"
"$VENV/bin/pip" install -q -r "$ODOO_DIR/requirements.txt"

echo "== 4/5 Tạo cơ sở dữ liệu và cài module"
start_postgres
$SUDO su postgres -c "psql -tAc \"SELECT 1 FROM pg_roles WHERE rolname = '$(id -un)'\"" | grep -q 1 \
    || $SUDO su postgres -c "createuser --createdb $(id -un)"
rm -f "$ACCOUNTS"
dropdb --if-exists "$DB"
dropdb --if-exists "$DB_GOC"
rm -rf "$RUN_DIR/data/filestore/$DB" "$RUN_DIR/filestore-goc"
createdb -E UTF8 -T template0 "$DB"
odoo server "${ODOO_ARGS[@]}" -i base --load-language=vi_VN \
    --no-http --stop-after-init --log-level=warn
# Công ty phải dùng VND trước khi cài phần bán hàng, vì giá sản phẩm mẫu tính bằng VND.
odoo shell "${ODOO_ARGS[@]}" --no-http --log-level=warn < "$REPO_DIR/demo/cau_hinh_cong_ty.py"
odoo server "${ODOO_ARGS[@]}" --no-http --stop-after-init --log-level=warn \
    -i l10n_vn,website_sale_slides,website_slides_survey,payment_demo,streamline_ecommerce_theme,survey_answer_review,website_slides_track,website_slides_quiz_retake

echo "== 5/5 Tạo khóa học mẫu và tài khoản demo"
DEMO_ACCOUNTS_FILE="$ACCOUNTS" odoo shell "${ODOO_ARGS[@]}" --no-http --log-level=warn \
    < "$REPO_DIR/demo/tao_du_lieu_mau.py"
createdb -T "$DB" "$DB_GOC"
cp -r "$RUN_DIR/data/filestore/$DB" "$RUN_DIR/filestore-goc"

echo "Đã dựng xong. Tài khoản demo nằm ở demo/.run/tai-khoan.txt"
