# Tài liệu Yêu cầu Nghiệp vụ (BRD): Soạn khóa học có AI hỗ trợ trên Odoo

**Phiên bản:** 0.2 | **Trạng thái:** Bản nháp | **Tác giả:** BA Team | **Ngày:** 2026-12-20 | **Sponsor:** Chủ startup `[Cần xác nhận: tên; xem OI-01]`

> *Bản tiếng Việt của `BRD-AI-Course-Authoring-v0.2.md`. Nếu hai bản có chỗ khác nhau, bản tiếng Anh là bản gốc.*

> **Cách đọc bản nháp này.** Nguồn nghiệp vụ duy nhất là ghi chú ý tưởng ban đầu của nhóm khách hàng (S1). Ghi chú này không có ngày, không có tác giả, và chưa có sponsor nào xác nhận. Vì vậy mọi mục tiêu, phạm vi và yêu cầu dưới đây đều là **đề xuất chờ sponsor xác nhận**. Các ký hiệu:
> - `[Cần xác nhận với <vai trò>]`: lấy từ S1 nhưng chưa có quyết định.
> - `[Giả định: …]`: điều BA tự giả định. Mỗi giả định cũng có trong mục 13.
> - `TBD`: giá trị chưa biết. Mỗi TBD có một hạng mục mở ở mục 22.

## 0. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Người duyệt |
|---|---|---|---|---|
| 0.1 | 2026-12-20 | BA Team | Bản nháp đầu tiên từ S1 (theo skill brd-writer, template 12 mục) | Chưa duyệt |
| 0.2 | 2026-12-20 | BA Team | Viết lại theo template 23 mục. Thêm RACI, to-be, phân tích gap, yêu cầu theo từng bên liên quan, kỳ vọng phi chức năng, chi phí/lợi ích, chuyển giao, quản trị và phê duyệt. Chuyển 3 tài liệu bàn giao ra khỏi danh sách BR (sang §4.4). Đưa các khoảng trống của bài đánh giá vào danh sách hạng mục mở. | Chưa duyệt |

**Nguồn sử dụng**

| ID | Nguồn | Ngày | Loại |
|---|---|---|---|
| S1 | `context.md`: "Ý tưởng & yêu cầu ban đầu (chưa xử lý)" | Không ghi ngày (file sửa lần cuối 2026-12-17) | Ghi chú của nhóm khách hàng. **Nguồn nghiệp vụ duy nhất.** Là phát biểu, chưa phải quyết định. |
| S2 | `system-overview.md`: tổng quan Odoo Community 20.0 | 2026-12-11 | Chỉ là thông tin nền về nền tảng |
| S3 | `use-cases.md`: danh mục use case Odoo (dòng eLearning, Surveys) | 2026-12-11 | Chỉ là thông tin nền (mức danh mục, chưa truy vết vào code) |
| S4 | `BRD-Readiness-Review.md`: đánh giá mức sẵn sàng của BRD v0.1 | 2026-12-20 | Đánh giá của BA. Các khoảng trống G-01…G-18 trở thành hạng mục mở ở §22. |

## 1. Tóm tắt điều hành

Một startup nhỏ đang bán hàng online qua shop Odoo của mình. Công ty muốn mở thêm mảng giáo dục: đào tạo và bán khóa học trực tuyến trên chính nền tảng này, dùng hai ứng dụng eLearning và Survey của Odoo (S1 §1). Đội ngũ còn mỏng và chưa có kinh nghiệm đào tạo, nên làm tay từng khóa học sẽ chậm và dễ sai. Làm tay nghĩa là đọc tài liệu gốc, soạn bài giảng, rồi gõ từng câu hỏi và đáp án lên Odoo.

Hướng đề xuất là một quy trình sản xuất gồm ba phần:
- AI soạn nháp dàn bài, bài học và ngân hàng câu hỏi từ tài liệu gốc.
- Giáo viên kiểm duyệt và phê duyệt mọi bản nháp.
- Nội dung đã duyệt được đưa lên nền tảng Odoo hiện có mà không phải gõ lại (S1 §2, §4).

Quy trình cũng phải tuân thủ các luật thi đặc thù, như câu điểm liệt của thi sát hạch lái xe, và các quy định thay đổi theo năm (S1 §3). Lợi ích kỳ vọng là rút ngắn thời gian ra mắt mỗi khóa học và giảm lỗi nội dung, đồng thời tận dụng website và hệ thống bán hàng sẵn có.

**Quyết định cần sponsor đưa ra:**
1. Xác nhận mục tiêu, phạm vi và mức ưu tiên.
2. Cung cấp baseline, ngân sách và hạn chót còn thiếu.
3. Chỉ định các vai trò ký duyệt (§22, OI-01 đến OI-05).

## 2. Bối cảnh và phát biểu vấn đề

**Tình hình hiện tại.** Công ty vận hành shop online trên Odoo, đã có website, khách hàng và quy trình bán hàng (S1 §1). Công ty muốn mở rộng sang đào tạo và bán khóa học trực tuyến trên cùng nền tảng, dùng eLearning và Survey (S1 §1). Công ty muốn có nhiều loại khóa học: ôn thi sát hạch lái xe, tiếng Anh và các khóa kỹ năng ngắn hạn (S1 §3).

**Điểm đau (dự kiến, vì hiện chưa có quy trình làm khóa học):**

| # | Điểm đau | Nguyên nhân gốc | Nguồn |
|---|---|---|---|
| P1 | Làm tay một khóa học tốn rất nhiều thời gian. | Mọi bước (đọc, soạn, gõ câu hỏi lên Odoo) đều làm thủ công. | S1 §1 |
| P2 | Gõ lại bằng tay dễ sinh lỗi. | Câu hỏi và đáp án được chép tay. | S1 §1 |
| P3 | Đội ngũ không thể sản xuất khóa học với quy mô lớn. | Đội mỏng, chưa có kinh nghiệm đào tạo. | S1 §1 |
| P4 | Kết quả thi có thể sai với các kỳ thi chuẩn hóa. | Các kỳ thi như sát hạch lái xe đánh trượt học viên sai 1 câu điểm liệt. Odoo mặc định chỉ chấm theo % `[Cần xác nhận trên hệ thống thật; xem A-06]`. | S1 §3 |
| P5 | Nội dung theo quy định có thể bị lỗi thời. | Các quy định như luật giao thông có thể thay đổi theo năm. | S1 §3 |
| P6 | Khóa tiếng Anh không bao quát đủ bốn kỹ năng. | Odoo mặc định không cho thu âm giọng nói để chấm phát âm, không tự chấm bài tự luận, và chèn âm thanh bất tiện `[Cần xác nhận; xem A-06]`. | S1 §3 |

