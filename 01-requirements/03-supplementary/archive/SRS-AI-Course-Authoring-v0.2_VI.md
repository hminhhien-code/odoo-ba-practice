# Đặc tả Yêu cầu Phần mềm (SRS): Khóa ôn thi lý thuyết lái xe trên Odoo, có AI hỗ trợ soạn nội dung

**Phiên bản:** 0.2 | **Trạng thái:** Bản nháp, chờ góp ý | **Tác giả:** BA Team | **Ngày:** 2026-12-22

> **Cách đọc.** BRD v0.7 nói doanh nghiệp cần gì, URD v0.2 nói người dùng cần làm được gì. SRS này nói **hệ thống phải làm gì và làm tốt tới mức nào**, đủ để anh Khôi cấu hình, lập trình viên viết module, và người kiểm thử viết kịch bản.
>
> Ký hiệu:
> - **[Bản thử: đạt]**: đã chạy đúng trên `streamline_elearning` ngày 20/12/2026, có kiểm thử tự động hoặc kiểm tra tay.
> - **[Bản thử: chưa]**: chưa làm hoặc chưa thử.
> - `[Đề xuất của BA]`: con số hoặc cách làm BA đề xuất, chưa ai xác nhận.
> - `[Phương án BA]`: cách làm tạm do BA chọn ngày 22/12/2026, chưa có người xác nhận. Câu hỏi liên quan vẫn mở.
> - `[Cần kiểm chứng]`: chưa thử được trên Odoo.
> - Ưu tiên theo MoSCoW, lấy theo yêu cầu người dùng (UR) mà yêu cầu phần mềm đáp ứng.
> - Các yêu cầu thuộc CR-01 (một khóa nhiều hạng) còn chờ anh Nam duyệt phần phạm vi.

## 0. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Người duyệt |
|---|---|---|---|---|
| 0.1 | 2026-12-20 | BA Team | Bản đầu tiên, viết từ BRD v0.6, URD v0.1 và bản thử | Chưa duyệt |
| 0.2 | 2026-12-22 | BA Team | - Thêm FR-RES-04 (hiện đúng hình) cho UR-22, BR-03. <br>- Nâng FR-PRG-01 đến 03 từ S lên M cho khớp BR-19. <br>- OI-SRS-05: thêm câu nối. <br>- Thêm mục 4.5 (trạng thái câu hỏi) và mục 6.1 (wireframe). <br>- Bảng 5.2: thêm cột lời giải thích viết lại. <br>- Ghi phương án BA cho FR-EXM-06, FR-RES-01, FR-RPT | Chưa duyệt |

**Tài liệu liên quan:** `BRD-AI-Course-Authoring-v0.7_VI.md`, `URD-AI-Course-Authoring-v0.2_VI.md`, `odoo-system-and-pilot-results.md` (S6), `content-expert-interview.md` (S5), `scripts/README.md`, mã nguồn trong `custom_addons/`.

## 1. Giới thiệu

### 1.1 Mục đích và phạm vi

Đặc tả phần mềm cho đợt 1: khóa **Ôn thi lý thuyết lái xe**, 7 hạng (A1, A, B1, B, C1, C, D1/D2/D), miễn phí, chạy trên Odoo Community 20.0 của shop. Gồm:
- phần học viên dùng trên website;
- phần đội ngũ dùng để soạn, duyệt, nhập và cập nhật nội dung;
- báo cáo tuần.

Không gồm: thanh toán, chứng chỉ, ứng dụng di động, thi thực hành (BRD 4.2).

### 1.2 Định nghĩa

Dùng thuật ngữ của BRD mục 21 và URD mục 1.3. Thêm các thuật ngữ kỹ thuật:

| Thuật ngữ | Nghĩa |
|---|---|
| Khóa (course) | Bản ghi `slide.channel` của eLearning |
| Bài (slide) | Bản ghi `slide.slide`; mục (section) là `slide.slide` có `is_category = True` |
| Lộ trình (track) | Bản ghi `slide.channel.track` của module `website_slides_track`; mỗi hạng là một lộ trình |
| Bài khảo sát (survey) | Bản ghi `survey.survey`; dùng cho bài luyện tập và bài thi thử |
| Lượt làm bài | Bản ghi `survey.user_input` |
| Mã câu | `survey.question.reference`, dạng `GPLX-NNN`, NNN là số câu trong bộ 600 câu |
| T | Tổng số câu của một đề |
| N_sai | Số câu được sai tối đa = T − số câu phải đúng |

## 2. Mô tả tổng quát

### 2.1 Bối cảnh hệ thống

```mermaid
flowchart LR
  HV([Học viên, trình duyệt điện thoại]) -- HTTPS --> OD
  subgraph OD[Odoo CE 20.0 của shop]
    W[Website, eCommerce có sẵn]
    E[eLearning: website_slides]
    S[Surveys: survey]
    B[Cầu nối: website_slides_survey]
    M1[Module: survey_answer_review]
    M2[Module: website_slides_track]
  end
  OD -- SMTP --> EM[(Dịch vụ gửi email, DEP-01)]
  T([Chị Trang]) --> AI[Công cụ AI, Claude Code]
  AI --> BD[(Bảng duyệt .xlsx)]
  P([Thầy Phúc]) --> BD
  BD --> IMP[Công cụ nhập]
  IMP --> OD
  N([Anh Nam]) --> RP[Báo cáo tuần]
  OD --> RP
```

### 2.2 Thành phần phần mềm

