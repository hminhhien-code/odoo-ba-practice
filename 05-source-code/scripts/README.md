# Dựng các khóa ôn thi lý thuyết lái xe

`dung_khoa_lai_xe.py` nhập câu hỏi và ảnh từ `00-input/sources/sathachlaixe/` vào Odoo và tạo một khóa cho mỗi hạng:

| Khóa | Bộ câu | Đề thi | Câu điểm liệt |
|---|---|---|---|
| Ôn thi lý thuyết lái xe hạng A1 | 250 câu | 25 câu, đúng 21, 19 phút | 20 câu |
| Ôn thi lý thuyết lái xe hạng A | 250 câu | 25 câu, đúng 23, 19 phút | 20 câu |
| Ôn thi lý thuyết lái xe hạng B1 | 300 câu | 25 câu, đúng 23, 19 phút | 30 câu |
| Ôn thi lý thuyết lái xe hạng B | 600 câu | 30 câu, đúng 27, 20 phút | 60 câu |
| Ôn thi lý thuyết lái xe hạng C1 | 600 câu | 35 câu, đúng 32, 22 phút | 60 câu |
| Ôn thi lý thuyết lái xe hạng C | 600 câu | 40 câu, đúng 36, 24 phút | 60 câu |
| Ôn thi lý thuyết lái xe hạng D1, D2, D | 600 câu | 45 câu, đúng 41, 26 phút | 60 câu |

Mỗi khóa có bài cấu trúc đề, bài luyện tập, bài ôn câu sai và bài thi thử. Khóa dùng eLearning và Surveys có sẵn, cộng module `survey_answer_review` trong `05-source-code/custom_addons/` cho phần giải thích đáp án và ôn câu sai.

Nguồn số liệu:
- **Câu điểm liệt:** theo phụ lục Công văn 2262/CSGT-P5, ghi sẵn trong script. Không lấy theo app, vì danh sách của app cho hạng A1, A, B1 bị sai.
- **Bộ 250 câu (A1, A) và 300 câu (B1):** ghi sẵn trong script (`BO_CAU_A`, `BO_CAU_B1`), chép từ hai mảng `A_ALL` và `B1_ALL` trong `sathachlaixe/js/pools.js`.
- **Nội dung câu hỏi, đáp án, lời giải thích và ảnh:** đọc từ `sathachlaixe/data/questions.json` và `sathachlaixe/imgs/questions/`. Script chỉ cần hai mục này của sathachlaixe; các file HTML, `css/`, `js/` và các thư mục ảnh khác không dùng tới.
- **Số câu theo chương:** khớp với báo chí dẫn Công văn 2262. Riêng hạng A1, A, B1, câu thứ tư của đề là "kỹ thuật lái xe hoặc cấu tạo sửa chữa", nên hai chương này được gộp làm một phần.

## Cách chạy

Cơ sở dữ liệu phải đang chạy và đã cài ba module `website_slides`, `survey`, `survey_answer_review`. Mở PowerShell:

```powershell
$env:PYTHONUTF8 = "1"
cd "d:\tai-lieu-khoa-hoc\BAC\AI cho BA\Practice\OdooCE test\OdooCE20"
cmd /c ".venv\Scripts\python.exe odoo-bin shell -c %LOCALAPPDATA%\odoo-local\odoo.conf -d streamline_elearning --no-http < ..\05-source-code\scripts\dung_khoa_lai_xe.py"
```

Muốn dựng một vài hạng, đặt thêm `$env:HANG_CAN_DUNG = "A1,B1"` trước khi chạy. Mã hạng là khóa trong bảng `HANG` của script (khóa D1, D2, D có mã `D`).

Nếu khóa đã có, script chỉ bổ sung phần còn thiếu (mã câu hỏi, lời giải thích, bài ôn câu sai) và giữ nguyên kết quả làm bài. Script dừng lại nếu chạy nhầm cơ sở dữ liệu khác với `DB_CHO_PHEP`. Ảnh được nạp một lần và dùng chung cho mọi khóa.

## Khi quy chế thi đổi (từ 1/3/2027)

Sửa `so_cau_dat`, `phut` và `cau_truc` của từng hạng trong `HANG`. Điểm câu điểm liệt và mức đạt được tính lại tự động, với điều kiện mỗi đề vẫn có đúng một câu điểm liệt.

Sửa file không làm thay đổi khóa đã dựng. Muốn áp dụng cho khóa đã có, đổi tên khóa cũ rồi chạy lại để dựng khóa mới.

# Gom các hạng vào một khóa