**Bằng chứng.** Chưa có số liệu. Chưa ai đo một khóa làm tay mất bao lâu hay có bao nhiêu lỗi (OI-02, OI-03).

**Vì sao làm bây giờ.** S1 nêu lý do là mở rộng kinh doanh sang giáo dục. Động lực thương mại (nhu cầu, doanh thu mục tiêu, thời điểm) chưa được nêu (OI-02).

## 3. Mục tiêu nghiệp vụ và thước đo thành công

Mọi mục tiêu đều là đề xuất `[Cần xác nhận với Chủ startup]`.

| ID | Mục tiêu (SMART) | KPI | Baseline (ngày, nguồn) | Target | Hạn | Người chịu trách nhiệm |
|---|---|---|---|---|---|---|
| OBJ-01 | Rút ngắn thời gian ra mắt một khóa học mới. | Số ngày làm việc từ khi nhận tài liệu gốc đến khi khóa học được publish. Định nghĩa "ra mắt" còn phải thống nhất (OI-03). | TBD: chưa làm khóa nào (OI-03) | TBD (OI-03) | TBD (OI-04) | Chủ startup `[Cần xác nhận]` |
| OBJ-02 | Giảm lỗi nội dung đến tay học viên. | Số lỗi nội dung phát hiện trên mỗi khóa sau khi publish. | TBD (OI-03) | TBD (OI-03) | TBD | Trưởng nhóm kiểm duyệt `[Cần xác nhận]` |
| OBJ-03 | Cung cấp nhiều loại khóa học trên nền tảng hiện có. | Số loại khóa học đang chạy (ví dụ lái xe, tiếng Anh, kỹ năng ngắn hạn). | 0 (2026-12-20; mảng kinh doanh mới, S1 §1) | TBD (OI-04) | TBD (OI-04) | Chủ startup `[Cần xác nhận]` |
| OBJ-04 | Bảo đảm có người kiểm tra mọi nội dung AI tạo ra trước khi học viên dùng. | Tỉ lệ bài học và câu hỏi đã publish được người kiểm duyệt phê duyệt. | N/A (quy trình mới) | 100% (từ S1 §4: nội dung được xem lại "trước khi cho học viên học") | Từ khóa học đầu tiên | Trưởng nhóm kiểm duyệt `[Cần xác nhận]` |
| OBJ-05 | Kết quả thi tuân theo luật chấm điểm chính thức. | Tỉ lệ kết quả thi có đạt/trượt khớp với luật chính thức, kể cả câu điểm liệt. | N/A (quy trình mới) | 100% `[Giả định: A-07]` | Từ khóa thi đầu tiên | Trưởng nhóm kiểm duyệt `[Cần xác nhận]` |

## 4. Phạm vi

### 4.1 Trong phạm vi

- **Sản xuất khóa học có AI hỗ trợ:**
  - tóm tắt tài liệu gốc;
  - sắp xếp thành bài học;
  - soạn câu hỏi kèm đáp án đúng (S1 §2).
- **Người kiểm duyệt và phê duyệt** mọi nội dung AI tạo ra trước khi học viên truy cập (S1 §4).
- **Đưa nội dung đã duyệt** lên nền tảng Odoo hiện có qua eLearning và Survey, không gõ lại (S1 §2).
- **Luật thi đặc thù theo từng khóa**, như câu điểm liệt trong thi lái xe (S1 §3).
- **Kiểm tra nội dung theo quy định** đang có hiệu lực, và cập nhật khi quy định thay đổi (S1 §3).
- **Loại khóa học:** ôn thi chuẩn hóa (lái xe là ví dụ đầu tiên), tiếng Anh, khóa kỹ năng ngắn hạn (S1 §3).
- **Nhóm người dùng:** người làm nội dung, người kiểm duyệt hoặc giáo viên, học viên (S1 §2, §4).

### 4.2 Ngoài phạm vi

| Loại trừ | Lý do | Nguồn |
|---|---|---|
| Xây dựng lại website | Đã có, được dùng lại | S1 §2 |
| Xây dựng lại hệ thống bán hàng | Đã có, được dùng lại | S1 §2 |
| Đánh giá kỹ năng Nói tiếng Anh (thu âm, chấm phát âm) trong đợt này | Odoo mặc định không hỗ trợ. S1 chỉ yêu cầu đánh giá và gợi ý hướng phát triển. | S1 §3, §4 `[Cần xác nhận với Chủ startup; OI-06]` |
| Tự động chấm bài viết tự luận tiếng Anh trong đợt này | Như trên | S1 §3, §4 `[Cần xác nhận với Chủ startup; OI-06]` |

**Chưa quyết định:** cấu hình bán khóa học (giá, thanh toán, ghi danh) trên shop hiện có. S1 §1 nhắc đến việc bán khóa học, nhưng S1 §2 loại trừ việc xây lại hệ thống bán hàng (OI-05).

### 4.3 Phân giai đoạn / đợt phát hành

S1 không nêu. Đề xuất `[Giả định: A-08]`:
- **Đợt 1:** một khóa thí điểm, chạy đủ quy trình (AI soạn nháp, kiểm duyệt, publish).
- **Đợt 2:** thêm loại khóa học.
- **Sau đó:** Nghe, Nói, Viết tiếng Anh, tùy kết quả bản đánh giá mức phù hợp (PD-03).

Khóa thí điểm chưa được chọn (OI-05).

### 4.4 Sản phẩm bàn giao của dự án (tài liệu phân tích)

S1 §4 yêu cầu một bộ tài liệu để mọi thành viên hiểu bài toán. Đây là sản phẩm của công việc phân tích, không phải năng lực nghiệp vụ lâu dài, nên được liệt kê ở đây thay vì trong danh sách BR.

