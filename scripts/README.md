# Dựng các khóa ôn thi lý thuyết lái xe

`dung_khoa_lai_xe.py` nhập câu hỏi và ảnh từ `sathachlaixe/` vào Odoo và tạo một khóa cho mỗi hạng:

| Khóa | Bộ câu | Đề thi | Câu điểm liệt |
|---|---|---|---|
| Ôn thi lý thuyết lái xe hạng A1 | 250 câu | 25 câu, đúng 21, 19 phút | 20 câu |
| Ôn thi lý thuyết lái xe hạng A | 250 câu | 25 câu, đúng 23, 19 phút | 20 câu |
| Ôn thi lý thuyết lái xe hạng B1 | 300 câu | 25 câu, đúng 23, 19 phút | 30 câu |
| Ôn thi lý thuyết lái xe hạng B | 600 câu | 30 câu, đúng 27, 20 phút | 60 câu |
| Ôn thi lý thuyết lái xe hạng C1 | 600 câu | 35 câu, đúng 32, 22 phút | 60 câu |
| Ôn thi lý thuyết lái xe hạng C | 600 câu | 40 câu, đúng 36, 24 phút | 60 câu |
| Ôn thi lý thuyết lái xe hạng D1, D2, D | 600 câu | 45 câu, đúng 41, 26 phút | 60 câu |

Mỗi khóa có bài cấu trúc đề, bài luyện tập, bài ôn câu sai và bài thi thử. Khóa dùng eLearning và Surveys có sẵn, cộng module `survey_answer_review` trong `custom_addons/` cho phần giải thích đáp án và ôn câu sai.

Nguồn số liệu:
- **Câu điểm liệt:** theo phụ lục Công văn 2262/CSGT-P5, ghi sẵn trong script. Không lấy theo app, vì danh sách của app cho hạng A1, A, B1 bị sai.
- **Bộ 250 câu (A1, A) và 300 câu (B1):** đọc từ `sathachlaixe/js/pools.js`.
- **Số câu theo chương:** khớp với báo chí dẫn Công văn 2262. Riêng hạng A1, A, B1, câu thứ tư của đề là "kỹ thuật lái xe hoặc cấu tạo sửa chữa", nên hai chương này được gộp làm một phần.

## Cách chạy

Cơ sở dữ liệu phải đang chạy và đã cài ba module `website_slides`, `survey`, `survey_answer_review`. Mở PowerShell:

```powershell
$env:PYTHONUTF8 = "1"
cd "d:\tai-lieu-khoa-hoc\BAC\AI cho BA\Practice\OdooCE test\Source code"
cmd /c ".venv\Scripts\python.exe odoo-bin shell -c %LOCALAPPDATA%\odoo-local\odoo.conf -d streamline_elearning --no-http < ..\scripts\dung_khoa_lai_xe.py"
```

Muốn dựng một vài hạng, đặt thêm `$env:HANG_CAN_DUNG = "A1,B1"` trước khi chạy. Mã hạng là khóa trong bảng `HANG` của script (khóa D1, D2, D có mã `D`).

Nếu khóa đã có, script chỉ bổ sung phần còn thiếu (mã câu hỏi, lời giải thích, bài ôn câu sai) và giữ nguyên kết quả làm bài. Script dừng lại nếu chạy nhầm cơ sở dữ liệu khác với `DB_CHO_PHEP`. Ảnh được nạp một lần và dùng chung cho mọi khóa.

## Khi quy chế thi đổi (từ 1/3/2027)

Sửa `so_cau_dat`, `phut` và `cau_truc` của từng hạng trong `HANG`. Điểm câu điểm liệt và mức đạt được tính lại tự động, với điều kiện mỗi đề vẫn có đúng một câu điểm liệt.

Sửa file không làm thay đổi khóa đã dựng. Muốn áp dụng cho khóa đã có, đổi tên khóa cũ rồi chạy lại để dựng khóa mới.

# Gom các hạng vào một khóa

`gom_khoa_lai_xe.py` dựng khóa **Ôn thi lý thuyết lái xe** gồm 7 hạng (A1, A, B1, B, C1, C, D1/D2/D), mặc định hạng B. Học viên vào khóa thấy hạng đang học và nút "Đổi hạng". Danh sách bài, bài trước/bài sau và phần trăm tiến độ chỉ tính các bài của hạng đang chọn.

Cách làm:
- Cần module `website_slides_track` trong `custom_addons/` (một khóa, nhiều lộ trình). Module không gắn với lái xe: khóa tiếng Anh sau này dùng lại được, chỉ cần đặt "Tên gọi lộ trình" là "Trình độ".
- Script chép các bài của 7 khóa cũ sang khóa mới, gắn hạng cho từng bài và dùng lại đúng các bài thi trong Surveys, không tạo câu hỏi mới.
- 7 khóa cũ được gỡ khỏi website, không bị xóa. Tiến độ học viên đã có ở khóa cũ không chuyển sang khóa mới; kết quả các lần thi vẫn nằm trong Surveys.

Chạy sau `dung_khoa_lai_xe.py`, cùng cách như trên:

```powershell
cmd /c ".venv\Scripts\python.exe odoo-bin shell -c %LOCALAPPDATA%\odoo-local\odoo.conf -d streamline_elearning --no-http < ..\scripts\gom_khoa_lai_xe.py"
```

Script dừng lại nếu khóa gộp đã có. Muốn dựng lại, đổi tên hoặc lưu trữ khóa gộp cũ trước.

Trong phần quản trị, các hạng nằm ở thẻ **Lộ trình** của khóa; mỗi bài có ô **Lộ trình** (để trống là bài chung cho mọi hạng).
