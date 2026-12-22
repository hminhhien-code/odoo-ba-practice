# Streamline Store: tài liệu bàn giao

Cập nhật lần cuối: 16/12/2026

Streamline Store là website bán sách, văn phòng phẩm thông minh và phụ kiện học tập, dựng trên Odoo Community 20.0. Đây là bản demo chạy trên máy cá nhân, chưa có máy chủ thật.

**Hiện trạng:** khách xem hàng, đặt hàng, chọn cách giao và trả tiền khi nhận hàng (COD) được. Website chưa gửi được email.

## 1. Mở lại website

Sau khi khởi động lại máy, cần bật cơ sở dữ liệu trước rồi mới bật Odoo. Mở PowerShell và chạy:

```powershell
# 1. Bật cơ sở dữ liệu
$L = "$env:LOCALAPPDATA\odoo-local"
& "C:\Program Files\PostgreSQL\19\bin\pg_ctl.exe" start -D "$L\pgdata" -l "$L\pg.log"

# 2. Bật Odoo (giữ cửa sổ này mở; nhấn Ctrl+C để tắt)
cd "d:\tai-lieu-khoa-hoc\BAC\AI cho BA\Practice\OdooCE test\OdooCE20"
.\.venv\Scripts\python.exe odoo-bin server -c "$L\odoo.conf"
```

| Trang | Địa chỉ |
|---|---|
| Website | http://localhost:8069 |
| Trang quản trị | http://localhost:8069/odoo (đăng nhập `admin` / `admin`) |

Lần mở trang đầu tiên thường chậm, chờ thêm vài giây.

Nếu website không lên, xem:
- `pg_ctl.exe status -D "$L\pgdata"` để biết cơ sở dữ liệu có đang chạy không.
- Dòng `ERROR` trong cửa sổ đang chạy Odoo.

## 2. Mọi thứ nằm ở đâu

**Thư mục dự án** `d:\tai-lieu-khoa-hoc\BAC\AI cho BA\Practice\OdooCE test\`

| Thư mục | Nội dung |
|---|---|
| `05-source-code/custom_addons/streamline_ecommerce_theme/` | Module của cửa hàng: giao diện, danh mục, sản phẩm. Muốn sửa mã thì sửa ở đây |
| `OdooCE20/` | Mã nguồn gốc của Odoo. **Không sửa** |
| `00-input/` đến `06-verification/` | Tài liệu phân tích theo các bước của Spec-Driven Development: đầu vào, BRD, URD, user story, SRS, wireframe, báo cáo đánh giá. Xem `README.md` ở gốc |
| `00-input/sources/` | Nguồn bên ngoài, không đưa vào git: `sathachlaixe/`, sách và bài nghe Streamline, PDF bộ câu hỏi |
| `05-source-code/scripts/` | Script dựng khóa học |
| `docs/` | Tài liệu này |

**Thư mục vận hành** `C:\Users\Surface\AppData\Local\odoo-local\`

| Tên | Nội dung |
|---|---|
| `odoo.conf` | Cấu hình Odoo, có chứa mật khẩu cơ sở dữ liệu. Không chia sẻ file này |
| `pgdata/` | Dữ liệu PostgreSQL riêng của dự án, cổng 5433 |
| `data/filestore/` | Ảnh và file đính kèm |
| `*.dump` | Các bản sao lưu (mục 6) |

**Cơ sở dữ liệu**

| Tên | Vai trò |
|---|---|
| `streamline_vn` | **Đang dùng.** Tiền tệ VND, hệ thống tài khoản Việt Nam |
| `odoo_website` | Bản cũ, sổ sách tính bằng USD. Giữ lại để tham khảo |
| `streamline_elearning` | Bản sao để thử khóa học lái xe hạng B (mục 9). Không đồng bộ với `streamline_vn` |

**Trên máy có hai PostgreSQL chạy riêng, đừng nhầm:**

| | Cổng | Cơ sở dữ liệu |
|---|---|---|
| PostgreSQL của Streamline Store | **5433** | `streamline_vn`, `odoo_website` |
| PostgreSQL có từ trước, không thuộc dự án này | 5432 | `english_studio`, `leave_db`, `odoo_demo`... |

### Xem cơ sở dữ liệu bằng DBeaver

Cơ sở dữ liệu phải đang chạy (mục 1). Tạo kết nối mới, chọn **PostgreSQL**, rồi điền:

| Ô | Giá trị |
|---|---|
| Host | `127.0.0.1` |
| Port | `5433` |
| Database | `streamline_vn` |
| Username | `odoo` |
| Password | Phần sau dấu `=` ở dòng `db_password` trong `odoo.conf` |

Muốn thấy cả `odoo_website`, chọn **Show all databases** trong thẻ **PostgreSQL**.

Các bảng nằm trong **Schemas** → **public** → **Tables**. Những bảng hay cần:

| Bảng | Nội dung |
|---|---|
| `product_template` | Sản phẩm |
| `product_public_category` | Danh mục trên website |
| `sale_order`, `sale_order_line` | Đơn hàng và chi tiết đơn |
| `res_partner` | Khách hàng và địa chỉ |
| `delivery_carrier` | Phương thức giao hàng |
| `account_move` | Hóa đơn và bút toán |

**Chỉ xem, không sửa trực tiếp trong DBeaver.** Sửa thẳng vào bảng sẽ bỏ qua các bước kiểm tra và tính toán của Odoo, dễ làm sai dữ liệu. Muốn sửa thì dùng trang quản trị. Nên bật **Read-only connection** cho kết nối này.

## 3. Những việc đã làm

| Việc | Kết quả |
|---|---|
| Trang chủ | Banner, 3 cam kết, 4 danh mục, câu chuyện khởi nghiệp |
| Đầu trang, chân trang | Logo chữ, hotline, menu tiếng Việt, thông tin liên hệ |
| Trang Liên hệ | Viết lại; nội dung khách gửi được lưu trong Odoo |
| Ngôn ngữ và màu | Tiếng Việt mặc định, màu xanh thương hiệu toàn trang |
| Danh mục và sản phẩm | 4 danh mục, 12 sản phẩm mẫu giá VND |
| Chuyển sang VND | Tạo cơ sở dữ liệu mới `streamline_vn` thay vì đổi tiền tệ trên bản cũ |
| Thanh toán | COD |
| Giao hàng | 2 phương thức (mục 4) |
| PDF báo giá, đơn hàng, hóa đơn | Logo, màu xanh, phông Roboto, số tiền bằng chữ ghi "đồng" |

**Màu thương hiệu:** xanh `#2563EB`, xanh đậm `#1E3A8A`, vàng nhấn `#FBBF24`.