| ID | Sản phẩm | Nguồn |
|---|---|---|
| PD-01 | Bức tranh tổng thể: dự án giải quyết chuyện gì cho startup | S1 §4.1 |
| PD-02 | Quy trình phối hợp giữa người làm nội dung, AI và Odoo, gồm các bước và chức năng cần có. Bao gồm luật thi đặc thù và bước kiểm duyệt. | S1 §4.2 |
| PD-03 | Đánh giá mức phù hợp: Odoo làm được tới đâu với từng môn (ví dụ tiếng Anh), kèm gợi ý hướng phát triển | S1 §4.3 |

## 5. Các bên liên quan

Mức ảnh hưởng và cách tham gia là ước tính của BA `[Cần xác nhận với Chủ startup]`.

| Bên liên quan / nhóm | Vai trò | Mối quan tâm | Ảnh hưởng | Cách tham gia |
|---|---|---|---|---|
| Chủ startup | Sponsor và người ra quyết định `[Cần xác nhận; OI-01]` | Mảng doanh thu mới; ra mắt nhanh với đội nhỏ | Cao | Quản lý sát: duyệt mục tiêu, phạm vi, ngân sách; ký duyệt BRD |
| Người làm nội dung | Chuẩn bị nội dung khóa học với AI hỗ trợ | Bớt việc tay, sản xuất nhanh hơn | Trung bình | Tham gia thường xuyên: thiết kế quy trình, thí điểm |
| Người kiểm duyệt / giáo viên (chuyên gia nội dung) | Kiểm tra và phê duyệt bản nháp của AI; chịu trách nhiệm luật thi | Nội dung chính xác, đáng tin cậy | Trung bình | Tham gia thường xuyên: tiêu chí kiểm duyệt, luật chấm điểm |
| Học viên | Học khóa học và làm bài thi | Nội dung chính xác; kết quả công bằng, đúng | Trung bình | Tham vấn: chưa thu thập nhu cầu (OI-09) |
| Bộ phận bán hàng / vận hành shop | Vận hành shop hiện có, nơi khóa học có thể được bán | Khóa học khớp với quy trình bán hàng hiện tại | Trung bình | Tham vấn: phụ thuộc quyết định về việc bán khóa học (OI-05) |
| Người quản trị Odoo | Duy trì nền tảng Odoo hiện có | Nền tảng ổn định, ứng dụng cấu hình đúng | Trung bình | Tham vấn: thông tin nền tảng (OI-14) |
| Thành viên nhóm (tất cả) | Cần hiểu dự án | Hiểu bài toán như nhau | Thấp | Thông báo: PD-01 đến PD-03 |
| BA Team | Viết và duy trì tài liệu yêu cầu | Yêu cầu rõ ràng, được thống nhất | Trung bình | Chịu trách nhiệm BRD này |

### 5.1 RACI cho các quyết định và sản phẩm chính

Đề xuất `[Cần xác nhận với Chủ startup; OI-07]`. R = Thực hiện · A = Chịu trách nhiệm cuối cùng (đúng một) · C = Tham vấn · I = Được thông báo.

| Hoạt động | Chủ startup | Người làm nội dung | Người kiểm duyệt / giáo viên | Người quản trị Odoo | BA Team |
|---|---|---|---|---|---|
| Phê duyệt BRD này | A | C | C | I | R |
| Quyết định mở một khóa học mới | A | C | C | I | I |
| Chuẩn bị tài liệu gốc và bản nháp AI | I | A/R | C | I | I |
| Kiểm tra nội dung theo quy định hiện hành | I | C | A/R | I | I |
| Kiểm duyệt và phê duyệt nội dung | I | C | A/R | I | I |
| Xác định luật chấm điểm cho từng khóa thi | C | I | A/R | C | C |
| Đưa nội dung đã duyệt lên Odoo | I | R `[Cần xác nhận; OI-07]` | C | A `[Cần xác nhận]` | I |
| Publish khóa học cho học viên | A | R | C | C | I |
| Soạn PD-01 đến PD-03 | A | C | C | C | R |

## 6. Hiện trạng (as-is)

**Hiện chưa có quy trình sản xuất khóa học** (S1 §1). Làm baseline, S1 mô tả cách một khóa học *sẽ* được làm tay:

```mermaid
flowchart LR
    A[Người làm nội dung đọc tài liệu gốc] --> B[Soạn bài học bằng tay]
    B --> C[Soạn câu hỏi và đáp án bằng tay]
    C --> D[Gõ từng bài học và câu hỏi lên Odoo]
    D --> E[Khóa học sẵn sàng cho học viên]
```

| Hạng mục | As-is |
|---|---|
| Hệ thống và công cụ | Shop Odoo hiện có (website, khách hàng, bán hàng) (S1 §1). eLearning và Survey được nêu là ứng dụng sẽ dùng. Chưa biết đã cài chưa (OI-14). |
| Khối lượng | Chưa biết: số khóa học, số bài và số câu hỏi mỗi khóa (OI-08) |
| Điểm đau | P1 và P3 ở mọi bước. P2 ở bước C và D. P5 ở bước A, vì tài liệu gốc có thể lỗi thời. Không có bước kiểm duyệt, nên lỗi có thể đến tay học viên. |

## 7. Tương lai (to-be)

Quy trình mục tiêu ở mức nghiệp vụ (S1 §2, §3, §4). Sơ đồ BPMN chi tiết sẽ được làm bằng skill diagramming. Vòng lặp từ chối, các nhánh ngoại lệ và các sự kiện kết thúc vẫn còn mở (OI-17).

```mermaid
flowchart LR
    T([Quyết định mở khóa học mới]) --> A[Người làm nội dung thu thập tài liệu gốc]
    A --> B[AI soạn nháp dàn bài, bài học và ngân hàng câu hỏi]
    B --> C{Môn học theo quy định?}
    C -- Có --> D[Người kiểm duyệt đối chiếu nội dung với quy định hiện hành]
    C -- Không --> E[Người kiểm duyệt xem xét bản nháp]
    D --> E
    E --> F{Đạt?}
    F -- Không --> G[Sửa hoặc soạn lại]
    G --> E
    F -- Có --> H[Nội dung đã duyệt được đưa lên Odoo eLearning / Survey, kèm luật thi riêng của khóa]
    H --> I([Khóa học được publish cho học viên])
```