`gom_khoa_lai_xe.py` dựng khóa **Ôn thi lý thuyết lái xe** gồm 7 hạng (A1, A, B1, B, C1, C, D1/D2/D), mặc định hạng B. Học viên vào khóa thấy hạng đang học và nút "Đổi hạng". Danh sách bài, bài trước/bài sau và phần trăm tiến độ chỉ tính các bài của hạng đang chọn.

Cách làm:
- Cần module `website_slides_track` trong `05-source-code/custom_addons/` (một khóa, nhiều lộ trình). Module không gắn với lái xe: khóa tiếng Anh sau này dùng lại được, chỉ cần đặt "Tên gọi lộ trình" là "Trình độ".
- Script chép các bài của 7 khóa cũ sang khóa mới, gắn hạng cho từng bài và dùng lại đúng các bài thi trong Surveys, không tạo câu hỏi mới.
- 7 khóa cũ được gỡ khỏi website, không bị xóa. Tiến độ học viên đã có ở khóa cũ không chuyển sang khóa mới; kết quả các lần thi vẫn nằm trong Surveys.

Chạy sau `dung_khoa_lai_xe.py`, cùng cách như trên:

```powershell
cmd /c ".venv\Scripts\python.exe odoo-bin shell -c %LOCALAPPDATA%\odoo-local\odoo.conf -d streamline_elearning --no-http < ..\05-source-code\scripts\gom_khoa_lai_xe.py"
```

Script dừng lại nếu khóa gộp đã có. Muốn dựng lại, đổi tên hoặc lưu trữ khóa gộp cũ trước.

Trong phần quản trị, các hạng nằm ở thẻ **Lộ trình** của khóa; mỗi bài có ô **Lộ trình** (để trống là bài chung cho mọi hạng).

# Bản thử Streamline English Departures

`dung_khoa_streamline.py` dựng khóa **Streamline English Departures (bản thử nội bộ)**. Hiện đã có unit 1–50, chia thành các khối 10 unit. Khóa chỉ dùng nội bộ, vì sách và bài nghe thuộc bản quyền Oxford University Press:
- Khóa chỉ hiện với người được mời. Script tự mời tài khoản `hocvien`.
- File nghe và ảnh không để public. Đường dẫn của chúng có mã truy cập, nên chỉ ai xem được bài học mới thấy.

Nguồn, trong `00-input/sources/1st_Steamline english Departures/` (không đưa vào git):
- `noi-dung-uAA-BB.json`, mỗi file là một khối 10 unit (hiện có 01-10 đến 41-50): lời bài, ghi chú ngữ pháp, câu trắc nghiệm (6–7 câu mỗi unit) và lời giải thích. Từ unit 11, lời bài chép theo ảnh trang sách.
  - Lời bài chép theo sách, có đối chiếu file `.lrc` của website `STREAMLINE-ENGLISH`. File `.lrc` có vài chỗ sai, ví dụ unit 4.
  - Câu hỏi do AI soạn nháp, **chưa được giáo viên duyệt**.
- `NN.mp3`: bài nghe. Không có cho unit 3, 20, 40, 53, 60, 68, 70, 76, 78, 80.
- `trang-scan/pageNN.jpg`: ảnh trang sách 6–96 (unit n từ 6 trở đi nằm ở trang n+10), xuất từ PDF ở 110 dpi bằng PyMuPDF.
- Ảnh màu vẽ lại lấy từ `00-input/sources/STREAMLINE-ENGLISH/img/1_NN*.webp` khi website có.

Khóa gồm:

| Phần | Nội dung |
|---|---|
| Unit AA–BB (mỗi khối) | Mỗi unit là một bài viết gồm bài nghe, tranh, lời bài, ngữ pháp và ảnh trang sách. Cuối bài có trắc nghiệm của eLearning (6–7 câu). Học viên phải trả lời đúng hết thì bài mới được tính là đã học. Câu sai hiện lời giải thích |
| Ôn tập unit AA–BB (sau mỗi khối) | Luyện tập tổng hợp: 20 câu, 2 câu mỗi unit, hiện đáp án sau từng câu. Ôn lại câu sai: dùng module `survey_answer_review`. Kiểm tra: bài có chứng nhận, 20 câu, 20 phút, đạt từ 70% |

Khóa loại "training" mở bài ở chế độ toàn màn hình. Ở chế độ này, Odoo không hiện trắc nghiệm ngay dưới bài học mà để thành một mục **Quiz** riêng ngay sau bài, nên học viên dễ bỏ sót. Vì vậy cuối mỗi bài có nút "Làm trắc nghiệm unit N", mở thẳng `?fullscreen=1&quiz=1`.