| Thành phần | Loại | Vai trò | Trạng thái |
|---|---|---|---|
| `website_slides`, `survey`, `website_slides_survey` | Có sẵn của Odoo | Khóa học, bài, bài khảo sát, bài thi trong khóa | Đã cài trên bản thử |
| `survey_answer_review` | Module viết thêm | Mã câu, lời giải thích, ôn câu sai | [Bản thử: đạt] 8/8 kiểm thử |
| `website_slides_track` | Module viết thêm | Lộ trình (hạng) trong một khóa | [Bản thử: đạt] 7/7 kiểm thử |
| Công cụ nhập (`scripts/dung_khoa_lai_xe.py`, `gom_khoa_lai_xe.py`) | Script chạy bằng `odoo-bin shell` | Dựng bài khảo sát, câu hỏi, khóa, hạng | Đang nhập từ `sathachlaixe`; phải đổi nguồn sang bảng duyệt (FR-IMP-01) |
| Bảng duyệt | Tệp bảng tính | Thầy Phúc duyệt từng câu | Có mẫu v0.1, chờ góp ý (DEP-06) |
| Báo cáo tuần | Chưa chọn cách làm | Chỉ số của BR-14 | [Bản thử: chưa] |

### 2.3 Ràng buộc thiết kế

- **RB-01:** Odoo Community 20.0, bản phát hành ổn định. Không sửa mã gốc trong `Source code/`. Mọi phần viết thêm là module trong `custom_addons/` (C-01).
- **RB-02:** Module viết thêm theo hướng dẫn trong `Source code/skills/` của Odoo: mỗi model một tệp, view là `*_views.xml`, có bản dịch `i18n/vi.po`, có kiểm thử tự động.
- **RB-03:** Mỗi đề có đúng một câu điểm liệt; cách chấm ở BRL-02 chỉ đúng với điều kiện này (A-01).
- **RB-04:** Mỗi bài khảo sát giữ bản sao câu hỏi riêng. Một câu xuất hiện ở bài luyện tập, bài thi thử của nhiều hạng là nhiều bản ghi, nối với nhau bằng mã câu (S6 §4).
- **RB-05:** Không đưa dữ liệu học viên vào công cụ AI (POL-09). Không đưa ảnh và lời giải thích của nguồn chưa được phép lên hệ thống thật (POL-08).

### 2.4 Giả định và phụ thuộc

Dùng A-01 đến A-11 và DEP-01 đến DEP-08 của BRD. Quan trọng nhất cho SRS:
- DEP-01: máy chủ được nâng cấp và gửi được email trước 20/1/2027.
- OI-15: thầy Phúc xác nhận cấu trúc đề của 6 hạng ngoài B.

## 3. Yêu cầu chức năng

Mỗi yêu cầu có mã `FR-<nhóm>-<số>`, truy vết về UR của URD.

### 3.1 Khóa học và hạng (TRK)

| ID | Hệ thống phải… | Truy vết | Ưu tiên | Trạng thái |
|---|---|---|---|---|
| FR-TRK-01 | Có một khóa "Ôn thi lý thuyết lái xe", loại đào tạo (`training`), công khai, ai cũng ghi danh được (`enroll = public`), giá 0 đồng | UR-01, UR-02 | M | [Bản thử: đạt] |
| FR-TRK-02 | Cho khóa có nhiều lộ trình. Mỗi lộ trình có tên, mô tả, thứ tự. Khóa có tên gọi lộ trình ("Hạng") và một lộ trình mặc định (hạng B) | UR-04 | M | [Bản thử: đạt] |
| FR-TRK-03 | Cho mỗi bài và mỗi mục gắn với một hoặc nhiều lộ trình của chính khóa đó. Không gắn lộ trình nghĩa là bài dùng chung cho mọi lộ trình. Gắn lộ trình của khóa khác thì báo lỗi | UR-07 | M | [Bản thử: đạt] |
| FR-TRK-04 | Xác định lộ trình đang xem: (1) với học viên đã ghi danh, lấy lộ trình lưu trên bản ghi ghi danh, trống thì lấy mặc định; (2) với người chưa ghi danh, lấy lộ trình đã chọn trong phiên trình duyệt; (3) còn lại, lấy lộ trình mặc định | UR-04, UR-06 | M | [Bản thử: đạt] |
| FR-TRK-05 | Hiện ở đầu trang khóa: tên gọi lộ trình, tên và mô tả lộ trình đang xem, nút "Đổi hạng" mở danh sách mọi lộ trình | UR-01, UR-04 | M | [Bản thử: đạt] |
| FR-TRK-06 | Khi người dùng chọn lộ trình khác: lưu vào phiên; nếu đã ghi danh thì lưu vào bản ghi ghi danh và tính lại tiến độ; rồi mở lại trang khóa. Lộ trình của khóa khác thì trả lỗi 404. Yêu cầu đổi phải là POST có mã chống giả mạo (CSRF) | UR-05, UR-06 | M | [Bản thử: đạt] |
| FR-TRK-07 | Khi người chưa đăng nhập đã chọn lộ trình rồi ghi danh, chép lộ trình đó vào bản ghi ghi danh | UR-06 | M | [Bản thử: đạt] |
| FR-TRK-08 | Chỉ hiện bài và mục của lộ trình đang xem (và bài dùng chung) ở: danh sách bài của trang khóa, thanh bên của trang bài học và chế độ toàn màn hình, nút bài trước và bài sau | UR-07 | M | [Bản thử: đạt] |
| FR-TRK-09 | Khi đổi lộ trình, không xóa hay đổi kết quả đã có ở lộ trình khác | UR-05 | M | [Bản thử: đạt] |
| FR-TRK-10 | Khóa không có lộ trình nào thì chạy y như eLearning gốc | RB-01 | M | [Bản thử: đạt] (bộ kiểm thử gốc không có lỗi do module) |
| FR-TRK-11 | Cho người quản trị thêm, sửa, sắp xếp lộ trình ở thẻ "Lộ trình" của khóa, và gắn lộ trình cho bài ở biểu mẫu bài | — | M | [Bản thử: đạt] |