**Điều gì thay đổi, với ai:**

| Nhóm | Thay đổi |
|---|---|
| Người làm nội dung | Thu thập tài liệu và kiểm tra bản nháp AI, thay vì tự soạn và gõ mọi thứ |
| Người kiểm duyệt | Có một cửa kiểm duyệt chính thức: không gì đến tay học viên nếu chưa được duyệt |
| Học viên | Nhận nội dung đã kiểm duyệt và kết quả thi theo đúng luật chính thức |
| Chủ startup | Ra mắt được nhiều loại khóa học mà không phải tăng nhân sự tương ứng |

## 8. Phân tích gap

| Lĩnh vực | As-is | To-be | Gap | Giải quyết bởi (BR) |
|---|---|---|---|---|
| Cấu trúc khóa học | Làm tay từ tài liệu gốc | AI soạn nháp dàn bài | Cần soạn nháp từ tài liệu gốc | BR-01 |
| Nội dung bài học | Viết tay | AI soạn nháp tóm tắt và bài học | Cần soạn nháp bài học | BR-02 |
| Câu hỏi và đáp án | Soạn và gõ tay | AI soạn nháp ngân hàng câu hỏi | Cần soạn nháp câu hỏi | BR-03 |
| Đưa lên Odoo | Gõ từng mục | Đưa lên không cần gõ lại | Cần đưa lên không gõ lại | BR-04 |
| Kiểm soát chất lượng | Không có bước kiểm duyệt | Mọi mục được duyệt trước khi học viên thấy | Cần cửa kiểm duyệt có bước sửa | BR-05, BR-06 |
| Chấm điểm thi | Chỉ tính trung bình theo % `[Cần xác nhận; A-06]` | Luật riêng từng khóa, kể cả câu điểm liệt | Cần luật đạt/trượt riêng từng khóa | BR-07 |
| Độ chính xác theo quy định | Không kiểm tra | Kiểm tra trước khi publish, cập nhật khi thay đổi | Cần bước kiểm tra quy định và cách cập nhật | BR-08, BR-09 |
| Đa dạng khóa học | Chưa có | Nhiều loại khóa qua một quy trình | Cần một quy trình lặp lại được | BR-10 |
| Kỹ năng tiếng Anh | Chưa có | Đọc, ngữ pháp, trắc nghiệm trước; Nghe sau; Nói và Viết được đánh giá cho tương lai | Nền tảng chỉ hỗ trợ một phần | BR-11 đến BR-14 |

## 9. Yêu cầu nghiệp vụ

Mọi BR có trạng thái **Đề xuất**: mức ưu tiên MoSCoW là đề xuất của BA, chờ sponsor xác nhận (OI-10).

| ID | Yêu cầu | Lý do / mục tiêu | Ưu tiên (MoSCoW) | Nguồn | Trạng thái |
|---|---|---|---|---|---|
| BR-01 | Doanh nghiệp phải soạn được bản nháp dàn bài khóa học, với các bài học theo thứ tự hợp lý, từ tài liệu gốc. | Bỏ việc dựng cấu trúc bằng tay. OBJ-01 | Must | S1 §2 | Đề xuất |
| BR-02 | Doanh nghiệp phải soạn được bản nháp nội dung bài học tóm tắt tài liệu gốc. | Bỏ việc viết tay. OBJ-01 | Must | S1 §2 | Đề xuất |
| BR-03 | Doanh nghiệp phải soạn được bản nháp ngân hàng câu hỏi, kèm đáp án đúng cho từng câu, từ tài liệu gốc. | Bỏ việc soạn câu hỏi bằng tay và lỗi gõ. OBJ-01, OBJ-02 | Must | S1 §2 | Đề xuất |
| BR-04 | Doanh nghiệp phải đưa được bài học và câu hỏi đã duyệt lên eLearning và Survey của Odoo hiện có mà không phải gõ lại. | Ra mắt nhanh hơn, không lỗi sao chép. OBJ-01, OBJ-02 | Must | S1 §2 | Đề xuất |
| BR-05 | Doanh nghiệp phải bảo đảm không nội dung AI nào đến được học viên trước khi người kiểm duyệt phê duyệt. | Chặn lỗi của AI trước khi đến học viên. OBJ-02, OBJ-04 | Must | S1 §4 | Đề xuất |
| BR-06 | Doanh nghiệp phải sửa hoặc loại được nội dung AI trong lúc kiểm duyệt. | Chỉ nội dung chính xác được publish. OBJ-02, OBJ-04 | Must | S1 §4 | Đề xuất |
| BR-07 | Doanh nghiệp phải áp dụng được luật đạt/trượt riêng của từng khóa, kể cả đánh trượt học viên sai một câu điểm liệt bất kể tổng điểm. | Kết quả khớp luật thi chính thức. OBJ-05, OBJ-03 | Must | S1 §3 | Đề xuất |
| BR-08 | Doanh nghiệp phải kiểm tra được nội dung theo quy định đang có hiệu lực trước khi publish. | Học viên không học luật cũ. OBJ-02 | Must | S1 §3 | Đề xuất |
| BR-09 | Doanh nghiệp phải cập nhật được nội dung đã publish khi quy định thay đổi. | Khóa học còn giá trị qua từng năm. OBJ-02 | Must | S1 §3 | Đề xuất |
| BR-10 | Doanh nghiệp phải sản xuất được nhiều loại khóa học (ôn thi chuẩn hóa, tiếng Anh, kỹ năng ngắn hạn) qua cùng một quy trình. | Mở rộng danh mục mà không cần quy trình mới cho mỗi loại. OBJ-03 | Must | S1 §3 | Đề xuất |
| BR-11 | Doanh nghiệp phải cung cấp được bài tập đọc hiểu, ngữ pháp và trắc nghiệm tiếng Anh. | Khóa tiếng Anh ra mắt được với các kỹ năng nền tảng đã hỗ trợ. OBJ-03 | Should | S1 §3 | Đề xuất |
| BR-12 | Doanh nghiệp phải cung cấp được bài nghe tiếng Anh có âm thanh. | Bao quát kỹ năng Nghe. OBJ-03 | Could | S1 §3 | Đề xuất |
| BR-13 | Doanh nghiệp phải đánh giá được kỹ năng nói tiếng Anh của học viên, kể cả phát âm. | Bao quát kỹ năng Nói. OBJ-03 | Won't (đợt này; đánh giá trong PD-03) | S1 §3, §4 | Đề xuất |
| BR-14 | Doanh nghiệp phải đánh giá được bài viết tự luận tiếng Anh của học viên. | Bao quát kỹ năng Viết. OBJ-03 | Won't (đợt này; đánh giá trong PD-03) | S1 §3, §4 | Đề xuất |

