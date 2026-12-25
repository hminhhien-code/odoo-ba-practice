# 01-requirements: Đặc tả yêu cầu (Bước 1–3)

| Thư mục con | Bước | Bản hiện hành |
|---|---|---|
| [01-brd/](01-brd/) | 1 | `BRD-AI-Course-Authoring-v0.7_VI.md` (+ bản Word): doanh nghiệp cần gì và vì sao |
| [01-brd/decision-papers/](01-brd/decision-papers/) | 1 | Các bản đánh giá gửi sponsor để ra quyết định: gom các hạng vào một khóa (CR-01, nguồn S8), dựng khóa Streamline English Departures |
| [02-product-backlog/](02-product-backlog/) | 2 | `URD-AI-Course-Authoring-v0.2_VI.md`: người dùng cần làm được gì. `use-case/`: sơ đồ use case (PlantUML, PNG, SVG). `UserStories_OdooAICourse_v0.2.md`: 41 user story theo 11 Epic, có tiêu chí chấp nhận |
| [03-supplementary/](03-supplementary/) | 3 | `SRS-AI-Course-Authoring-v0.3_VI.md`: yêu cầu chức năng, phân quyền, quy tắc nghiệp vụ, NFR. `business-workflows/`: quy trình làm khóa học (BPMN). `BangDuyet_OdooAICourse_v0.1.xlsx`: mẫu bảng duyệt câu hỏi |

Mỗi thư mục con có `archive/` chứa các bản cũ (BRD v0.1–v0.6, URD v0.1, SRS v0.1–v0.2).

## Dự án thứ hai: bán khóa học online

Bộ tài liệu này độc lập với khóa ôn thi lý thuyết lái xe ở trên. Các mã BR, RULE và Q của hai dự án không liên quan đến nhau.

| Thư mục | Bản hiện hành |
|---|---|
| [01-brd/course-sales/](01-brd/course-sales/) | `BRD_OdooCourseSales_v0.10.md` (+ bản Word): bán khóa học online như một loại hàng hóa mới của cửa hàng sách |
| [02-product-backlog/course-sales/](02-product-backlog/course-sales/) | `URD_OdooCourseSales_v0.6.md` (+ bản Word): flow, màn hình, ERP giả lập và ERD. `images/`: 6 hình dùng trong URD |

## Đầu vào

- `00-input/*`.

## Quy tắc

- Chuỗi truy vết: nguồn S → BR (BRD) → UR, UC (URD) → US (user story) → FR, BRL, NFR (SRS) → WF (wireframe). Mỗi tài liệu ghi ở phần đầu bảng mã nào là của tài liệu nào.
- Điều không có trong đầu vào thì ghi là giả định, `[Phương án BA]`, `[Cần xác nhận với …]` hoặc hạng mục mở. Không tự đặt ra.
- Ra bản mới: chuyển bản cũ vào `archive/`, giữ nguyên tên file có số phiên bản, và ghi thay đổi ở mục "Kiểm soát tài liệu".

## Bước tiếp theo

→ [03-ui-prototype/](../03-ui-prototype/)