### 3.2 Ghi danh và tài khoản (ENR)

| ID | Hệ thống phải… | Truy vết | Ưu tiên | Trạng thái |
|---|---|---|---|---|
| FR-ENR-01 | Cho khách tự tạo tài khoản cổng thông tin (portal) bằng họ tên, email, mật khẩu (`auth_signup`, chế độ mời công khai `b2c`) | UR-02 | M | Cần bật trên hệ thống thật |
| FR-ENR-02 | Gửi email kích hoạt tài khoản và email đặt lại mật khẩu, bằng tiếng Việt | UR-03 | M | [Bản thử: chưa]. Chặn bởi DEP-01 |
| FR-ENR-03 | Cho học viên đã đăng nhập ghi danh khóa bằng một nút, không qua giỏ hàng, không cần nhân viên duyệt | UR-02 | M | [Bản thử: đạt] |
| FR-ENR-04 | Cho khách mở bài "Cấu trúc đề thi và cách tính điểm" (bài xem trước, `is_preview`) mà không cần đăng nhập. Bài khác yêu cầu ghi danh | UR-01 | M | [Bản thử: đạt]. Mở rộng thêm tùy UQ-02 |
| FR-ENR-05 | Chỉ thu họ tên, email, và số điện thoại nếu UQ-01 quyết định cần | QE-04 | M | Chờ UQ-01 |

### 3.3 Bài luyện tập (PRC)

| ID | Hệ thống phải… | Truy vết | Ưu tiên | Trạng thái |
|---|---|---|---|---|
| FR-PRC-01 | Có một bài luyện tập cho mỗi hạng, đặt trong mục "Luyện tập" của hạng đó | UR-09 | M | [Bản thử: đạt] |
| FR-PRC-02 | Mỗi lượt rút ngẫu nhiên theo từng phần, số câu bằng một đề của hạng (bảng 4.2), chỉ từ bộ câu của hạng (bảng 4.1) | UR-09 | M | [Bản thử: đạt] |
| FR-PRC-03 | Mỗi trang một câu. Sau khi trả lời, hiện ngay đáp án đúng và lời giải thích của câu đó (chế độ chấm `scoring_with_answers_after_page`) | UR-10 | M | [Bản thử: đạt] |
| FR-PRC-04 | Không giới hạn thời gian, không giới hạn số lượt, không cấp chứng nhận | UR-09, UR-20 | M | [Bản thử: đạt] |
| FR-PRC-05 | Yêu cầu đăng nhập để làm bài, để lưu kết quả cho phần ôn câu sai | UR-17 | M | [Bản thử: đạt] |
| FR-PRC-06 | Đánh dấu câu điểm liệt khi hiện câu hỏi hoặc khi hiện đáp án `[Đề xuất của BA: nhãn "Câu điểm liệt" cạnh tiêu đề câu]` | UR-16 | S | [Bản thử: chưa] |
| FR-PRC-07 | Cho học viên rời bài giữa chừng và quay lại làm tiếp lượt đang dở | UR-18 | M | Odoo có sẵn khi đăng nhập `[Cần kiểm chứng trên điện thoại]` |

### 3.4 Bài thi thử (EXM)

| ID | Hệ thống phải… | Truy vết | Ưu tiên | Trạng thái |
|---|---|---|---|---|
| FR-EXM-01 | Có một bài thi thử cho mỗi hạng, đặt trong mục "Thi thử" của hạng đó, dạng bài chứng nhận của eLearning (`slide_category = certification`) | UR-11 | M | [Bản thử: đạt] |
| FR-EXM-02 | Rút đề ngẫu nhiên theo đúng số câu từng phần của hạng (bảng 4.2). Phần điểm liệt rút đúng 1 câu từ danh sách câu điểm liệt của hạng; các phần khác không chứa câu điểm liệt | UR-11 | M | [Bản thử: đạt] |
| FR-EXM-03 | Đếm ngược theo thời gian của hạng; hiện số câu hiện tại trên tổng số câu | UR-12 | M | [Bản thử: đạt] |
| FR-EXM-04 | Khi hết giờ, tự nộp bài và chấm, câu chưa trả lời tính là sai | UR-12 | S | [Bản thử: chưa] (A-03) |
| FR-EXM-05 | Cho quay lại câu trước và sửa câu đã trả lời trước khi nộp | UR-13 | S | [Bản thử: đạt] |
| FR-EXM-06 | Cho nhảy thẳng tới một câu bất kỳ bằng lưới số câu | UR-13 | S | Để đợt sau `[Phương án BA; OI-SRS-04]`. Odoo không có sẵn; có thể cần viết thêm |
| FR-EXM-07 | Chấm theo BRL-02: đạt khi đủ số câu phải đúng **và** không sai câu điểm liệt | UR-11, UR-14 | M | [Bản thử: đạt] cho cả 7 hạng |
| FR-EXM-08 | Không tạo chứng nhận PDF, không gửi email chứng nhận, không trao huy hiệu khi đậu; ẩn nút tải chứng nhận | UR-20 | M | Email: đã tắt. PDF, nút tải: [Bản thử: chưa] (A-05) |
| FR-EXM-09 | Cho thi lại không giới hạn, kể cả sau khi đã đậu | UR-11 | M | `[Cần kiểm chứng]`: Odoo ẩn nút thi lại sau khi đậu bài chứng nhận (S6 §4). Phải xử lý trước ra mắt |
| FR-EXM-10 | Đến hết 28/2/2027, có thêm bài thi theo cấu trúc mới khi có văn bản (BR-13) | UR-11 | S | Chờ OI-01, OI-03 |