## 10. Yêu cầu của các bên liên quan (mức nghiệp vụ)

Nhu cầu của học viên, bộ phận bán hàng và người quản trị Odoo chưa được thu thập (OI-09). Các dòng dưới đây chỉ lấy từ S1, cộng với các giả định đã đánh dấu.

| ID | Nhóm | Nhu cầu | Truy về BR | Ưu tiên | Nguồn |
|---|---|---|---|---|---|
| SR-01 | Người làm nội dung | Đưa tài liệu gốc vào và nhận bản nháp sẵn sàng để kiểm duyệt, không phải tự soạn hay gõ từ đầu. | BR-01, BR-02, BR-03, BR-04 | Must | S1 §2 |
| SR-02 | Người kiểm duyệt / giáo viên | Đối chiếu từng bài học và câu hỏi do AI tạo với tài liệu gốc trước khi phê duyệt. | BR-05, BR-06 | Must | S1 §4 `[Giả định: A-09, việc đối chiếu với tài liệu gốc]` |
| SR-03 | Người kiểm duyệt / giáo viên | Biết khóa học theo quy định đang dựa trên phiên bản quy định nào. | BR-08, BR-09 | Must | S1 §3 `[Giả định: A-09]` |
| SR-04 | Học viên | Nhận kết quả thi theo đúng luật chính thức của kỳ thi mình đang ôn. | BR-07 | Must | S1 §3 |
| SR-05 | Học viên (tiếng Anh) | Luyện đủ bốn kỹ năng tiếng Anh. Nghe, Nói và Viết sẽ có sau. | BR-11, BR-12, BR-13, BR-14 | Should / Could / Won't (theo BR) | S1 §3 |
| SR-06 | Chủ startup | Biết Odoo hỗ trợ từng loại khóa học tới đâu, và cần phát triển gì thêm để lấp khoảng trống, trước khi chọn khóa để ra mắt. | BR-10, BR-11 đến BR-14 (qua PD-03) | Must | S1 §4.3 |

## 11. Chính sách và quy tắc nghiệp vụ (mức nghiệp vụ)

| ID | Chính sách / quy tắc | Căn cứ (văn bản, quy định) | Người chịu trách nhiệm |
|---|---|---|---|
| POL-01 | Không nội dung AI nào được cung cấp cho học viên trước khi người kiểm duyệt phê duyệt. | Quyết định của công ty nêu trong S1 §4 `[Cần xác nhận với Chủ startup]` | Chủ startup |
| POL-02 | Trong các kỳ thi có câu điểm liệt (ví dụ thi lý thuyết lái xe), học viên sai bất kỳ câu điểm liệt nào là trượt, dù mọi câu khác đều đúng. | Quy định sát hạch lái xe đang có hiệu lực. Chưa có văn bản (OI-11). | Người kiểm duyệt / giáo viên |
| POL-03 | Nội dung khóa học theo quy định phải khớp với phiên bản quy định đang có hiệu lực. Quy định có thể thay đổi theo năm. | Quy định áp dụng cho từng môn (OI-11) | Người kiểm duyệt / giáo viên |
| POL-04 | Mỗi khóa thi theo luật chấm điểm chính thức của riêng nó: điểm đạt, số câu, số câu điểm liệt, thời gian. | Quy định chính thức của từng kỳ thi. Giá trị chưa biết (OI-12). | Người kiểm duyệt / giáo viên |

Danh mục quy tắc chi tiết và bảng quyết định nằm trong SRS.

## 12. Kỳ vọng phi chức năng ở mức cao

Đây là kỳ vọng ở mức nghiệp vụ. Giá trị đo được cụ thể nằm trong SRS.

| Lĩnh vực | Kỳ vọng |
|---|---|
| Độ chính xác nội dung | Chính xác quan trọng hơn tốc độ. Mọi mục đã publish đều được kiểm duyệt (POL-01). |
| Pháp lý / bản quyền | Công ty phải có quyền dùng từng tài liệu gốc trong khóa học có thu phí (OI-13). |
| Bảo mật | Tài liệu đưa vào công cụ AI phải nằm trong giới hạn công ty cho phép chia sẻ với loại công cụ này (OI-13). |
| Dữ liệu cá nhân | Dữ liệu học viên phải được xử lý theo luật bảo vệ dữ liệu cá nhân áp dụng cho công ty (OI-13). |
| Lưu vết kiểm duyệt | Doanh nghiệp chỉ ra được ai đã duyệt từng khóa học và khi nào `[Giả định: A-10]`. |
| Ngôn ngữ | Chưa nêu ngôn ngữ khóa học (ví dụ tiếng Việt, tiếng Anh, hay cả hai) (OI-19). |
| Nền tảng | Chạy trên nền tảng Odoo hiện có, không xây lại website hay hệ thống bán hàng (C-02). |

## 13. Giả định

