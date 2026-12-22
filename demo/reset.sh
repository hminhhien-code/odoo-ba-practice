#!/usr/bin/env bash
# Đưa dữ liệu demo về như lúc mới dựng: xóa đơn hàng, tiến độ học và bài thi. Mật khẩu giữ nguyên.
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

if [ ! -f "$ACCOUNTS" ]; then
    echo "Chưa dựng bản demo. Chạy: bash demo/setup.sh" >&2
    exit 1
fi
bash "$REPO_DIR/demo/stop.sh"
start_postgres
dropdb --if-exists "$DB"
createdb -T "$DB_GOC" "$DB"
rm -rf "$RUN_DIR/data/filestore/$DB"
cp -r "$RUN_DIR/filestore-goc" "$RUN_DIR/data/filestore/$DB"
bash "$REPO_DIR/demo/start.sh"
