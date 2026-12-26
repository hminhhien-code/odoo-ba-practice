#!/usr/bin/env bash
# Dựng bản Odoo 20 có kế toán trên một cơ sở dữ liệu RIÊNG tên streamline_ke_toan.
# Không đụng tới cơ sở dữ liệu của bản demo khóa học.
#
# Cần có trước: Odoo 20 đã cài thư viện Python, PostgreSQL đang chạy, wkhtmltopdf trong PATH.
# Cách dùng:  ODOO_DIR=/duong/dan/OdooCE20 PYTHON=/duong/dan/python bash dung.sh
set -euo pipefail

THU_MUC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(cd "$THU_MUC/../../.." && pwd)"
ODOO_DIR="${ODOO_DIR:-$REPO_DIR/OdooCE20}"
PYTHON="${PYTHON:-python3}"
RUN_DIR="${RUN_DIR:-$HOME/odoo-ke-toan}"
DB="streamline_ke_toan"

if psql -d postgres -tAc "SELECT 1 FROM pg_database WHERE datname = '$DB'" | grep -q 1; then
    echo "Cơ sở dữ liệu $DB đã có. Muốn dựng lại từ đầu thì xóa nó trước: dropdb $DB" >&2
    exit 1
fi
mkdir -p "$RUN_DIR"

odoo() { (cd "$ODOO_DIR" && "$PYTHON" odoo-bin "$@"); }
ARGS=(--addons-path="addons,odoo/addons,$REPO_DIR/05-source-code/custom_addons" --data-dir="$RUN_DIR/data" -d "$DB")

echo "== 1/3 Tạo cơ sở dữ liệu"
createdb -E UTF8 -T template0 "$DB"
odoo server "${ARGS[@]}" -i base --load-language=vi_VN --no-http --stop-after-init --log-level=warn
odoo shell "${ARGS[@]}" --no-http --log-level=warn < "$THU_MUC/cau_hinh_cong_ty.py"
echo "== 2/3 Cài bán hàng, kho, mua hàng, khóa học, kế toán"
# Cài hệ thống tài khoản trước, vì course_sale_accounting gán tài khoản theo hệ thống đó.
odoo server "${ARGS[@]}" --no-http --stop-after-init --log-level=warn \
    -i l10n_vn,sale_management,purchase_stock,website_sale_stock,website_sale_slides,website_slides_survey,payment_demo,streamline_ecommerce_theme,survey_answer_review,website_slides_track,website_slides_quiz_retake
odoo server "${ARGS[@]}" --no-http --stop-after-init --log-level=warn -i course_sale_accounting
echo "== 3/3 Tạo dữ liệu mẫu"
TAI_KHOAN_FILE="$RUN_DIR/tai-khoan.txt" odoo shell "${ARGS[@]}" --no-http --log-level=warn < "$THU_MUC/tao_du_lieu_mau.py"

echo "Xong. Tài khoản đăng nhập: $RUN_DIR/tai-khoan.txt"
echo "Mở Odoo: cd $ODOO_DIR && $PYTHON odoo-bin ${ARGS[*]}"
