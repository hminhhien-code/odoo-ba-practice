# 05-source-code: Mã nguồn (Bước 6)

Mã nguồn gốc của Odoo 20.0 nằm ở `OdooCE20/` tại gốc repo, không có trong git và **không sửa**. Mọi phần viết thêm nằm ở đây.

| Thư mục | Nội dung |
|---|---|
| `custom_addons/streamline_ecommerce_theme/` | Theme website bán hàng: header, footer, trang chủ, trang liên hệ, danh mục và sản phẩm mẫu |
| `custom_addons/survey_answer_review/` | Giải thích đáp án và cho làm lại các câu sai sau khi nộp bài (Surveys) |
| `custom_addons/website_slides_track/` | Một khóa eLearning có nhiều lộ trình (hạng lái xe, trình độ tiếng Anh…) |
| `custom_addons/website_slides_quiz_retake/` | Cho học viên làm lại trắc nghiệm của bài học |
| `custom_addons/course_sale_accounting/` | Hạch toán đơn sách và khóa học online: phân bổ doanh thu khóa học, xác nhận tiền chuyển khoản và COD, hoàn tiền, đối soát cổng thanh toán, bảng cân đối phát sinh. Dựng bản chạy thử: [scripts/ke_toan/](scripts/ke_toan/README.md) |
| `scripts/` | Script dựng khóa ôn thi lý thuyết lái xe và khóa Streamline English Departures. Xem [scripts/README.md](scripts/README.md) |

## Chạy

Chạy từ `OdooCE20/`, thêm `../05-source-code/custom_addons` vào `--addons-path` (hoặc `addons_path` trong `odoo.conf`). Lệnh đầy đủ: `README.md` ở gốc repo.

Script đọc nguồn từ `../00-input/sources/` (tính từ `OdooCE20/`).

## Bước tiếp theo

→ [06-verification/](../06-verification/)
