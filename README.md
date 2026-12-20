# Thực hành BA trên Odoo Community 20.0

Bài thực hành phân tích nghiệp vụ (BA) trên Odoo Community 20.0 cho một cửa hàng giả định tên Streamline Store. Repo gồm tài liệu phân tích (BRD, URD, SRS), các module Odoo tự viết, và script dựng khóa học ôn thi lý thuyết lái xe trên eLearning.

## Cấu trúc

| Thư mục / file | Nội dung |
|---|---|
| `custom_addons/streamline_ecommerce_theme/` | Theme website bán hàng: header, footer, trang chủ, trang liên hệ, danh mục và sản phẩm mẫu |
| `custom_addons/survey_answer_review/` | Giải thích đáp án và cho làm lại các câu sai sau khi nộp bài (Surveys) |
| `custom_addons/website_slides_track/` | Một khóa eLearning có nhiều lộ trình (hạng lái xe, trình độ tiếng Anh...) |
| `scripts/` | Script dựng khóa ôn thi lý thuyết lái xe. Xem [scripts/README.md](scripts/README.md) |
| `ReverseEngineering/Input Documents/` | Tài liệu đầu vào: bối cảnh, phỏng vấn, kết quả chạy thử |
| `ReverseEngineering/Document Review Reports/` | Báo cáo đánh giá độ sẵn sàng của đầu vào cho BRD |
| `ReverseEngineering/Output Documents/` | BRD (v0.1 đến v0.6), URD, SRS của dự án AI Course Authoring |
| `TAI-LIEU-BAN-GIAO.md` | Tài liệu bàn giao hệ thống Streamline Store |
| `CLAUDE.md` | Hướng dẫn workspace cho Claude Code |

## Phần không có trong repo

- **Odoo 20.0**: repo không chứa mã nguồn Odoo. Clone từ [github.com/odoo/odoo](https://github.com/odoo/odoo), nhánh `20.0`; bản đã dùng là commit `a84a2d9`. Đặt clone ở thư mục `Source code/`, ngang hàng với `custom_addons/`.
- **sathachlaixe**: bộ câu hỏi và ảnh mà các script đọc vào, lấy từ [github.com/vietgameplay/sathachlaixe](https://github.com/vietgameplay/sathachlaixe). Clone vào thư mục `sathachlaixe/`.
- `odoo.conf` và các file cấu hình chứa mật khẩu.

## Chạy cùng Odoo

Cần Python 3.12 trở lên và PostgreSQL.

```bash
git clone --branch 20.0 --single-branch https://github.com/odoo/odoo.git "Source code"
cd "Source code"
pip install -r requirements.txt
python odoo-bin --addons-path=addons,odoo/addons,../custom_addons -d <db> \
    -i streamline_ecommerce_theme,survey_answer_review,website_slides_track
```

Chạy test của một module:

```bash
python odoo-bin --addons-path=addons,odoo/addons,../custom_addons -d <db> \
    -u website_slides_track --test-tags /website_slides_track --stop-after-init
```