### 3.5 Kết quả và lời giải thích (RES)

| ID | Hệ thống phải… | Truy vết | Ưu tiên | Trạng thái |
|---|---|---|---|---|
| FR-RES-01 | Sau khi nộp bài thi, hiện: đạt hay trượt; số câu đúng trên T; có sai câu điểm liệt không | UR-14 | M | Đạt/trượt và phần trăm: có. Số câu đúng, câu điểm liệt: [Bản thử: chưa]. Không hiện phần trăm `[Phương án BA; UQ-03]` |
| FR-RES-02 | Cho xem lại từng câu của lượt vừa nộp, kèm đáp án đúng và lời giải thích | UR-15 | M | [Bản thử: đạt] |
| FR-RES-03 | Lời giải thích là văn bản thuần, hiện dưới câu hỏi sau khi trả lời (luyện tập) hoặc khi xem lại (thi thử). Câu không có lời giải thích thì không hiện khung trống | UR-10, UR-15 | M | [Bản thử: đạt] |
| FR-RES-04 | Với câu có hình: hiện đúng tệp hình gắn với mã câu đó, ở luyện tập, thi thử, xem lại bài và ôn câu sai. Hình vừa màn hình rộng 360 px, không phải kéo ngang. Câu không có hình thì không hiện khung trống | UR-22 | M | Hiện hình: làm được trên bản thử với hình thử. Trên điện thoại: [Bản thử: chưa]. Nguồn hình: OI-05 |

### 3.6 Ôn câu sai (REV)

| ID | Hệ thống phải… | Truy vết | Ưu tiên | Trạng thái |
|---|---|---|---|---|
| FR-REV-01 | Mỗi hạng có một bài "Ôn lại câu sai", mở lượt ôn qua đường dẫn `/survey/review/<mã bài luyện tập>`; chỉ người đã đăng nhập dùng được | UR-17 | M | [Bản thử: đạt] |
| FR-REV-02 | Lượt ôn gồm mọi câu mà **lần trả lời gần nhất** của học viên là sai, tính trên các lượt đã làm của bài luyện tập và bài thi thử nối với bài ôn đó (`review_survey_id`). Câu ở hai bài được nối với nhau bằng mã câu | UR-17 | M | [Bản thử: đạt] |
| FR-REV-03 | Trả lời đúng ở lượt ôn thì câu ra khỏi danh sách lần sau; sai thì câu còn lại | UR-17 | M | [Bản thử: đạt] (9 → 2 → 0 câu) |
| FR-REV-04 | Không còn câu sai thì hiện thông báo và nút về bài luyện tập | UR-17 | M | [Bản thử: đạt] |
| FR-REV-05 | Bài ôn không cấp chứng nhận. Bài được chọn làm bài ôn phải rút câu ngẫu nhiên, mỗi trang một câu, không phải bài chứng nhận; sai thì báo lỗi khi lưu | UR-20 | M | [Bản thử: đạt] |
| FR-REV-06 | Bỏ qua lượt làm thử của người quản trị (`test_entry`) | — | M | [Bản thử: đạt] |

### 3.7 Tiến độ (PRG)

| ID | Hệ thống phải… | Truy vết | Ưu tiên | Trạng thái |
|---|---|---|---|---|
| FR-PRG-01 | Tính tiến độ của học viên = số bài đã xong trong lộ trình của mình ÷ số bài đã đăng của lộ trình đó (gồm bài dùng chung), làm tròn tới phần trăm | UR-19 | M | [Bản thử: đạt] |
| FR-PRG-02 | Khi học xong mọi bài của lộ trình, đặt trạng thái ghi danh là "hoàn thành" một lần; đổi lộ trình sau đó không làm mất trạng thái này | UR-19 | M | [Bản thử: đạt] |
| FR-PRG-03 | Hiện phần trăm tiến độ của lộ trình đang xem ở trang khóa và trang bài học | UR-19 | M | [Bản thử: đạt] |

### 3.8 Soạn, duyệt và nhập nội dung (CNT, IMP)