Làm xong trắc nghiệm, Odoo khóa bài lại; chỉ người soạn khóa mới có nút Reset. Module `05-source-code/custom_addons/website_slides_quiz_retake` thêm nút **Làm lại trắc nghiệm** cho học viên, ở cả trang bài học lẫn chế độ toàn màn hình. Nút này đưa bài về "chưa học", giống nút "Mark To Do" của Odoo. Odoo trừ lại số điểm (karma) bài đó đã cho nhưng vẫn giữ số lần làm, nên mỗi lần làm lại được ít điểm hơn và không cày điểm được. Bài cũng thôi tính là đã học, nên tiến độ khóa giảm cho đến khi làm đúng lại.

Ngày 22/12/2026 đã thử đổi khóa sang loại "documentation" (trắc nghiệm hiện ngay dưới bài), rồi trả lại "training" theo yêu cầu. Loại documentation có ba điểm bất lợi:
- Trang khóa xếp bài theo ngày đăng, không theo thứ tự.
- Mỗi phần chỉ hiện 3 bài.
- Mở bài không tự tính là đã học.

Mỗi câu trắc nghiệm có trong cả bài học lẫn hai bài Khảo sát. Mã câu `SED-Uxx-Qyy` nối các bản này với nhau. Đáp án đúng được rải đều vị trí trong từng unit, và giữ nguyên vị trí khi chạy lại.

Chạy giống các script trên. Cần đã cài `website_slides`, `survey` và `survey_answer_review`:

```powershell
cmd /c ".venv\Scripts\python.exe odoo-bin shell -c %LOCALAPPDATA%\odoo-local\odoo.conf -d streamline_elearning --no-http < ..\05-source-code\scripts\dung_khoa_streamline.py"
```

Chạy lại thì script chỉ thêm vào cuối khóa các khối chưa có (nhận biết theo tên phần `Unit AA–BB`). Khối đã có không bị đụng tới, nên tiến độ học viên được giữ. Muốn thêm unit 51–60 thì tạo `noi-dung-u51-60.json` cùng định dạng rồi chạy lại. Muốn sửa một khối đã dựng thì xóa phần đó (các bài của khối và phần ôn tập) cùng hai bài Khảo sát `Streamline Departures: luyện tập/kiểm tra unit AA–BB`, rồi chạy lại; khối được thêm lại ở cuối khóa nên cần sắp lại thứ tự.

# Bán khóa Streamline English Departures (CR-02)

`ban_khoa_streamline.py` cho khóa Streamline bán giá 10.000 đồng, trả bằng chuyển khoản, kế toán xác nhận đơn thì học viên mới vào học. Script bật phương thức chuyển khoản với tài khoản ngân hàng giả định `0000000000`, tạo sản phẩm khóa học (chưa tính thuế), đổi khóa sang "ghi danh khi thanh toán" và cho mọi người xem, tạo tài khoản kế toán thử `ketoan` và học viên thử `hocvien2`.

Cài trước hai module `website_sale_slides` (có sẵn của Odoo) và `website_sale_slides_no_cod` (trong `custom_addons/`), rồi chạy:

```powershell
$env:PYTHONUTF8 = "1"
cd "d:\tai-lieu-khoa-hoc\BAC\AI cho BA\Practice\OdooCE test\OdooCE20"
cmd /c ".venv\Scripts\python.exe odoo-bin shell -c %LOCALAPPDATA%\odoo-local\odoo.conf -d streamline_elearning --no-http < ..\05-source-code\scripts\ban_khoa_streamline.py"
```

Chạy lại được: sản phẩm, tài khoản ngân hàng và người dùng đã có thì được dùng lại. Không chạy trên hệ thống thật khi chưa giải quyết bản quyền và chưa thay số tài khoản thật (BRD v0.8, CR-02).

# Gỡ trung hòa bản thử và gửi email qua Mailtrap

`streamline_elearning` là bản sao của `streamline_vn` đã bị Odoo trung hòa (neutralize). Vì vậy website hiện dòng "Cơ sở dữ liệu được vô hiệu hóa để kiểm thử", không gửi được email, và hầu hết tác vụ tự động (cron) bị tắt.

`go_trung_hoa_elearning.py` gỡ trung hòa:
- xóa cờ `database.is_neutralized`, và tắt hai view `web.neutralize_banner`, `website.neutralize_ribbon` hiện dòng thông báo,
- xóa máy chủ thư giả "neutralization - disable emails",
- bật hoặc tắt từng cron theo đúng trạng thái của cron cùng mã trong `streamline_vn`. Đã thử trên một bản sao: script bật 24 cron, trong đó có "Mail: Email Queue Manager", và giữ nguyên 3 cron chỉ có ở bản thử.