**Thông tin cửa hàng:** hello@streamline.vn, 1900 6868, Quận Bình Thạnh, TP. Hồ Chí Minh.

## 4. Quy tắc bán hàng hiện tại

| Giao hàng | Khu vực | Phí | Miễn phí từ |
|---|---|---|---|
| Giao hàng tiêu chuẩn | Toàn quốc | 30.000 ₫ | 500.000 ₫ |
| Giao hỏa tốc 2H | Chỉ TP. Hồ Chí Minh | 50.000 ₫ | Không áp dụng |

- Phí giao hàng là số giả định, chưa theo bảng giá của hãng nào.
- Cả hai phương thức đều cho trả COD. Địa chỉ ngoài Việt Nam không đặt hàng được.
- Hỏa tốc 2H hiện ở mọi giờ, vì Odoo không có sẵn giới hạn theo giờ.
- Odoo không có sẵn kết nối với hãng vận chuyển Việt Nam, nên phải tự tạo vận đơn bên hãng.
- Sản phẩm và phí giao hàng chưa tính thuế VAT.
- Khi thu tiền COD, vào hóa đơn, bấm ghi nhận thanh toán và chọn sổ **Tiền mặt**.

## 5. Sửa tiếp thì sửa ở đâu

Có hai loại thay đổi, và cách giữ lại chúng khác nhau.

**Nằm trong module** (mang sang cơ sở dữ liệu khác được bằng cách cài module):

| Muốn sửa | File trong `streamline_ecommerce_theme/` |
|---|---|
| Trang chủ, đầu trang, chân trang, Liên hệ | `views/*_templates.xml` |
| Màu sắc, kiểu dáng | `static/src/scss/` |
| Menu, danh mục, sản phẩm mẫu | `data/*.xml` |

Sửa xong, tắt Odoo rồi cập nhật module và bật lại:

```powershell
$L = "$env:LOCALAPPDATA\odoo-local"
cd "d:\tai-lieu-khoa-hoc\BAC\AI cho BA\Practice\OdooCE test\OdooCE20"
.\.venv\Scripts\python.exe odoo-bin server -c "$L\odoo.conf" -u streamline_ecommerce_theme --stop-after-init
```