| ID | Hệ thống phải… | Truy vết | Ưu tiên | Trạng thái |
|---|---|---|---|---|
| FR-CNT-01 | Từ PDF bộ câu hỏi chính thức, tạo dữ liệu câu hỏi gồm: số câu, nội dung, các phương án, đáp án đúng, tệp hình, chương, cờ điểm liệt theo từng hạng | UR-30 | M | Đã làm với nguồn `sathachlaixe`; với PDF: [Bản thử: chưa] |
| FR-CNT-02 | Đối chiếu đáp án đúng với phần gạch chân trong PDF và ghi kết quả từng câu: "Khớp" hoặc "Cần xem" | UR-32 | M | [Bản thử: chưa] |
| FR-CNT-03 | Soạn nháp lời giải thích mới cho từng câu theo tiêu chí 5 của POL-05, không lấy lời giải thích của nguồn chưa được phép | UR-31 | M | [Bản thử: chưa] |
| FR-CNT-04 | Xuất bảng duyệt theo lô tối đa 100 câu, các cột ở bảng 5.2 | UR-33 | M | Có mẫu v0.1 (DEP-06). Công cụ xuất: [Bản thử: chưa] |
| FR-CNT-05 | Đọc lại bảng duyệt đã điền: ghi nhận Đạt/Sửa, lý do, người duyệt, ngày duyệt, số vòng; báo các dòng thiếu kết quả hoặc "Sửa" mà không có lý do | UR-34, UR-35 | M | [Bản thử: chưa] |
| FR-IMP-01 | Công cụ nhập chỉ nhập câu có kết quả "Đạt" ở vòng gần nhất, từ bảng duyệt; từ chối chạy nếu có câu chưa Đạt trong lô | UR-36 | M | [Bản thử: chưa]. Công cụ hiện đọc từ `sathachlaixe` |
| FR-IMP-02 | Với mỗi hạng, tạo bài luyện tập và bài thi thử từ bộ câu của hạng; mỗi phần một trang, số câu rút theo bảng 4.2; câu điểm liệt có số điểm theo BRL-02; mức đạt theo BRL-03 | UR-11 | M | [Bản thử: đạt] |
| FR-IMP-03 | Gắn mã câu `GPLX-NNN` và lời giải thích cho mọi câu được nhập | UR-35 | M | [Bản thử: đạt] |
| FR-IMP-04 | Dùng lại tệp hình đã có (so theo mã băm nội dung), không tạo bản trùng | — | S | [Bản thử: đạt] |
| FR-IMP-05 | Kiểm tra sau nhập và in báo cáo: số câu mỗi bài, số câu điểm liệt, điểm câu điểm liệt, mức đạt, số câu lệch với bảng duyệt. Có lệch thì dừng và không lưu | UR-36 | M | [Bản thử: đạt] với nguồn thử |
| FR-IMP-06 | Chỉ chạy trên cơ sở dữ liệu được chỉ định; chạy lại không tạo trùng và không xóa kết quả làm bài của học viên | UR-37 | M | [Bản thử: đạt] |
| FR-IMP-07 | Lưu người duyệt và ngày duyệt của từng câu trên hệ thống, để tra được từ câu trên khóa `[Đề xuất của BA: thêm vào module survey_answer_review hai trường người duyệt, ngày duyệt]` | UR-35 | M | [Bản thử: chưa] |

### 3.9 Cập nhật nội dung (UPD)

| ID | Hệ thống phải… | Truy vết | Ưu tiên | Trạng thái |
|---|---|---|---|---|
| FR-UPD-01 | Khi sửa lời giải thích hoặc nội dung đã duyệt của một mã câu, áp dụng cho mọi bản ghi cùng mã câu ở mọi bài và mọi hạng | UR-38 | S | [Bản thử: chưa]. Hướng làm chờ UQ-06 `[Đề xuất của BA: công cụ nhập cập nhật theo mã câu]` |
| FR-UPD-02 | Thêm bài thi theo cấu trúc mới cho từng hạng mà không xóa bài cũ và kết quả cũ | UR-11 | S | Chờ OI-01 |
| FR-UPD-03 | Gửi thông báo cập nhật cho mọi học viên đã ghi danh | UR-21 | M | Kênh chờ UQ-05 |

### 3.10 Báo cáo tuần (RPT)

| ID | Hệ thống phải… | Truy vết | Ưu tiên | Trạng thái |
|---|---|---|---|---|
| FR-RPT-01 | Cho ra, theo tuần (thứ Hai đến Chủ nhật) và theo hạng: số học viên ghi danh mới (theo lộ trình trên bản ghi ghi danh) | UR-39 | S | [Bản thử: chưa] |
| FR-RPT-02 | Theo tuần và theo hạng: số lượt thi thử đã nộp, số lượt đạt, tỉ lệ đạt | UR-39 | S | [Bản thử: chưa] |
| FR-RPT-03 | Theo hạng: 10 mã câu có số lần trả lời sai nhiều nhất trong tuần, tính trên luyện tập và thi thử | UR-39 | S | [Bản thử: chưa] |
| FR-RPT-04 | Số câu đang chờ duyệt, lấy từ bảng duyệt | UR-39 | S | [Bản thử: chưa] |
| FR-RPT-05 | Bỏ qua lượt làm thử của người quản trị; không hiện tên, email, số điện thoại học viên | UR-39, QE-04 | S | — |

`[Đề xuất của BA]` Làm FR-RPT-01 đến 03 bằng chế độ xem báo cáo có sẵn của Odoo (lọc, nhóm theo lộ trình và tuần), chưa cần module báo cáo riêng. Cách làm chọn trong thiết kế.

## 4. Quy tắc nghiệp vụ dùng trong phần mềm

### 4.1 Bộ câu theo hạng (BRL-01)

| Hạng | Bộ câu | Nguồn danh sách |
|---|---|---|
| A1, A | 250 câu | Danh sách 250 số câu, lưu trong công cụ nhập |
| B1 | 300 câu | Danh sách 300 số câu |
| B, C1, C, D1/D2/D | 600 câu | Cả bộ |

Bộ 250 nằm trong bộ 300, bộ 300 nằm trong bộ 600. Danh sách câu điểm liệt: A1, A: 20 câu; B1: 30 câu; các hạng ô tô: 60 câu (POL-03). Danh sách điểm liệt của mỗi hạng phải nằm trong bộ câu của hạng đó; công cụ nhập kiểm tra điều này.

### 4.2 Cấu trúc đề (theo BRD bảng 11.1)

| Hạng | Số câu theo phần | T | Phải đúng | N_sai | Phút |
|---|---|---|---|---|---|
| A1 | 8 / 1 / 1 / 1 / 8 / 6 | 25 | 21 | 4 | 19 |
| A | 8 / 1 / 1 / 1 / 8 / 6 | 25 | 23 | 2 | 19 |
| B1 | 8 / 1 / 1 / 1 / 8 / 6 | 25 | 23 | 2 | 19 |
| B | 8 / 1 / 1 / 1 / 1 / 9 / 9 | 30 | 27 | 3 | 20 |
| C1 | 10 / 1 / 1 / 2 / 1 / 10 / 10 | 35 | 32 | 3 | 22 |
| C | 10 / 1 / 1 / 2 / 1 / 14 / 11 | 40 | 36 | 4 | 24 |
| D1/D2/D | 10 / 1 / 1 / 2 / 1 / 16 / 14 | 45 | 41 | 4 | 26 |

