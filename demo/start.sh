#!/usr/bin/env bash
# Bật PostgreSQL và Odoo. Codespaces tự chạy file này mỗi lần mở lại.
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

if [ ! -f "$ACCOUNTS" ]; then
    echo "Chưa dựng xong bản demo. Chạy: bash demo/setup.sh rồi bash demo/start.sh" >&2
    exit 1
fi
if [ -f "$RUN_DIR/odoo.pid" ] && kill -0 "$(cat "$RUN_DIR/odoo.pid")" 2>/dev/null; then
    echo "Odoo đang chạy rồi."
    exit 0
fi

if [ -n "${CODESPACE_NAME:-}" ]; then
    URL="https://$CODESPACE_NAME-$PORT.${GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN:-app.github.dev}"
else
    URL="http://localhost:$PORT"
fi

start_postgres
# Liên kết trong đơn hàng và bài thi phải dùng địa chỉ của Codespaces, không phải localhost.
# Riêng PDF lấy giao diện qua report.url, vì địa chỉ Codespaces mặc định đòi đăng nhập GitHub.
psql -q -d "$DB" -v url="$URL" -v port="$PORT" <<'SQL'
INSERT INTO ir_config_parameter (key, value) VALUES ('web.base.url', :'url'), ('web.base.url.freeze', 'True'),
    ('report.url', 'http://127.0.0.1:' || :'port')
ON CONFLICT (key) DO UPDATE SET value = EXCLUDED.value;
SQL

cd "$ODOO_DIR"
setsid nohup "$VENV/bin/python" odoo-bin server "${ODOO_ARGS[@]}" \
    --http-port="$PORT" --proxy-mode --no-database-list --smtp=127.0.0.1 > "$RUN_DIR/odoo.log" 2>&1 < /dev/null &
echo $! > "$RUN_DIR/odoo.pid"

for _ in $(seq 90); do
    if curl -fs -o /dev/null "http://localhost:$PORT/web/health"; then
        echo "Website demo: $URL"
        echo "Tài khoản: demo/.run/tai-khoan.txt"
        exit 0
    fi
    sleep 2
done
echo "Odoo chưa chạy được. Xem lỗi trong demo/.run/odoo.log" >&2
exit 1