Sản phẩm và danh mục đã có sẽ **không** bị ghi đè khi cập nhật module. Muốn đổi giá hay tên thì sửa trong trang quản trị.

**Chỉ nằm trong cơ sở dữ liệu `streamline_vn`** (tạo cơ sở dữ liệu mới thì phải làm lại):
- Thông tin công ty, tên website, tiếng Việt mặc định
- COD và 2 phương thức giao hàng
- Logo, màu, phông và chân trang của PDF; chữ "đồng"
- Tham số hệ thống `report.url`

## 6. Sao lưu và khôi phục

Nên sao lưu trước mỗi thay đổi lớn. Bản sao lưu đầy đủ gồm **hai phần**: cơ sở dữ liệu và thư mục ảnh.

```powershell
$L = "$env:LOCALAPPDATA\odoo-local"; $B = "C:\Program Files\PostgreSQL\19\bin"; $D = Get-Date -Format "yyyy-MM-dd_HHmm"
$env:PGPASSWORD = ((Select-String "^db_password" "$L\odoo.conf").Line -split "=", 2)[1].Trim()
& "$B\pg_dump.exe" -h 127.0.0.1 -p 5433 -U odoo -Fc -f "$L\streamline_vn_$D.dump" streamline_vn
Compress-Archive "$L\data\filestore\streamline_vn" "$L\streamline_vn_filestore_$D.zip"
```

Khôi phục cơ sở dữ liệu ra một bản mới, không đè bản đang dùng (chạy sau khối lệnh trên, trong cùng cửa sổ):

```powershell
& "$B\createdb.exe" -h 127.0.0.1 -p 5433 -U odoo streamline_vn_restore
& "$B\pg_restore.exe" -h 127.0.0.1 -p 5433 -U odoo --no-owner -d streamline_vn_restore "$L\<tên file>.dump"
```

Sau đó giải nén ảnh vào `data\filestore\`, đổi tên thư mục thành `streamline_vn_restore`, rồi sửa `db_name` trong `odoo.conf`.

| Bản sao lưu đã có | Thời điểm |
|---|---|
| `streamline_vn_initial.dump` | Lúc mới tạo `streamline_vn` |
| `streamline_vn_before_delivery.dump` | Trước khi đặt phí giao hàng |
| **`streamline_vn_2026-12-16_1540.dump`** và **`streamline_vn_filestore_2026-12-16_1540.zip`** | **Mới nhất, đủ cả hai phần** |
| `odoo_website_before_*.dump` | Các mốc của bản USD cũ |

Trừ bản mới nhất, các bản còn lại chỉ có cơ sở dữ liệu, không kèm thư mục ảnh.

## 7. Việc còn lại

**Làm khi có máy chủ thật**
- [ ] Cài máy chủ gửi email. Đã quyết định để sang bước này. Hiện khách không nhận được email xác nhận đơn
- [ ] Đổi mật khẩu `admin`. Bắt buộc trước khi đưa lên mạng
- [ ] Đặt tên miền. Link điều khoản trên PDF đang là `http://localhost:8069/terms`
- [ ] Đổi `report.url` (đang là `http://127.0.0.1:8069`) và `smtp_server` trong `odoo.conf` (đang là `127.0.0.1`) theo máy chủ mới

**Làm được ngay**
- [ ] Chốt phí giao hàng thật
- [ ] Đặt thuế VAT cho sản phẩm và phí giao hàng
- [ ] Nhập địa chỉ đầy đủ của cửa hàng. Trên PDF, "TP. Hồ Chí Minh" đang bị in hai lần
- [ ] Dịch các chữ tiếng Anh còn sót khi thanh toán: "Confirm", "Back to address", "Delivery & Billing", "Sign Up"
- [ ] Thêm sản phẩm flashcard. Danh mục "Flashcard & Học cụ" chưa có sản phẩm flashcard nào
- [ ] Thêm chuyển khoản ngân hàng nếu cần

**Cần quyết định riêng**
- [ ] Hóa đơn điện tử. Hóa đơn PDF hiện tại chỉ dùng nội bộ, không thay được hóa đơn điện tử theo quy định thuế

## 8. Lỗi đã gặp và cách xử lý

