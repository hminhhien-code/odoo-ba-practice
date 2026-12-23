# Thực hành BA trên Odoo Community 20.0

Bài thực hành phân tích nghiệp vụ (BA) trên Odoo Community 20.0 cho một cửa hàng giả định tên Streamline Store. Dự án chính là **khóa ôn thi lý thuyết lái xe trên Odoo, có AI hỗ trợ soạn nội dung** (AI Course Authoring).

Repo được sắp xếp theo các bước của Spec-Driven Development (SDD), giống project mẫu của giảng viên (`Spec-Driven-Development/`): mỗi bước tạo ra một bộ đặc tả, và bước sau chỉ dựa trên đặc tả của bước trước.

## 1. Các bước

```mermaid
flowchart LR
    S0[Bước 0<br/>Đầu vào<br/><i>00-input</i>] --> S1[Bước 1<br/>BRD<br/><i>01-requirements/01-brd</i>]
    S1 --> S2[Bước 2<br/>URD, use case, user story<br/><i>01-requirements/02-product-backlog</i>]
    S2 --> S3[Bước 3<br/>SRS, BPMN, bảng duyệt<br/><i>01-requirements/03-supplementary</i>]
    DS[(Giao diện Odoo<br/><i>02-design-system</i>)] --> S4
    S2 --> S4[Bước 4<br/>Wireframe<br/><i>03-ui-prototype</i>]
    S3 --> S4
    S3 --> S5[Bước 5<br/>Thiết kế hệ thống<br/><i>04-system-design</i>]
    S4 --> S5
    S5 --> S6[Bước 6<br/>Module Odoo, script<br/><i>05-source-code</i>]
    S6 --> S7[Bước 7<br/>Kiểm tra<br/><i>06-verification</i>]
    S7 -. khoảng trống .-> S1
```

| Bước | Thư mục | Bản hiện hành | Tình trạng |
|---|---|---|---|
| 0 | [00-input/](00-input/) | Ghi chú ý tưởng, phỏng vấn sponsor và người kiểm duyệt, kết quả bản thử, tài liệu kick-off | Đủ để viết BRD (đánh giá lần 2) |
| 1 | [01-requirements/01-brd/](01-requirements/01-brd/) | BRD v0.7 | Bản nháp, chờ góp ý vòng 1 |
| 2 | [01-requirements/02-product-backlog/](01-requirements/02-product-backlog/) | URD v0.2, sơ đồ use case, User Stories v0.2 (41 story) | Bản nháp |
| 3 | [01-requirements/03-supplementary/](01-requirements/03-supplementary/) | SRS v0.3, quy trình BPMN, bảng duyệt câu hỏi | Bản nháp |
| – | [02-design-system/](02-design-system/) | Dùng giao diện có sẵn của Odoo và theme của shop | Không cần làm riêng |
| 4 | [03-ui-prototype/](03-ui-prototype/) | Wireframe v0.1 (4 màn hình còn thiếu) | Bản nháp |
| 5 | [04-system-design/](04-system-design/) | Chưa có tài liệu riêng; phần kỹ thuật đang nằm trong SRS | Chưa làm |
| 6 | [05-source-code/](05-source-code/) | 4 module trong `custom_addons/`, 3 script dựng khóa | Chạy trên bản thử |
| 7 | [06-verification/](06-verification/) | Các báo cáo đánh giá độ sẵn sàng của đầu vào cho BRD | Mới có báo cáo bước 0 |

Mỗi thư mục có `README.md` nói rõ trong đó có gì. Bản cũ của từng tài liệu nằm trong thư mục `archive/` của bước đó.

## 2. Thư mục khác

| Thư mục / file | Nội dung |
|---|---|
| [docs/TAI-LIEU-BAN-GIAO.md](docs/TAI-LIEU-BAN-GIAO.md) | Tài liệu bàn giao hệ thống Streamline Store: cách chạy, sao lưu, các khóa học đã dựng |
| `docs/exports/` | Gói file Word gửi cho người duyệt |
| `CLAUDE.md` | Hướng dẫn workspace cho Claude Code |
| `OdooCE20/` | Mã nguồn Odoo 20.0, không có trong repo (xem mục 3) |
| `Spec-Driven-Development/` | Project mẫu của giảng viên, chỉ để tham khảo, không có trong repo |

## 3. Phần không có trong repo

- **Odoo 20.0**: clone từ [github.com/odoo/odoo](https://github.com/odoo/odoo), nhánh `20.0`; bản đã dùng là commit `a84a2d9`. Đặt clone ở thư mục `OdooCE20/` tại gốc repo. Các tài liệu viết trước ngày 22/12/2026 (BRD, SRS, báo cáo đánh giá, tài liệu đầu vào) gọi thư mục này là `Source code/`.
- **Nguồn bên ngoài** trong `00-input/sources/`:
  - `1st_Steamline english Departures/` và `STREAMLINE-ENGLISH/`: sách, bài nghe và dữ liệu website Streamline. Bản quyền của Oxford University Press, chỉ dùng nội bộ.
  - `600-cau-hoi-sat-hach.pdf`: bộ câu hỏi chính thức.
- `odoo.conf` và các file cấu hình chứa mật khẩu.

`00-input/sources/sathachlaixe/` **có trong repo**, nhưng chỉ giữ phần script cần: `data/` (câu hỏi, đáp án, lời giải thích) và `imgs/questions/` (ảnh câu hỏi). Dữ liệu lấy từ [github.com/vietgameplay/sathachlaixe](https://github.com/vietgameplay/sathachlaixe), commit `da65a76`. Repo gốc không có giấy phép, nên quyền sử dụng lại chưa được làm rõ.

## 4. Chạy cùng Odoo

Cần Python 3.12 trở lên và PostgreSQL.

```bash
git clone --branch 20.0 --single-branch https://github.com/odoo/odoo.git "OdooCE20"
cd "OdooCE20"
pip install -r requirements.txt
python odoo-bin --addons-path=addons,odoo/addons,../05-source-code/custom_addons -d <db> \
    -i streamline_ecommerce_theme,survey_answer_review,website_slides_track,website_slides_quiz_retake
```

Chạy test của một module:

```bash
python odoo-bin --addons-path=addons,odoo/addons,../05-source-code/custom_addons -d <db> \
    -u website_slides_track --test-tags /website_slides_track --stop-after-init
```

Cách chạy các script dựng khóa: [05-source-code/scripts/README.md](05-source-code/scripts/README.md).

Chạy trên GitHub Codespaces (Odoo, PostgreSQL và dữ liệu khôi phục từ bản sao lưu local): [.devcontainer/README.md](.devcontainer/README.md).