Nhà cung cấp thanh toán vẫn ở chế độ thử. Script cần `streamline_vn` nằm trên cùng máy chủ PostgreSQL, và chạy lại được.

Trên Codespaces:

```bash
bash .devcontainer/odoo.sh shell streamline_elearning < 05-source-code/scripts/go_trung_hoa_elearning.py
```

Ở máy local:

```powershell
$env:PYTHONUTF8 = "1"
cd "d:\tai-lieu-khoa-hoc\BAC\AI cho BA\Practice\OdooCE test\OdooCE20"
cmd /c ".venv\Scripts\python.exe odoo-bin shell -c %LOCALAPPDATA%\odoo-local\odoo.conf -d streamline_elearning --no-http < ..\05-source-code\scripts\go_trung_hoa_elearning.py"
```

Chạy script khi Odoo đang chạy cũng được, nhưng phải khởi động lại Odoo thì dòng thông báo mới mất.

Khôi phục lại `streamline_elearning` từ bản sao lưu (ví dụ `restore.sh --force`) sẽ đưa bản thử về trạng thái trung hòa. Khi đó chạy lại script.

## Thêm Mailtrap

Mailtrap (Email Testing) nhận mọi email Odoo gửi vào một hộp thư ảo, không email nào tới người thật.

1. Tạo tài khoản ở mailtrap.io, vào **Email Testing → Inboxes → My Inbox → Integration → SMTP**. Ghi lại Host, Port, Username, Password.
2. Trong Odoo (cổng 8070), đăng nhập `admin`, vào **Thiết lập → Thiết lập chung**, phần **Thảo luận**. Bật **Sử dụng Máy chủ email tùy chỉnh**, bấm **Máy chủ gửi Email**, rồi **Mới**. Có thể vào thẳng `/odoo/action-base.action_ir_mail_server_list`.
3. Điền thông tin máy chủ:

   | Ô | Giá trị |
   |---|---|
   | Tên | Mailtrap |
   | Máy chủ SMTP | `sandbox.smtp.mailtrap.io` |
   | Cổng SMTP | `2525`. Nếu không được, thử `587`. Codespaces có thể chặn cổng 25 |
   | Mã hóa Kết nối | TLS (STARTTLS), chỉ mã hóa |
   | Xác thực với | Tên đăng nhập |
   | Tên đăng nhập, Mật khẩu | Lấy ở bước 1. Tự nhập, không dán vào tài liệu hay chat |

4. Bấm **Kiểm tra kết nối**, rồi **Lưu**.
5. Cũng ở **Thiết lập → Thiết lập chung → Thảo luận**, điền **Tên miền bí danh** là `streamline.vn` (gõ tên rồi chọn **Tạo**), rồi **Lưu**. Nếu bỏ qua bước này, những email không có người gửi sẽ báo lỗi "You must either provide a sender address" và không gửi được, ví dụ thông báo thứ hạng, huy hiệu. Khi có tên miền, Odoo gửi các email này từ `notifications@streamline.vn`. Mailtrap nhận mọi địa chỉ gửi nên không cần tên miền thật. Cả `streamline_vn` lẫn bản thử đều chưa đặt mục này.

Khi máy chủ đã chạy, cron "Mail: Email Queue Manager" gửi các email đang chờ. Lúc thử có 8 email: thông báo huy hiệu, hoàn thành khóa, phân công đơn hàng. Muốn gửi ngay thì mở cron đó trong **Thiết lập → Kỹ thuật → Tác vụ đã lên lịch** (cần bật chế độ nhà phát triển) và bấm **Chạy thủ công**.

Để thử, vào `/web/reset_password` và nhập `hocvien`, hoặc vào `/web/signup` tạo tài khoản học viên mới. Email sẽ hiện trong hộp thư Mailtrap. Đường link trong email phải bắt đầu bằng địa chỉ của codespace (`https://...-8070.app.github.dev`). Nếu link là `http://localhost:8069`, đăng nhập `admin` một lần rồi thử lại: Odoo tự cập nhật `web.base.url` khi quản trị viên đăng nhập.

Đã thử toàn bộ quy trình ở máy, trên bản sao khôi phục từ cùng file dump với codespace, với một máy chủ SMTP thử thay cho Mailtrap:
- sau script, dòng thông báo mất ở `/`, `/slides`, `/shop`, `/web/login`;
- "Kiểm tra kết nối" thành công;
- email "Đặt lại mật khẩu" tới đúng `store2@yopmail.com`, người gửi `hello@streamline.vn`;
- cron gửi hết hàng đợi, chỉ trừ một email thiếu người gửi, và email đó gửi được sau khi đặt tên miền bí danh.