| Hiện tượng | Nguyên nhân | Cách xử lý |
|---|---|---|
| Đơn COD nằm ở trạng thái nháp sau khi khách đặt | Xử lý đơn lâu hơn 10 giây, là thời gian trang thanh toán chờ | Đã đặt `report.url` và `smtp_server` là `127.0.0.1`. Bước này vẫn mất 8,5–9,6 giây, nên máy bận thì có thể gặp lại; Odoo sẽ tự chạy lại sau |
| Không tạo được PDF | Thiếu wkhtmltopdf | Đã cài tại `C:\Program Files\wkhtmltopdf\bin`, khai báo ở `bin_path` |
| Dấu tiếng Việt trên PDF lệch nét | Phông Lato thiếu ký tự | Dùng Roboto. Open Sans, Montserrat, Oswald cũng đủ dấu; tránh Raleway |
| `curl` báo lỗi 400 hoặc 404 với link có dấu | `curl` trên Windows làm hỏng tiếng Việt trong link | Kiểm tra bằng trình duyệt |

## 9. Bản thử các khóa học lái xe

Cơ sở dữ liệu `streamline_elearning` được tạo ngày 17/12/2026 từ `streamline_vn`. Cửa hàng thật chưa cài eLearning.

Từ ngày 20/12/2026, website chỉ còn một khóa **Ôn thi lý thuyết lái xe**. Khóa này có 7 hạng (A1, A, B1, B, C1, C, D1/D2/D) và mặc định là hạng B. Học viên thấy hạng đang học và nút **Đổi hạng**. Danh sách bài, bài trước/bài sau và phần trăm tiến độ chỉ tính các bài của hạng đang chọn. Phần này do module `05-source-code/custom_addons/website_slides_track/` làm (một khóa, nhiều lộ trình). Khóa tiếng Anh sau này dùng lại được module đó.

7 khóa riêng trước đây (hạng B tạo ngày 17/12/2026, các hạng khác ngày 20/12/2026) đã được gỡ khỏi website nhưng chưa xóa. Tiến độ cũ của học viên ở các khóa đó không chuyển sang khóa mới. Kết quả thi vẫn còn trong Khảo sát.

Bật cơ sở dữ liệu như mục 1, rồi chạy bản thử ở cổng 8070:

```powershell
$L = "$env:LOCALAPPDATA\odoo-local"
cd "d:\tai-lieu-khoa-hoc\BAC\AI cho BA\Practice\OdooCE test\OdooCE20"
.\.venv\Scripts\python.exe odoo-bin server -c "$L\odoo.conf" -d streamline_elearning --http-port 8070
```

- Trang khóa học: http://localhost:8070/slides. Tài khoản học viên thử: `hocvien` / `hocvien123`.
- Câu hỏi lấy từ `00-input/sources/sathachlaixe/`. Hai script `dung_khoa_lai_xe.py` (dựng từng hạng) và `gom_khoa_lai_xe.py` (gom vào một khóa) và cách chạy: `05-source-code/scripts/README.md`.
- Quản trị: các hạng nằm ở thẻ **Lộ trình** của khóa. Mỗi bài có ô **Lộ trình**; để trống là bài chung cho mọi hạng.
- Giải thích đáp án và ôn câu sai nằm trong module `05-source-code/custom_addons/survey_answer_review/`. Muốn sửa lời giải thích: vào Khảo sát, mở bài thi, mở câu hỏi, chọn thẻ **Giải thích**. Bài luyện tập và bài thi thử có bản câu hỏi riêng, nên phải sửa ở cả hai bài.
- Bản sao lưu trước khi thêm hai phần này: `streamline_elearning_truoc_on_cau_sai.dump`. Bản sao lưu trước khi thêm các hạng khác: `streamline_elearning_truoc_cac_hang_2026-12-20_2145.dump`. Bản sao lưu trước khi gom các hạng: `streamline_elearning_truoc_gom_hang_2026-12-20_2313.dump`.
- Cấu trúc đề theo công văn 2262/CSGT-P5, áp dụng đến hết 28/2/2027.
- Repo `sathachlaixe` không có giấy phép. Cần làm rõ quyền sử dụng ảnh trước khi đưa khóa học lên mạng.

### Bản thử Streamline English Departures (22/12/2026)