| ID | Giả định | Ảnh hưởng nếu sai | Người xác minh |
|---|---|---|---|
| A-01 | eLearning và Survey cài và dùng được trên nền tảng Odoo hiện có. | Phải đổi hướng tiếp cận cốt lõi. | Người quản trị Odoo (OI-14) |
| A-02 | Người làm nội dung cung cấp được tài liệu gốc ở dạng số mà công cụ AI đọc được. | Thêm công số hóa; OBJ-01 bị đe dọa. | Người làm nội dung (OI-18) |
| A-03 | Công ty có quyền dùng tài liệu gốc trong khóa học thu phí. | Rủi ro pháp lý; phải thay nội dung. | Chủ startup (OI-13) |
| A-04 | Có người kiểm duyệt đủ chuyên môn và kịp thời gian. | Cửa kiểm duyệt thành điểm nghẽn. | Chủ startup (OI-07) |
| A-05 | Có công cụ AI với chi phí chấp nhận được. | Phải làm tay; mất OBJ-01. | Chủ startup (OI-15) |
| A-06 | Các giới hạn của Odoo nêu trong S1 là đúng (chỉ chấm theo %; không thu âm; không chấm tự luận; chèn âm thanh bất tiện). | Gap và ưu tiên của BR-07 và BR-11 đến BR-14 thay đổi. | Người quản trị Odoo / BA Team (OI-14) |
| A-07 | Target của OBJ-05 là 100%, vì kết quả đạt/trượt sai ở một bài thi mô phỏng thi chính thức là không chấp nhận được. | Phải đặt lại target. | Trưởng nhóm kiểm duyệt (OI-03) |
| A-08 | Triển khai theo giai đoạn: khóa thí điểm trước, sau đó thêm loại khóa, rồi đến các khoảng trống tiếng Anh. | Phạm vi và kế hoạch thay đổi. | Chủ startup (OI-05) |
| A-09 | Người kiểm duyệt cần thấy tài liệu gốc và phiên bản quy định đằng sau từng mục để duyệt đúng. | SR-02 và SR-03 thay đổi. | Người kiểm duyệt / giáo viên (OI-17) |
| A-10 | Doanh nghiệp muốn lưu lại ai đã duyệt từng khóa học và khi nào. | Bỏ yêu cầu phi chức năng này. | Chủ startup (OI-13) |

## 14. Ràng buộc

| ID | Ràng buộc | Nguồn |
|---|---|---|
| C-01 | Đội nhỏ, chưa có kinh nghiệm đào tạo. | S1 §1 |
| C-02 | Website và hệ thống bán hàng hiện có được dùng lại, không xây lại. | S1 §2 |
| C-03 | Khóa học được triển khai trên nền tảng Odoo hiện có với eLearning và Survey `[Cần xác nhận với Chủ startup rằng đây là ràng buộc cứng]`. | S1 §1, §2 |
| C-04 | Odoo mặc định chỉ chấm bài theo % `[Cần xác nhận; A-06]`. | S1 §3 |
| C-05 | Odoo mặc định không thu âm, không chấm tự luận, và xử lý âm thanh bất tiện `[Cần xác nhận; A-06]`. | S1 §3 |
| C-06 | Quy định làm nền cho một số khóa học có thể thay đổi theo năm. | S1 §3 |
| C-07 | Ngân sách: TBD. | OI-04 |
| C-08 | Hạn chót: TBD. | OI-04 |

## 15. Phụ thuộc

| ID | Phụ thuộc | Loại (nội bộ/bên ngoài) | Người phụ trách | Cần có trước |
|---|---|---|---|---|
| D-01 | Nền tảng Odoo hiện có (website, khách hàng, bán hàng) | Nội bộ | Người quản trị Odoo | Đợt 1 |
| D-02 | Công cụ AI để soạn nháp. S1 nêu Claude Code hoặc file import là các lựa chọn. | Bên ngoài | Chủ startup | Đợt 1 |
| D-03 | Thời gian của người kiểm duyệt / chuyên gia nội dung | Nội bộ hoặc bên ngoài (OI-07) | Chủ startup | Đợt 1 |
| D-04 | Văn bản quy định chính thức, cập nhật, cho các môn theo quy định | Bên ngoài | Người kiểm duyệt / giáo viên | Trước khóa theo quy định đầu tiên |
| D-05 | Tài liệu gốc cho từng khóa học, kèm quyền sử dụng | Nội bộ hoặc bên ngoài | Người làm nội dung | Mỗi khóa học |

## 16. Rủi ro

Khả năng xảy ra là ước tính của BA `[Cần xác nhận với Chủ startup; OI-16]`.

| ID | Rủi ro | Khả năng | Ảnh hưởng | Giảm thiểu | Người phụ trách |
|---|---|---|---|---|---|
| R-01 | AI tạo sai bài học, câu hỏi hoặc đáp án. | Cao | Cao | Bắt buộc kiểm duyệt trước khi publish (POL-01, BR-05, BR-06) | Trưởng nhóm kiểm duyệt |
| R-02 | Nội dung thi theo quy định đã lỗi thời. | Trung bình | Cao | Kiểm tra quy định trước khi publish; có người được giao theo dõi thay đổi (BR-08, BR-09, OI-11) | Người kiểm duyệt / giáo viên |
| R-03 | Cách chấm mặc định theo % cho kết quả đạt/trượt sai với bài thi có câu điểm liệt. | Cao | Cao | Xác định và kiểm thử luật của từng khóa trước khi ra mắt (BR-07, OI-12) | Người kiểm duyệt / giáo viên |
| R-04 | Thiếu người kiểm duyệt làm chậm việc publish và triệt tiêu thời gian tiết kiệm được. | Trung bình | Trung bình | Chỉ định người kiểm duyệt và lập kế hoạch năng lực (OI-07) | Chủ startup |
| R-05 | Khoảng trống Nghe, Nói, Viết tiếng Anh làm giảm giá trị khóa tiếng Anh. | Cao | Trung bình | Ra mắt với các kỹ năng đã hỗ trợ; lên kế hoạch cho khoảng trống từ PD-03 (BR-11 đến BR-14) | Chủ startup |
| R-06 | Dùng tài liệu gốc khi không có quyền. | Trung bình | Trung bình | Xác nhận quyền trước khi sản xuất (OI-13) | Chủ startup |
| R-07 | Không chứng minh được mục tiêu, vì không có baseline. | Cao | Trung bình | Đo khóa thí điểm từ đầu đến cuối (OI-03) | BA Team |

## 17. Tóm tắt chi phí / lợi ích

S1 không có số liệu. Không có con số nào được bịa ra ở đây.

