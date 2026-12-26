# Chạy Streamline Store trên GitHub Codespaces

Codespace có hai container:

| Container | Nội dung |
|---|---|
| `app` | Python 3.13, wkhtmltopdf 0.12.6.1, client PostgreSQL 19 |
| `db` | PostgreSQL 19, user `odoo`, mật khẩu `odoo` |

PostgreSQL dùng bản 19, giống máy local, để khôi phục được file dump làm ở local.

Codespace chỉ dùng để chạy thử và demo, không dùng để deploy chính thức:
- Máy tự dừng khi không dùng.
- Đường dẫn đổi theo từng codespace.
- Điều khoản của GitHub không cho dùng Codespaces làm hosting.

## 1. Tạo bản sao lưu ở máy local

Bật PostgreSQL ở máy local (`docs/TAI-LIEU-BAN-GIAO.md`, mục 1), rồi chạy trong PowerShell, tại thư mục gốc repo:

```powershell
powershell -ExecutionPolicy Bypass -File .devcontainer\backup-local.ps1
```

Script tạo 4 file trong `codespace-backup\`, tổng khoảng 155 MB:

| File | Nội dung |
|---|---|
| `streamline_vn.dump` | Database của cửa hàng |
| `streamline_vn_filestore.tar.gz` | Ảnh và tệp đính kèm của cửa hàng |
| `streamline_elearning.dump` | Database của bản thử khóa học |
| `streamline_elearning_filestore.tar.gz` | Ảnh câu hỏi, bài nghe và ảnh scan của các khóa |

Các file này có dữ liệu khách hàng thử, mật khẩu đã băm, ảnh câu hỏi và bài nghe Streamline (bản quyền Oxford University Press). Vì vậy `.gitignore` đã chặn thư mục này. **Không commit, không đưa lên nơi công khai.**

## 2. Tạo codespace

1. Trên GitHub, vào repo, bấm **Code → Codespaces**, chọn **⋯ → New with options**.
2. Chọn nhánh `main`, máy **2-core**, rồi bấm **Create codespace**.
3. Lần tạo đầu mất khoảng 10–15 phút. `setup.sh` tự chạy và làm ba việc:
   - clone Odoo 20.0 (commit `a84a2d9`, bản shallow) vào `OdooCE20/`,
   - cài thư viện Python vào `OdooCE20/.venv`,
   - tạo `.codespace-data/odoo.conf`, trong đó `admin_passwd` là một chuỗi ngẫu nhiên.

   Theo dõi tiến trình: **Ctrl+Shift+P → Codespaces: View Creation Log**. Nếu `setup.sh` lỗi giữa chừng, sửa xong thì chạy lại `bash .devcontainer/setup.sh`. Script bỏ qua những bước đã xong.

## 3. Tải bản sao lưu lên và khôi phục

1. Trong cửa sổ Explorer của codespace, mở thư mục `.codespace-data/backup/`.
2. Kéo thả 4 file từ `codespace-backup\` ở máy local vào thư mục đó, rồi chờ thanh tải lên chạy xong.
3. Mở terminal và chạy:

```bash
bash .devcontainer/restore.sh
```

Script làm các việc sau với từng database:
- tạo database và khôi phục file dump,
- giải nén filestore vào `.codespace-data/data/filestore/`,
- đặt `report.url` để in được PDF,
- đặt `web.base.url` theo địa chỉ HTTPS của codespace.

Nếu database đã có, script bỏ qua. Muốn thay bằng bản mới thì chạy `bash .devcontainer/restore.sh --force`.

`streamline_elearning` khôi phục xong vẫn ở trạng thái trung hòa: website hiện dòng "Cơ sở dữ liệu được vô hiệu hóa để kiểm thử" và không gửi email. Muốn gửi email qua Mailtrap thì chạy `bash .devcontainer/odoo.sh shell streamline_elearning < 05-source-code/scripts/go_trung_hoa_elearning.py` rồi thêm máy chủ thư. Cách làm: `05-source-code/scripts/README.md`, mục cuối.

## 4. Chạy website

Mở hai terminal:

```bash
bash .devcontainer/odoo.sh shop        # Cửa hàng, cổng 8069
bash .devcontainer/odoo.sh elearning   # Bản thử khóa học, cổng 8070
```

Mở thẻ **Ports**, bấm biểu tượng quả địa cầu ở cổng 8069 hoặc 8070. Tài khoản giống ở máy local:

| Website | Đăng nhập |
|---|---|
| Cửa hàng, cổng 8069 | Quản trị: `admin` / `admin` |
| Khóa học, cổng 8070 (`/slides`) | Học viên thử: `hocvien` / `hocvien123` |

Mặc định cổng ở chế độ **Private**: chỉ bạn vào được, sau khi đăng nhập GitHub.

Muốn cho người duyệt xem, nhấn chuột phải vào cổng, chọn **Port Visibility → Public**. Trước khi làm vậy, phải:
- **đổi mật khẩu `admin`**,
- tắt Public ngay sau buổi xem.

Khi Public, ai có link cũng vào được, và bài nghe Streamline chỉ được dùng nội bộ.

## 5. Các việc khác

| Việc | Lệnh |
|---|---|
| Cập nhật một module sau khi sửa code | `bash .devcontainer/odoo.sh -d streamline_elearning -u website_slides_track --stop-after-init` |
| Chạy test của một module | `bash .devcontainer/odoo.sh -d streamline_elearning -u website_slides_track --test-tags /website_slides_track --http-port 8079 --stop-after-init`. Test cần bật cổng HTTP, nên dùng cổng riêng để không đụng website đang chạy |
| Chạy script dựng khóa lái xe | `bash .devcontainer/odoo.sh shell streamline_elearning < 05-source-code/scripts/dung_khoa_lai_xe.py` |
| Vào database bằng psql | `PGPASSWORD=odoo psql -h localhost -U odoo streamline_vn` |
| Sao lưu ngược từ codespace | `PGPASSWORD=odoo pg_dump -h localhost -U odoo -Fc -f streamline_vn.dump streamline_vn` |

Chạy các lệnh trên từ gốc repo (`/workspaces/odoo-ba-practice`). Dấu `<` do bash ở thư mục hiện tại mở file, nên đường dẫn script tính từ gốc repo, không có `../`. Odoo vẫn chạy từ trong `OdooCE20/`, nên đường dẫn `../00-input/sources/...` bên trong các script vẫn đúng.

`dung_khoa_lai_xe.py` đọc dữ liệu `00-input/sources/sathachlaixe/`, phần này đã có trong repo.

`dung_khoa_streamline.py` cần thư mục `00-input/sources/1st_Steamline english Departures/`, mà thư mục này không có trong repo (bản quyền OUP). Muốn chạy script đó thì tải thư mục lên codespace bằng cách kéo thả. Nếu chỉ chạy website thì không cần, vì bài nghe và ảnh scan đã nằm trong filestore.

## 6. Dữ liệu nằm ở đâu, mất khi nào

| Dữ liệu | Nơi lưu | Dừng codespace | Rebuild container | Xóa codespace |
|---|---|---|---|---|
| Database | Volume `pgdata` của container `db` | Còn | Còn | **Mất** |
| Filestore, `odoo.conf`, bản sao lưu đã tải lên | `.codespace-data/` | Còn | Còn | **Mất** |
| Odoo, thư viện Python | `OdooCE20/` | Còn | Còn | Mất, `setup.sh` tạo lại |

Codespace tự dừng sau khoảng 30 phút không dùng. Nếu bỏ không quá lâu (mặc định 30 ngày), codespace bị xóa. Có thay đổi cần giữ thì sao lưu ngược ra máy local (mục 5) trước khi xóa.