Phần thứ hai luôn là phần điểm liệt (1 câu). Với A1, A, B1, phần thứ tư gộp hai chương "kỹ thuật lái xe" và "cấu tạo sửa chữa". 6 hạng ngoài B chờ thầy Phúc xác nhận (OI-15).

### 4.3 Chấm điểm bài thi thử (BRL-02, BRL-03)

Odoo chấm theo phần trăm điểm, nên luật "sai câu điểm liệt là trượt" được làm bằng trọng số:

- **BRL-02:** câu thường 1 điểm. Câu điểm liệt `L = N_sai + 1` điểm. Tổng điểm của đề `D = (T − 1) + L`.
- **BRL-03:** mức đạt (phần trăm Odoo) = `(D − N_sai) ÷ D × 100 − 0,05`, làm tròn 2 chữ số. Phần trừ 0,05 tránh việc Odoo làm tròn làm trượt bài vừa đủ điểm.

Chứng minh: sai câu điểm liệt thì mất `L = N_sai + 1` điểm, nhiều hơn số điểm được mất, nên trượt dù đúng hết câu khác. Sai đúng `N_sai` câu thường thì vừa đạt. Sai thêm một câu thì trượt.

| Hạng | L | D | Mức đạt |
|---|---|---|---|
| A1 | 5 | 29 | 86,16% |
| A, B1 | 3 | 27 | 92,54% |
| B | 4 | 33 | 90,86% |
| C1 | 4 | 38 | 92,06% |
| C | 5 | 44 | 90,86% |
| D1/D2/D | 5 | 49 | 91,79% |

[Bản thử: đạt] Đã chạy thử trong Odoo cho cả 7 hạng: chỉ sai câu điểm liệt → trượt; sai đúng N_sai câu thường → đạt; sai N_sai + 1 câu → trượt.

**Hệ quả cho hiển thị:** phần trăm Odoo hiện ra không bằng tỉ lệ số câu đúng. FR-RES-01 phải hiện số câu đúng để học viên không hiểu nhầm.

### 4.4 Quy tắc khác

| ID | Quy tắc | Nguồn |
|---|---|---|
| BRL-04 | Câu bỏ trống tính là sai | POL-02 |
| BRL-05 | Nội dung câu hỏi, phương án và hình giữ đúng nguyên văn bản PDF chính thức; chỉ lời giải thích được soạn mới | POL-01, C-05 |
| BRL-06 | Một câu chỉ lên hệ thống khi lần duyệt gần nhất là "Đạt" | BR-08 |
| BRL-07 | Sau 2 vòng "Sửa", lời giải thích do thầy Phúc viết | POL-06 |
| BRL-08 | Hạng mặc định là B | POL-14 |

### 4.5 Trạng thái của một câu hỏi

Đáp ứng UR-34. Tên trạng thái và các chuyển đổi T07, T11, T12 là `[Phương án BA]`. Bảng chuyển đổi đầy đủ: `StateDiagram/StateDiagram-CauHoi_OdooAICourse_v0.1.md`.

![Vòng đời một câu hỏi](StateDiagram/StateDiagram-CauHoi_OdooAICourse_v0.1.png)

## 5. Yêu cầu dữ liệu

### 5.1 Dữ liệu thêm vào Odoo

| Model | Trường | Kiểu | Ý nghĩa | Module |
|---|---|---|---|---|
| `slide.channel.track` (mới) | `name`, `description` | Chuỗi, dịch được | Tên hạng ("B"), mô tả loại xe | `website_slides_track` |
| | `sequence` | Số nguyên | Thứ tự hiển thị | |
| | `channel_id` | Liên kết tới khóa, bắt buộc, xóa theo khóa | Khóa chứa lộ trình | |
| `slide.channel` | `track_ids` | Danh sách lộ trình | | `website_slides_track` |
| | `default_track_id` | Liên kết tới lộ trình | Lộ trình mặc định; phải thuộc khóa | |
| | `track_label` | Chuỗi, dịch được | "Hạng" | |
| `slide.slide` | `track_ids` | Nhiều-nhiều tới lộ trình | Trống = dùng chung; phải thuộc khóa của bài | `website_slides_track` |
| `slide.channel.partner` | `track_id` | Liên kết tới lộ trình | Lộ trình học viên đã chọn | `website_slides_track` |
| `survey.question` | `reference` | Chuỗi | Mã câu `GPLX-NNN` | `survey_answer_review` |
| | `explanation` | Văn bản | Lời giải thích | |
| | (mới, FR-IMP-07) người duyệt, ngày duyệt | Liên kết người dùng hoặc chuỗi; ngày | Lưu vết duyệt | `[Đề xuất của BA]` |
| `survey.survey` | `review_survey_id` | Liên kết tới bài khảo sát | Bài ôn câu sai của bài này | `survey_answer_review` |

### 5.2 Bảng duyệt

Mỗi lô một tệp, một câu một dòng (S5 §8):

| Cột | Ghi bởi | Bắt buộc |
|---|---|---|
| Mã câu (GPLX-NNN) | Công cụ | Có |
| Chương; điểm liệt theo từng hạng (A1/A, B1, ô tô) | Công cụ | Có |
| Câu hỏi; các phương án; đáp án đúng | Công cụ (từ PDF) | Có |
| Hình thu nhỏ | Công cụ | Khi câu có hình |
| Kết quả đối chiếu đáp án (Khớp / Cần xem) | Công cụ | Có |
| Lời giải thích | AI soạn, chị Trang xem | Có |
| Kết quả (Đạt / Sửa) | Thầy Phúc | Có |
| Lý do | Thầy Phúc | Khi "Sửa" |
| Lời giải thích viết lại `[Phương án BA]` | Thầy Phúc | Khi vòng 2 mà lời giải thích vẫn chưa đạt |
| Người duyệt, ngày duyệt, vòng | Thầy Phúc / công cụ | Có |