| Hạng mục | Nội dung |
|---|---|
| Lợi ích kỳ vọng | **Hữu hình:** giảm thời gian làm mỗi khóa (OBJ-01); giảm lỗi (OBJ-02); mảng doanh thu mới từ bán khóa học (S1 §1). **Vô hình:** tận dụng nền tảng và tệp khách hàng hiện có (S1 §1, §2); đội ngũ bước vào giáo dục dù chưa có kinh nghiệm đào tạo. |
| Các loại chi phí (số tiền TBD) | Chi phí dùng công cụ AI; thời gian của người kiểm duyệt hoặc chuyên gia nội dung; cấu hình và quản trị Odoo; phát triển thêm sau này để lấp khoảng trống tiếng Anh (PD-03). |
| Thời gian hoàn vốn | TBD (OI-04) |
| Các phương án đã xem xét | (a) Làm tay hoàn toàn trên Odoo: phương án gốc bị loại, vì chậm và dễ sai (S1 §1). (b) AI soạn nháp, người kiểm duyệt, trên Odoo hiện có: phương án đề xuất (S1 §2). Không xem xét nền tảng khác, vì S1 chọn Odoo hiện có làm nền tảng (C-03). |

## 18. Yêu cầu chuyển giao (mức cao)

| Lĩnh vực | Yêu cầu |
|---|---|
| Chuyển đổi dữ liệu | Không có. Hiện chưa có dữ liệu khóa học. |
| Đào tạo và quản lý thay đổi | Người làm nội dung và người kiểm duyệt cần được đào tạo về quy trình sản xuất: dùng công cụ AI, cửa kiểm duyệt, và cách đưa nội dung lên Odoo `[Giả định: A-08]`. |
| Triển khai | Khóa thí điểm trước, sau đó thêm loại khóa (A-08, OI-05). |
| Hỗ trợ sau khi ra mắt | Ai trả lời câu hỏi của học viên, và ai cập nhật khóa học khi quy định thay đổi: TBD (OI-07). |

## 19. Tiêu chí thành công và hiện thực hóa lợi ích

| Hạng mục | Nội dung |
|---|---|
| Khi nào | Khi kết thúc khóa thí điểm, sau đó với mỗi khóa mới `[Giả định: A-08]` |
| Đo gì | KPI của OBJ-01 đến OBJ-05, so với baseline và target được xác nhận ở OI-03 và OI-04 |
| Ai báo cáo | Người làm nội dung (thời gian ra mắt); trưởng nhóm kiểm duyệt (lỗi, tỉ lệ kiểm duyệt, độ đúng của chấm điểm); chủ startup (số loại khóa học) `[Cần xác nhận; OI-07]` |
| Điểm quyết định | Sau khóa thí điểm, chủ startup quyết định có mở rộng sang thêm loại khóa hay không `[Cần xác nhận]`. |

## 20. Quản trị

| Hạng mục | Nội dung |
|---|---|
| Ký duyệt | Chủ startup (sponsor) phê duyệt BRD. Trưởng nhóm kiểm duyệt được tham vấn về nội dung và luật thi. Tên người: TBD (OI-01). |
| Kiểm soát thay đổi | Thay đổi về phạm vi, mục tiêu hoặc BR sau khi ký duyệt được gửi cho BA Team. BA Team ghi nhận ảnh hưởng. Sponsor quyết định. |
| Phương pháp ưu tiên | MoSCoW, do BA Team đề xuất và sponsor xác nhận (OI-10). |

## 21. Thuật ngữ

| Thuật ngữ | Định nghĩa | Nguồn |
|---|---|---|
| Odoo | Nền tảng phần mềm quản trị doanh nghiệp startup đang dùng cho website, khách hàng và bán hàng | S1 §1, S2 |
| eLearning | Ứng dụng Odoo để đăng khóa học trực tuyến gồm nhiều bài học | S1 §1, S3 |
| Survey | Ứng dụng Odoo cho quiz, bài kiểm tra và chứng chỉ | S1 §1, S3 |
| Tài liệu gốc | Tài liệu ban đầu để làm khóa học (ví dụ văn bản luật, giáo trình) | S1 §2 |
| Người làm nội dung | Thành viên chuẩn bị nội dung khóa học từ tài liệu gốc với AI hỗ trợ | S1 §2 |
| Người kiểm duyệt / giáo viên | Người kiểm tra và phê duyệt nội dung AI tạo ra trước khi học viên thấy | S1 §4 |
| Ngân hàng câu hỏi | Bộ câu hỏi và đáp án đúng dùng cho quiz và bài thi của khóa học | S1 §2 |
| Câu điểm liệt (*critical question*) | Câu hỏi mà trả lời sai là trượt, bất kể tổng điểm | S1 §3 |
| Kỳ thi chuẩn hóa | Kỳ thi có luật chính thức cố định, như thi lý thuyết lái xe | S1 §3 |
| Ra mắt (khóa học) | **Chưa định nghĩa.** Là lúc publish, hay lúc bán được khóa đầu tiên (OI-03) | S1 §2 |
| Đạt kiểm duyệt (nội dung) | **Chưa định nghĩa.** Tiêu chí còn mở (OI-17) | — |
| Khóa kỹ năng ngắn hạn | **Chưa định nghĩa.** (OI-20) | S1 §3 |
| MoSCoW | Thang ưu tiên: Must (bắt buộc), Should (nên có), Could (có thể có), Won't (chưa làm lần này) | Thực hành BA |

## 22. Hạng mục mở

Lấy từ bài đánh giá mức sẵn sàng (S4, khoảng trống G-01…G-18), cộng các hạng mục mới trong v0.2. Hạn được ghi theo mốc tương đối, vì chưa có ngày nào của dự án.

