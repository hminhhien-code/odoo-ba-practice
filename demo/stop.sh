#!/usr/bin/env bash
# Tắt Odoo. Dữ liệu demo vẫn được giữ.
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

if [ -f "$RUN_DIR/odoo.pid" ] && kill "$(cat "$RUN_DIR/odoo.pid")" 2>/dev/null; then
    tail --pid="$(cat "$RUN_DIR/odoo.pid")" -f /dev/null
    echo "Đã tắt Odoo."
else
    echo "Odoo không chạy."
fi
rm -f "$RUN_DIR/odoo.pid"
