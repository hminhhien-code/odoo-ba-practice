# Dựng bản Odoo có kế toán

Script tạo một cơ sở dữ liệu riêng tên `streamline_ke_toan`, cài kế toán Việt Nam có sẵn của Odoo và module `course_sale_accounting`, rồi tạo dữ liệu mẫu. Cơ sở dữ liệu của bản demo khóa học không bị đụng tới.

**Mọi giá, thuế suất, phí và tài khoản kế toán trong dữ liệu mẫu là số mẫu.** Kế toán trưởng phải xác nhận trước khi dùng thật.

## Cách chạy (Linux, macOS)

Cần có: Odoo 20.0 đã cài thư viện Python, PostgreSQL đang chạy, `wkhtmltopdf` trong `PATH`.

```bash
ODOO_DIR=/duong/dan/OdooCE20 PYTHON=/duong/dan/venv/bin/python bash 05-source-code/scripts/ke_toan/dung.sh
```

Script in ra lệnh mở Odoo và nơi lưu tài khoản đăng nhập (mặc định `~/odoo-ke-toan/tai-khoan.txt`). Script chưa được chạy trên Windows.

## Dữ liệu mẫu

| Đơn | Tình huống | Điều cần xem |
|---|---|---|
| S00001 | Sách và khóa học, trả thẻ, đã giao | Hai hóa đơn: khóa học lúc trả tiền, sách lúc giao |
| S00002 | Sách, COD | Tiền vào ngân hàng khi nhân viên bấm **Đã nhận tiền** |
| S00003 | Khóa học, chuyển khoản | Đang chờ nhân viên bấm **Đã nhận tiền**, khóa học chưa mở |
| S00004 | Khóa học miễn phí | Không có hóa đơn và bút toán |
| S00005 | Khóa học mua tháng trước | Một phần doanh thu đã được phân bổ |
| S00006 | Khóa học mua tháng trước, đã hoàn tiền | Bút toán hoàn tiền, quyền học bị khóa |