- Khóa **Streamline English Departures (bản thử nội bộ)** (id 232) lúc đầu chỉ hiện với người được mời (tài khoản `hocvien`). Từ 23/12/2026 khóa được bán thử, xem mục dưới.
- Ngày 22/12/2026 đã có unit 1–50, chia thành 5 khối 10 unit; mỗi khối có phần ôn tập và kiểm tra riêng. Unit 51–80 sẽ làm tiếp sau. Bản sao lưu trước khi thêm unit 11 trở đi: `streamline_elearning_truoc_unit11-80_2026-12-22.dump`.
- Không đưa lên website thật: sách và bài nghe thuộc bản quyền Oxford University Press.
- Script dựng khóa và cách chạy: `05-source-code/scripts/README.md`, mục cuối. Nội dung nằm trong `00-input/sources/1st_Steamline english Departures/noi-dung-uAA-BB.json`, mỗi file một khối 10 unit.
- Câu hỏi do AI soạn nháp, chưa được giáo viên duyệt.
- Học viên làm lại được trắc nghiệm đã xong bằng nút **Làm lại trắc nghiệm**. Nút này do module `05-source-code/custom_addons/website_slides_quiz_retake/` thêm vào. Làm lại không được cộng thêm điểm, và có kiểm thử tự động: `--test-tags /website_slides_quiz_retake`.
- Bản sao lưu trước khi dựng: `streamline_elearning_truoc_streamline_2026-12-22_0032.dump`.

### Bán khóa Streamline thu phí (23/12/2026, CR-02 của BRD v0.8)

- Khóa Streamline (id 232) đổi sang **bán 10.000 đồng**, ai cũng xem được trang khóa. Học viên mua, chọn **Chuyển khoản ngân hàng**; đơn nằm ở trạng thái "đã gửi báo giá" và học viên chưa vào học được. Kế toán vào **Bán hàng → Đơn hàng → Báo giá**, đối chiếu tiền về với mã đơn, bấm **Xác nhận** thì học viên được ghi danh. Sau đó bấm **Tạo hóa đơn**, **Xác nhận** hóa đơn, rồi **Ghi nhận thanh toán** vào sổ **Ngân hàng**. Doanh thu vào tài khoản 511.
- Ứng dụng **Bán hàng** (`sale_management`) cài thêm ngày 23/12/2026 để kế toán có menu Bán hàng; trước đó chỉ có `sale` nên menu bị ẩn. Không có ứng dụng này thì vào **Trang web → Thương mại điện tử → Đơn hàng** và bỏ bộ lọc "Đơn đã xác nhận".
- **Khách vãng lai** mua được khóa mà không cần tài khoản. Khi xác nhận đơn, Odoo ghi danh liên hệ đó nhưng khách chưa đăng nhập được. Kế toán xem khách hàng của đơn đã có tài khoản chưa; chưa có thì vào liên hệ → **Hành động → Cấp quyền truy cập cổng thông tin** rồi báo cho khách (email mời cần máy chủ mail). Lý do chọn xử lý tay: SRS OI-SRS-14.
- Tài khoản thử: kế toán `ketoan` / `ketoan123`; học viên `hocvien2` / `hocvien123` (đã mua xong, đơn S00016, hóa đơn INV/2026/00001), `hocvien3` / `hocvien123` (đơn S00019 đang chờ chuyển khoản, để thử bấm xác nhận).
- Số tài khoản ngân hàng `0000000000` là **số giả định**. Trên hệ thống thật, người quản trị nhập số thật, đối chiếu, rồi bấm **Trust Bank Account**; Odoo không cho xác nhận hóa đơn khi tài khoản công ty chưa được tin cậy.
- Module `05-source-code/custom_addons/website_sale_slides_no_cod/` ẩn COD khi giỏ có khóa học, vì COD xác nhận đơn ngay mà chưa thu tiền (giỏ có sách + khóa sẽ cho vào học không cần trả tiền). Kiểm thử: `--test-tags /website_sale_slides_no_cod` (3 bài, đạt).
- Script cấu hình: `05-source-code/scripts/ban_khoa_streamline.py`, cách chạy ở `05-source-code/scripts/README.md`.
- **Vẫn không bán thật:** nội dung thuộc bản quyền Oxford University Press. Thuế GTGT và hóa đơn điện tử chưa chốt (BRD OI-17).
- Bản sao lưu trước khi làm: `streamline_elearning_truoc_ban_khoa_tieng_anh_2026-12-23.dump`.