### 5.3 Lưu giữ và quyền sở hữu

- Ngân hàng câu hỏi và lời giải thích đã duyệt là tài sản của công ty (S4 §8). Bảng duyệt các vòng được lưu lại cùng nhau `[Đề xuất của BA: thư mục chung, giữ ít nhất đến khi đề đổi lần sau]`.
- Dữ liệu học viên: chỉ những trường ở FR-ENR-05; thời gian lưu chờ OI-10.

## 6. Yêu cầu giao diện

| ID | Giao diện | Yêu cầu |
|---|---|---|
| IF-01 | Website (học viên) | Chạy trên trình duyệt di động Chrome (Android) và Safari (iOS), hai phiên bản mới nhất; màn hình rộng từ 360 px không phải kéo ngang `[Đề xuất của BA]` |
| IF-02 | Đường dẫn đổi hạng | `POST /slides/<id khóa>/track/<id lộ trình>`, có `csrf_token`; trả về chuyển hướng 303 tới trang khóa |
| IF-03 | Đường dẫn ôn câu sai | `GET /survey/review/<mã truy cập bài khảo sát>`, cần đăng nhập |
| IF-04 | Email | Gửi qua máy chủ SMTP của dịch vụ email (DEP-01); người gửi là địa chỉ của shop; nội dung tiếng Việt |
| IF-05 | Công cụ AI | Chỉ nhận tài liệu công khai; không có kết nối từ Odoo tới công cụ AI (POL-09) |
| IF-06 | Bảng duyệt | Tệp `.xlsx`, mở được bằng Excel và Google Sheets. Mẫu: `BangDuyet_OdooAICourse_v0.1.xlsx` |

### 6.1 Wireframe

Mô tả thành phần của từng màn hình: `Wireframe/Wireframe_OdooAICourse_v0.1.md`.

| ID | Màn hình | Yêu cầu |
|---|---|---|
| WF-01 | Bảng duyệt câu hỏi | FR-CNT-04, 05; bảng 5.2 |
| WF-02 | Bài thi thử | FR-EXM-03 đến 06 |
| WF-03 | Kết quả thi thử, xem lại từng câu | FR-RES-01 đến 04 |
| WF-04 | Báo cáo tuần | FR-RPT-01 đến 05 |

## 7. Yêu cầu phi chức năng

Các con số dưới đây là đề xuất của BA, cần anh Nam (mục tiêu) và anh Khôi (khả thi) xác nhận (OI-SRS-01).

| ID | Loại | Yêu cầu | Cách kiểm |
|---|---|---|---|
| NFR-01 | Hiệu năng | 95% lượt mở trang khóa, trang bài và chuyển câu trong bài thi xong trong ≤ 3 giây trên mạng 4G | Đo trên máy chủ thật sau nâng cấp |
| NFR-02 | Hiệu năng | Chịu được 50 học viên làm bài cùng lúc mà không vi phạm NFR-01 | Thử tải trước ra mắt |
| NFR-03 | Sẵn sàng | Website học dùng được ≥ 99% thời gian mỗi tháng, trừ giờ bảo trì báo trước | Theo dõi hằng tháng |
| NFR-04 | An toàn dữ liệu shop | Cài module và nhập nội dung không làm đổi số đơn hàng, sản phẩm, khách hàng của shop | So số liệu trước và sau khi đưa lên |
| NFR-05 | Sao lưu | Sao lưu cơ sở dữ liệu và kho tệp hằng ngày; sao lưu ngay trước mỗi lần cài, cập nhật module hoặc nhập nội dung | Kiểm tra tệp sao lưu |
| NFR-06 | Bảo mật | Học viên chỉ xem được kết quả của chính mình. Lộ trình đọc được bởi mọi người; chỉ nhóm quản lý eLearning được sửa | Kiểm thử phân quyền |
| NFR-07 | Bảo mật | Mọi trang dùng HTTPS | Kiểm tra cấu hình |
| NFR-08 | Dữ liệu cá nhân | Tuân thủ quy định bảo vệ dữ liệu cá nhân của Việt Nam; chi tiết chờ OI-10 | Theo kết luận pháp lý |
| NFR-09 | Ngôn ngữ | Mọi chữ học viên thấy là tiếng Việt; module viết thêm có `i18n/vi.po` | Rà từng màn hình |
| NFR-10 | Dễ dùng | 4/5 người thử lần đầu đổi được hạng và bắt đầu luyện tập trong 2 phút, không cần hướng dẫn | Làm thử với 5 người |
| NFR-11 | Bảo trì | Mỗi module viết thêm có kiểm thử tự động cho mọi yêu cầu M của nó; chạy lại đạt 100% trước mỗi lần cập nhật Odoo | Kết quả kiểm thử |
| NFR-12 | Bảo trì | Không sửa mã gốc Odoo; module theo hướng dẫn của Odoo (RB-02) | Rà mã |
| NFR-13 | Đúng nội dung | 0 câu lệch đáp án so với bảng duyệt sau mỗi lần nhập | Báo cáo của FR-IMP-05 |

## 8. Kiểm chứng và nghiệm thu