| ID | Câu hỏi / khoảng trống | Người trả lời | Hạn | Chặn |
|---|---|---|---|---|
| OI-01 | Ai là sponsor? Ai review và ai ký duyệt BRD này, theo quy trình nào? (G-01) | Chủ startup | Buổi phỏng vấn sponsor | §0, §20, §23 (ký duyệt) |
| OI-02 | Đã làm tay khóa học nào chưa? Điều gì thúc đẩy việc mở mảng giáo dục lúc này (nhu cầu, doanh thu mục tiêu)? (G-02) | Chủ startup | Buổi phỏng vấn sponsor | §2 |
| OI-03 | Định nghĩa "ra mắt". Baseline và target cho OBJ-01, OBJ-02 và OBJ-05, mức lỗi chấp nhận được, và thời gian từng bước. (G-03) | Chủ startup, trưởng nhóm kiểm duyệt | Buổi phỏng vấn sponsor; sau đó đo khóa thí điểm | §3, §19 |
| OI-04 | Ngân sách, hạn chót, tình trạng vốn, doanh thu kỳ vọng, và số loại khóa mong muốn đến khi nào. (G-03, G-13) | Chủ startup | Buổi phỏng vấn sponsor | §3, §14, §17 |
| OI-05 | Cấu hình bán khóa học (giá, thanh toán, ghi danh) có thuộc phạm vi không? Khóa thí điểm là khóa nào? Phân giai đoạn ở §4.3 có được xác nhận không? (G-04) | Chủ startup | Buổi phỏng vấn sponsor | §4 |
| OI-06 | Xác nhận Won't cho Nói và Viết tiếng Anh trong đợt này, và Could cho Nghe. (G-04) | Chủ startup | Buổi phỏng vấn sponsor | §4.2, BR-12 đến BR-14 |
| OI-07 | Ai làm nội dung và ai kiểm duyệt (nội bộ hay bên ngoài), mỗi người có bao nhiêu thời gian? Ai đưa nội dung lên Odoo? Ai hỗ trợ học viên? Xác nhận RACI. (G-05) | Chủ startup | Buổi phỏng vấn sponsor, sau đó workshop RACI | §5.1, §18 |
| OI-08 | Khối lượng: số khóa dự kiến, số bài và số câu hỏi mỗi khóa. Công cụ soạn nội dung hiện tại (nếu có). (G-06) | Người làm nội dung | Workshop quy trình | §6 |
| OI-09 | Nhu cầu của học viên (thiết bị, chứng chỉ, giải thích đáp án), bộ phận bán hàng / vận hành shop và người quản trị Odoo. (G-09) | Chủ startup, bán hàng, học viên | Khảo sát và phỏng vấn | §10 |
| OI-10 | Xác nhận mức ưu tiên MoSCoW và người chịu trách nhiệm của từng BR. (G-08) | Chủ startup | Buổi phỏng vấn sponsor | §9 |
| OI-11 | Quy định sát hạch lái xe nào đang có hiệu lực? Có văn bản thay thế sắp áp dụng không? Một phân tích trước đây trong workspace ghi nhận thay đổi có hiệu lực từ 2027-03-01, cần xác nhận. Ai theo dõi thay đổi? (G-10) | Người kiểm duyệt / giáo viên | Trước khóa theo quy định đầu tiên | POL-02, POL-03, BR-08, BR-09 |
| OI-12 | Luật chấm điểm đầy đủ cho từng khóa thi: điểm đạt, số câu, số câu điểm liệt, thời gian. Luật cho khóa tiếng Anh và khóa kỹ năng. (G-10) | Người kiểm duyệt / giáo viên | Buổi làm việc về luật chấm điểm | POL-04, BR-07 |
| OI-13 | Quyền dùng tài liệu gốc; tài liệu nào được đưa vào công cụ AI; luật dữ liệu cá nhân nào áp dụng cho dữ liệu học viên; có cần lưu vết phê duyệt không. (G-12) | Chủ startup | Buổi phỏng vấn sponsor | §12, A-03, A-10 |
| OI-14 | Edition và phiên bản Odoo; eLearning và Survey đã cài chưa; kiểm chứng các giới hạn mặc định nêu trong S1 trên hệ thống thật. (G-14) | Người quản trị Odoo | Trước khi lập kế hoạch đợt 1 | A-01, A-06, C-04, C-05 |
| OI-15 | Dùng công cụ AI nào, chi phí bao nhiêu? (G-14) | Chủ startup | Trước khi lập kế hoạch đợt 1 | D-02, §17 |
| OI-16 | Sponsor thấy những rủi ro nào lớn nhất; xác nhận khả năng xảy ra và người phụ trách. (G-15) | Chủ startup | Buổi phỏng vấn sponsor | §16 |
| OI-17 | Tiêu chí "đạt kiểm duyệt", vòng lặp từ chối (AI soạn lại hay người sửa tay, tối đa mấy vòng), xử lý khi quy định đổi sau khi publish, và người thay khi người kiểm duyệt vắng. (G-17) | Người kiểm duyệt / giáo viên | Workshop quy trình | §7, BR-05, BR-06, BR-09 |
| OI-18 | Định dạng tài liệu gốc; bộ tài liệu mẫu cho khóa thí điểm. (G-18) | Người làm nội dung | Trước khóa thí điểm | A-02 |
| OI-19 | Ngôn ngữ khóa học: tiếng Việt, tiếng Anh, hay cả hai. (mới) | Chủ startup | Buổi phỏng vấn sponsor | §12 |
| OI-20 | Định nghĩa "khóa kỹ năng ngắn hạn" và cho ví dụ. (G-16, mới) | Chủ startup | Buổi phỏng vấn sponsor | §21, BR-10 |

## 23. Phê duyệt

| Họ tên | Vai trò | Quyết định (Phê duyệt / Phê duyệt có góp ý / Từ chối) | Ngày | Chữ ký |
|---|---|---|---|---|
| TBD (OI-01) | Chủ startup (sponsor) | | | |
| TBD (OI-01) | Trưởng nhóm kiểm duyệt / giáo viên (tham vấn về nội dung và luật thi) | | | |
| BA Team | Tác giả | n/a | 2026-12-20 | |

---

## Phụ lục A: Truy vết (OBJ → BR → SR)

| Mục tiêu | Yêu cầu nghiệp vụ | Yêu cầu của các bên liên quan |
|---|---|---|
| OBJ-01 Thời gian ra mắt | BR-01, BR-02, BR-03, BR-04 | SR-01 |
| OBJ-02 Lỗi nội dung | BR-03, BR-04, BR-05, BR-06, BR-08, BR-09 | SR-01, SR-02, SR-03 |
| OBJ-03 Loại khóa học | BR-07, BR-10, BR-11, BR-12, BR-13, BR-14 | SR-05, SR-06 |
| OBJ-04 Tỉ lệ kiểm duyệt | BR-05, BR-06 | SR-02 |
| OBJ-05 Kết quả thi đúng | BR-07 | SR-04 |
