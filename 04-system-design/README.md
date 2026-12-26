# 04-system-design: Thiết kế hệ thống (Bước 5)

Tài liệu hiện có: [thiết kế hạch toán và thanh toán cho bán sách và khóa học online](course-sales/AccountingDesign_OdooCourseSales_v0.1.md) (có bản `.docx` cùng thư mục). Phần khóa lý thuyết lái xe chưa có tài liệu riêng.

Hệ thống là Odoo Community 20.0, không phải ứng dụng viết mới, nên phần lớn thiết kế là chọn module có sẵn và cấu hình. Hiện các nội dung kỹ thuật đang nằm trong SRS v0.3 (`01-requirements/03-supplementary/`): ràng buộc kỹ thuật, các module viết thêm, phân quyền.

Khi làm bước này, nên tách ra đây:

- Danh sách module Odoo dùng và module viết thêm, cùng phụ thuộc giữa chúng.
- Mô hình dữ liệu của các model viết thêm hoặc mở rộng (`_inherit`).
- Quyết định kiến trúc (ADR), ví dụ: vì sao gom các hạng vào một khóa bằng module `website_slides_track`.

## Bước tiếp theo

→ [05-source-code/](../05-source-code/)