| Nhóm yêu cầu | Cách kiểm | Ai |
|---|---|---|
| FR-TRK, FR-PRG | Kiểm thử tự động của `website_slides_track` (7 bài) và làm thử trên điện thoại | Anh Khôi |
| FR-RES-04 | So hình của từng câu với bảng duyệt sau khi nhập; làm thử trên điện thoại | Anh Khôi, chị Trang |
| FR-REV, FR-RES-02/03 | Kiểm thử tự động của `survey_answer_review` (8 bài) | Anh Khôi |
| FR-EXM-07, BRL-02/03 | Chạy mô phỏng chấm cho 7 hạng (3 trường hợp mỗi hạng) sau mỗi lần nhập | Anh Khôi |
| FR-IMP | Báo cáo kiểm tra sau nhập (FR-IMP-05) | Anh Khôi, chị Trang |
| FR-EXM-04, 06, 08, 09; FR-PRC-07 | Làm thử tay trên điện thoại trước ra mắt (OI-08) | Anh Khôi |
| Toàn bộ phần học viên | Làm thử như học viên, từng hạng (BRD 7.1 bước 6) | Thầy Phúc, chị Trang |
| NFR-01 đến 03 | Đo trên máy chủ thật sau DEP-01 | Anh Khôi |

**Điều kiện ra mắt** `[Đề xuất của BA]`: mọi FR ưu tiên M đạt; FR-ENR-02 (email), FR-EXM-08 (không chứng nhận), FR-EXM-09 (thi lại) và FR-IMP-01 (chỉ nhập câu Đạt) phải đạt; NFR-01, 04, 05, 07 đạt.

## 9. Hạng mục mở của SRS

Các hạng mục mở của BRD (OI-) và câu hỏi của URD (UQ-) vẫn áp dụng.

| ID | Câu hỏi | Ảnh hưởng | Ai | Hạn |
|---|---|---|---|---|
| OI-SRS-01 | Xác nhận các con số NFR-01, 02, 03, 10 | Mục 7 | Anh Nam, anh Khôi | 10/1/2027 |
| OI-SRS-02 | Cách cho thi lại sau khi đậu bài chứng nhận (FR-EXM-09): bỏ dạng chứng nhận và chấm bằng bài khảo sát thường, hay viết thêm? | FR-EXM-01, 09 | Anh Khôi | 10/1/2027 |
| OI-SRS-03 | Tắt chứng nhận PDF và nút tải (FR-EXM-08) bằng cấu hình hay cần viết thêm? | FR-EXM-08 | Anh Khôi | 10/1/2027 |
| OI-SRS-04 | Lưới số câu (FR-EXM-06): có cần làm trong đợt 1 không, nếu phải viết thêm? `[Phương án BA: để đợt sau]` | FR-EXM-06 | Anh Nam | 10/1/2027 |
| OI-SRS-05 | Đề 2027 có câu xem clip: Odoo lọc bỏ thẻ `iframe`, và bỏ thuộc tính `controls` của `audio` trong mô tả câu hỏi. Cách đưa clip vào câu hỏi cần thiết kế riêng. <br>Đề 2027 cũng có thể có câu nối: Odoo không chấm điểm câu dạng bảng. Cách làm thay là tách mỗi cặp thành một câu trắc nghiệm, nhưng khi đó số câu T và cách tính điểm ở BRL-02, BRL-03 phải tính lại | FR-UPD-02, BRL-02, BRL-03, R-06 | Anh Khôi | Khi có DEP-02 |
| OI-SRS-06 | Báo cáo tuần làm bằng chế độ xem có sẵn hay xuất bảng tính? `[Phương án BA: chế độ xem có sẵn; số câu chờ duyệt lấy từ bảng duyệt]` | FR-RPT | Anh Nam, chị Trang | 10/1/2027 |

## Phụ lục A: Truy vết UR → FR

| UR | FR |
|---|---|
| UR-01 | FR-TRK-01, 05; FR-ENR-04 |
| UR-02 | FR-TRK-01; FR-ENR-01, 03 |
| UR-03 | FR-ENR-02 |
| UR-04 | FR-TRK-02, 04, 05 |
| UR-05 | FR-TRK-06, 09 |
| UR-06 | FR-TRK-04, 06, 07 |
| UR-07 | FR-TRK-03, 08 |
| UR-08 | BRL-01, bảng 4.2 (nội dung bài cấu trúc đề) |
| UR-09 | FR-PRC-01, 02, 04 |
| UR-10 | FR-PRC-03; FR-RES-03 |
| UR-11 | FR-EXM-01, 02, 07, 09, 10; FR-IMP-02 |
| UR-12 | FR-EXM-03, 04 |
| UR-13 | FR-EXM-05, 06 |
| UR-14 | FR-EXM-07; FR-RES-01 |
| UR-15 | FR-RES-02, 03 |
| UR-16 | FR-PRC-06 |
| UR-17 | FR-PRC-05; FR-REV-01 đến 04 |
| UR-18 | FR-PRC-07; IF-01; NFR-01 |
| UR-19 | FR-PRG-01 đến 03 |
| UR-20 | FR-PRC-04; FR-EXM-08; FR-REV-05 |
| UR-21 | FR-UPD-03 |
| UR-22 | FR-RES-04; FR-IMP-04; BRL-05 |
| UR-30 | FR-CNT-01 |
| UR-31 | FR-CNT-03 |
| UR-32 | FR-CNT-02 |
| UR-33 | FR-CNT-04; bảng 5.2 |
| UR-34 | FR-CNT-05 |
| UR-35 | FR-CNT-05; FR-IMP-03, 07 |
| UR-36 | FR-IMP-01, 05 |
| UR-37 | FR-IMP-06; NFR-04, 05 |
| UR-38 | FR-UPD-01 |
| UR-39 | FR-RPT-01 đến 05 |
| UR-40, UR-41 | Ngoài phần mềm (tài liệu hướng dẫn, biên bản làm thử) |
