# Đặc tả Yêu cầu Phần mềm (SRS): Khóa ôn thi lý thuyết lái xe trên Odoo, có AI hỗ trợ soạn nội dung

**Phiên bản:** 0.4 | **Trạng thái:** Bản nháp, chờ góp ý | **Tác giả:** BA Team | **Ngày:** 2026-12-23

> **Cách đọc.** BRD v0.9 nói doanh nghiệp cần gì, URD v0.3 nói người dùng cần làm được gì. SRS này nói **hệ thống phải làm gì và làm tốt tới mức nào**, đủ để anh Khôi cấu hình, lập trình viên viết module, và người kiểm thử viết kịch bản.
>
> Ký hiệu:
> - **[Bản thử: đạt]**: đã chạy đúng trên `streamline_elearning` ngày 20/12/2026, có kiểm thử tự động hoặc kiểm tra tay.
> - **[Bản thử: chưa]**: chưa làm hoặc chưa thử.
> - `[Đề xuất của BA]`: con số hoặc cách làm BA đề xuất, chưa ai xác nhận.
> - `[Phương án BA]`: cách làm tạm do BA chọn ngày 22/12/2026, chưa có người xác nhận. Câu hỏi liên quan vẫn mở.
> - `[Cần kiểm chứng]`: chưa thử được trên Odoo.
> - Ưu tiên theo MoSCoW, lấy theo yêu cầu người dùng (UR) mà yêu cầu phần mềm đáp ứng.
> - Các yêu cầu thuộc CR-01 (một khóa nhiều hạng) còn chờ anh Nam duyệt phần phạm vi.
> - Các yêu cầu thuộc CR-02 (khóa tiếng Anh thu phí, mục 3.12) còn chờ anh Nam duyệt (BRD OI-16). "[Bản thử: đạt]" của CR-02 là kết quả chạy thử ngày 23/12/2026 trên `streamline_elearning`.

## 0. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Người duyệt |
|---|---|---|---|---|
| 0.1 | 2026-12-20 | BA Team | Bản đầu tiên, viết từ BRD v0.6, URD v0.1 và bản thử | Chưa duyệt |
| 0.2 | 2026-12-22 | BA Team | - Thêm FR-RES-04 (hiện đúng hình) cho UR-22, BR-03. <br>- Nâng FR-PRG-01 đến 03 từ S lên M cho khớp BR-19. <br>- OI-SRS-05: thêm câu nối. <br>- Thêm mục 4.5 (trạng thái câu hỏi) và mục 6.1 (wireframe). <br>- Bảng 5.2: thêm cột lời giải thích viết lại. <br>- Ghi phương án BA cho FR-EXM-06, FR-RES-01, FR-RPT | Chưa duyệt |
| 0.3 | 2026-12-22 | BA Team | Theo góp ý của giảng viên: Odoo là hệ thống nội bộ (back-office), nay mở cho học viên bên ngoài nên phải nói rõ phân quyền. <br>- Thêm mục 3.11 (người dùng và phân quyền): loại tài khoản, 7 vai trò, ma trận quyền, FR-ROL-01 đến 11, lưu ý dùng chung hệ thống với shop. <br>- NFR-06: trỏ tới FR-ROL-05, 10. <br>- Mục 5.3, 8, 9 (thêm OI-SRS-07 đến 10) và Phụ lục A: cập nhật theo mục 3.11 | Chưa duyệt |
| 0.4 | 2026-12-23 | BA Team | Theo CR-02 của BRD v0.8: bán khóa tiếng Anh Streamline English Departures giá 10.000 đồng, trả bằng chuyển khoản, kế toán xác nhận thì học viên mới vào học. <br>- Thêm mục 3.12 (bán khóa thu phí): FR-PAY-01 đến 12, ghi kết quả chạy thử. <br>- Mục 3.11: thêm vai trò ROL-KT (kế toán), thêm cột và dòng vào ma trận quyền. <br>- Mục 1.1, 2.1, 2.2, 2.3 (RB-06; sửa đường dẫn sau khi sắp xếp lại repo), 5.1, 5.3, 6 (IF-07, IF-08), 7 (NFR-14), 8, 9 (OI-SRS-11 đến 13), Phụ lục A. <br>- Cùng ngày: truy vết FR-PAY về UR của URD v0.3, đóng OI-SRS-12. <br>- Cùng ngày: thêm FR-PAY-13 và OI-SRS-14 (khách vãng lai mua khóa không đăng nhập; chọn xử lý tay) | Chưa duyệt |

**Tài liệu liên quan:** `BRD-AI-Course-Authoring-v0.9_VI.md`, `URD-AI-Course-Authoring-v0.3_VI.md`, `odoo-system-and-pilot-results.md` (S6), `content-expert-interview.md` (S5), `05-source-code/scripts/README.md`, mã nguồn trong `05-source-code/custom_addons/`.

## 1. Giới thiệu

### 1.1 Mục đích và phạm vi

Đặc tả phần mềm cho đợt 1: khóa **Ôn thi lý thuyết lái xe**, 7 hạng (A1, A, B1, B, C1, C, D1/D2/D), miễn phí, chạy trên Odoo Community 20.0 của shop. Gồm:
- phần học viên dùng trên website;
- phần đội ngũ dùng để soạn, duyệt, nhập và cập nhật nội dung;
- báo cáo tuần.

Thêm theo CR-02 (BRD IS-08, mục 3.12): bán khóa tiếng Anh **Streamline English Departures** giá 10.000 đồng, trả bằng chuyển khoản, kế toán xác nhận rồi học viên mới vào học; có hóa đơn và bút toán doanh thu trong Odoo. Chỉ trên bản thử cho tới khi giải quyết bản quyền (RB-06).

Không gồm: cổng thanh toán trực tuyến (thẻ, ví điện tử), chứng chỉ, ứng dụng di động, thi thực hành (BRD 4.2).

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
    SL[Bán khóa: website_sale_slides, chuyển khoản, hóa đơn]
    M3[Module: website_sale_slides_no_cod]
  end
  OD -- SMTP --> EM[(Dịch vụ gửi email, DEP-01)]
  T([Chị Trang]) --> AI[Công cụ AI, Claude Code]
  AI --> BD[(Bảng duyệt .xlsx)]
  P([Thầy Phúc]) --> BD
  BD --> IMP[Công cụ nhập]
  IMP --> OD
  KT([Kế toán]) -- xác nhận đơn, hóa đơn --> OD
  NH[(Sao kê ngân hàng)] --> KT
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
| `website_sale_slides`, `payment_custom` (chuyển khoản), `account`, `l10n_vn` | Có sẵn của Odoo | Bán khóa qua giỏ hàng, chuyển khoản, hóa đơn, bút toán (CR-02) | Đã cài trên bản thử 23/12/2026 |
| `website_sale_slides_no_cod` | Module viết thêm | Ẩn COD khi giỏ có khóa học (FR-PAY-04) | [Bản thử: đạt] 3/3 kiểm thử |
| `05-source-code/scripts/ban_khoa_streamline.py` | Script chạy bằng `odoo-bin shell` | Cấu hình khóa thu phí, sản phẩm, chuyển khoản, tài khoản thử (CR-02) | Đã chạy trên bản thử |

### 2.3 Ràng buộc thiết kế

- **RB-01:** Odoo Community 20.0, bản phát hành ổn định. Không sửa mã gốc trong `OdooCE20/`. Mọi phần viết thêm là module trong `05-source-code/custom_addons/` (C-01).
- **RB-02:** Module viết thêm theo hướng dẫn trong `OdooCE20/skills/` của Odoo: mỗi model một tệp, view là `*_views.xml`, có bản dịch `i18n/vi.po`, có kiểm thử tự động.
- **RB-03:** Mỗi đề có đúng một câu điểm liệt; cách chấm ở BRL-02 chỉ đúng với điều kiện này (A-01).
- **RB-04:** Mỗi bài khảo sát giữ bản sao câu hỏi riêng. Một câu xuất hiện ở bài luyện tập, bài thi thử của nhiều hạng là nhiều bản ghi, nối với nhau bằng mã câu (S6 §4).
- **RB-05:** Không đưa dữ liệu học viên vào công cụ AI (POL-09). Không đưa ảnh và lời giải thích của nguồn chưa được phép lên hệ thống thật (POL-08).
- **RB-06:** Khóa Streamline English Departures dùng sách và bài nghe thuộc bản quyền Oxford University Press. Mục 3.12 chỉ được chạy trên bản thử cho tới khi có giấy phép hoặc nội dung tự soạn (BRD R-13, OI-18). Yêu cầu của mục 3.12 viết chung cho "khóa thu phí", để dùng lại cho khóa khác.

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

### 3.11 Người dùng và phân quyền (ROL)

Odoo của shop là hệ thống nội bộ (back-office). Nhân viên shop đã có tài khoản và đang làm việc với đơn hàng, sản phẩm, khách hàng. Khóa lái xe mở hệ thống này cho **người ngoài công ty**. Vì vậy phải tách rõ hai phía:
- học viên chỉ dùng website;
- nhân viên chỉ dùng phần quản trị cần cho việc của mình.

Các quy tắc gốc của Odoo nêu ở mục này đã được kiểm trong mã nguồn Odoo 20.0 (`website_slides/security`, `survey/security`, `auth_signup`, `portal`) ngày 22/12/2026.

#### 3.11.1 Loại tài khoản

| Loại | Nhóm Odoo | Vào được | Dùng cho |
|---|---|---|---|
| Khách (public) | `base.group_public` | Website, không cần đăng nhập | Người chưa có tài khoản |
| Cổng thông tin (portal) | `base.group_portal` | Website, và trang `/my` có dữ liệu của chính mình. **Không vào được giao diện quản trị** (`/odoo`) | Học viên |
| Nội bộ (internal) | `base.group_user`, cộng thêm nhóm theo việc | Giao diện quản trị, trong giới hạn nhóm được gán | Nhân viên |

Nguyên tắc:
- tài khoản tự đăng ký luôn là tài khoản portal;
- tài khoản nội bộ chỉ do người quản trị hệ thống tạo.

#### 3.11.2 Vai trò

| Mã | Vai trò | Ai | Loại tài khoản | Nhóm quyền Odoo | Ghi chú |
|---|---|---|---|---|---|
| ROL-KH | Khách | Người chưa đăng nhập | Public | — | |
| ROL-HV | Học viên | Người ghi danh khóa | Portal | — | Có thể là khách đã mua hàng ở shop (mục 3.11.5) |
| ROL-QT | Quản trị hệ thống | Anh Khôi | Internal | Administration: Settings. eLearning: Manager. Surveys: Manager | Tạo người dùng nội bộ, cài module, chạy công cụ nhập, cấu hình đăng ký |
| ROL-VH | Vận hành khóa | Chị Trang | Internal | eLearning: Officer, và là người phụ trách khóa (`user_id`). Surveys: User | Theo quy tắc gốc, Officer đọc được mọi khóa nhưng chỉ sửa được khóa mình phụ trách. Xem OI-SRS-10 |
| ROL-KD | Kiểm duyệt nội dung | Thầy Phúc (người duyệt thay: thầy Long, OI-07) | Portal `[Phương án BA]` | — | Duyệt trên bảng duyệt, không cần vào giao diện quản trị. Tài khoản portal chỉ dùng để làm thử như học viên |
| ROL-CDN | Chủ doanh nghiệp | Anh Nam | Internal, giữ quyền shop hiện có | Không thêm nhóm eLearning, Surveys `[Phương án BA]` | Nhận báo cáo tuần không có tên học viên (FR-RPT-05). Giữ tài khoản quản trị dự phòng (FR-ROL-03). Xem OI-SRS-07 |
| ROL-NV | Nhân viên shop khác | Chị Hà, nhân viên bán hàng | Internal, giữ quyền shop hiện có | Không có nhóm eLearning, Surveys | Vẫn đọc được hồ sơ học viên trong danh bạ (mục 3.11.5, OI-SRS-08) |
| ROL-KT | Kế toán (CR-02) | Chưa xác định người (BRD OI-16). Tài khoản thử: `ketoan` | Internal | Invoicing: Billing (`account.group_account_invoice`). Sales: User, All Documents (`sales_team.group_sale_salesman_all_leads`) | Xác nhận đơn khóa thu phí sau khi đối chiếu sao kê, tạo hóa đơn, ghi nhận thanh toán (mục 3.12). Nhóm Sales cho xác nhận mọi đơn của shop, không riêng đơn khóa học |

#### 3.11.3 Ma trận quyền

C = được làm; O = chỉ với dữ liệu của chính mình; P = chỉ với khóa mình phụ trách; — = không được. ROL-KD dùng quyền của ROL-HV; ROL-CDN dùng quyền của ROL-NV. Cột KT và 3 dòng cuối thêm theo CR-02.

| Việc | KH | HV | VH | QT | NV | KT |
|---|---|---|---|---|---|---|
| Xem trang khóa, danh sách bài, bài xem trước | C | C | C | C | C | C |
| Tạo tài khoản, ghi danh | Tự đăng ký rồi ghi danh | C | C | C | C (như học viên) | C (như học viên) |
| Học bài, làm luyện tập, thi thử, ôn câu sai | — | C, sau khi ghi danh | C | C | C, nếu tự ghi danh | C, nếu tự ghi danh |
| Xem kết quả làm bài, tiến độ, danh sách câu sai | — | O | C (mọi học viên) | C | O, nếu tự ghi danh | O, nếu tự ghi danh |
| Xem danh sách học viên ghi danh (họ tên, email) | — | — | C | C | — (nhưng xem mục 3.11.5) | — |
| Bình luận bài, đánh giá khóa | — | Theo FR-ROL-08 | C | C | Theo FR-ROL-08 | Theo FR-ROL-08 |
| Sửa khóa, bài, mục | — | — | P | C | — | — |
| Thêm, sửa lộ trình (hạng) | — | — | C (mọi khóa) | C | — | — |
| Sửa bài khảo sát, câu hỏi | — | — | C, xem OI-SRS-10 | C | — | — |
| Chạy công cụ nhập | — | — | — | C | — | — |
| Tạo, khóa tài khoản nội bộ; đổi cấu hình đăng ký | — | — | — | C | — | — |
| Tự xóa tài khoản của mình | — | C | — | — | — | — |
| Mua khóa thu phí | Tự đăng ký rồi mua | C | C | C | C | C |
| Xác nhận đơn khóa thu phí (mở khóa), tạo hóa đơn, ghi nhận thanh toán | — | — | — | C | Nếu có quyền Bán hàng: xác nhận được đơn (OI-SRS-11) | C |
| Đánh dấu tin cậy tài khoản ngân hàng của công ty | — | — | — | C | — | — |

Odoo đặt quyền theo nhóm, nên ma trận này đạt được bằng cách gán nhóm như bảng 3.11.2, không cần viết thêm. Có ba ngoại lệ:
- Lộ trình: module `website_slides_track` cho Officer sửa lộ trình của mọi khóa, không giới hạn theo người phụ trách. Đợt 1 chỉ có một khóa nên chấp nhận được.
- Danh bạ: xem mục 3.11.5.
- Xác nhận đơn: Odoo cho mọi người có quyền Bán hàng xác nhận mọi đơn, không phân biệt đơn khóa học. Muốn chỉ kế toán mở khóa thì phải quy định bằng quy trình hoặc viết thêm (OI-SRS-11).

#### 3.11.4 Yêu cầu

| ID | Hệ thống phải… | Truy vết | Ưu tiên | Trạng thái |
|---|---|---|---|---|
| FR-ROL-01 | Tạo tài khoản tự đăng ký (FR-ENR-01) từ mẫu người dùng portal (`base.template_portal_user_id`), chỉ có nhóm portal. Người dùng mới đăng ký mở `/odoo` thì không vào được giao diện quản trị | UR-02 | M | [Bản thử: chưa]. `[Cần kiểm chứng trên hệ thống thật: shop đã bật b2c chưa, mẫu người dùng portal có bị thêm nhóm nào không]` |
| FR-ROL-02 | Không cấp tài khoản nội bộ cho học viên. Khi nhân viên làm thử như học viên (BRD 7.1 bước 6), dùng một tài khoản portal riêng: tài khoản nội bộ thấy thêm bài chưa đăng, nên làm thử bằng nó không giống học viên thật | NFR-06 | M | — |
| FR-ROL-03 | Gán nhóm quyền của nhân viên đúng bảng 3.11.2. Chỉ ROL-QT có nhóm Settings, cộng một tài khoản quản trị dự phòng do anh Nam giữ `[Đề xuất của BA]`, vì người quản trị duy nhất là người thuê ngoài | NFR-06 | M | [Bản thử: chưa] |
| FR-ROL-04 | Với khách: chỉ cho xem khóa đã đăng, danh sách bài và bài xem trước. Không mở được bài khác, bài khảo sát, kết quả làm bài | UR-01 | M | Bài học: [Bản thử: đạt] (FR-ENR-04). Mở thẳng đường dẫn bài khảo sát: `[Cần kiểm chứng]` |
| FR-ROL-05 | Với học viên: chỉ cho xem lượt làm bài, tiến độ, danh sách câu sai và lộ trình của chính mình. Đổi ID hoặc mã trong đường dẫn không xem hay sửa được dữ liệu của người khác | UR-15, UR-17, UR-19; NFR-06 | M | Odoo gốc: học viên portal không có quyền đọc trực tiếp lượt làm bài, chỉ mở được qua mã truy cập của lượt đó. Module viết thêm: xem FR-ROL-10 |
| FR-ROL-06 | Không cho học viên và khách thấy khóa, bài, bài khảo sát chưa đăng. Công cụ nhập để bài mới ở trạng thái chưa đăng cho tới khi báo cáo FR-IMP-05 đạt `[Đề xuất của BA]` | BR-08 | M | [Bản thử: chưa] |
| FR-ROL-07 | Có captcha ở trang đăng ký `/web/signup`: cài `website_cf_turnstile` (Cloudflare Turnstile) hoặc `google_recaptcha` và nhập khóa dịch vụ. Trang đăng ký của Odoo đã có sẵn kiểm tra captcha, nên chỉ cần cài đặt và cấu hình | UR-02 | S | [Bản thử: chưa] |
| FR-ROL-08 | Tắt đánh giá và bình luận của học viên trong đợt 1 `[Phương án BA]`, vì chưa ai được giao kiểm duyệt bình luận. Nếu mở thì dùng ngưỡng điểm karma có sẵn (mặc định: 3 điểm để bình luận, 10 điểm để đánh giá) | — | S | Chờ OI-SRS-09. `[Cần kiểm chứng: trường allow_comment của khóa có tắt cả bình luận ở từng bài không]` |
| FR-ROL-09 | Cho học viên tự xóa tài khoản ở `/my/security`. Chức năng này có sẵn của `portal`: Odoo đổi tên đăng nhập, xóa mật khẩu, lưu trữ tài khoản và đưa vào hàng đợi xóa. Hồ sơ còn gắn với dữ liệu khác (ví dụ đơn hàng của shop) thì chỉ được lưu trữ, không bị xóa. Kết quả làm bài sau khi xóa: theo OI-10 | NFR-08 | S | [Bản thử: chưa] |
| FR-ROL-10 | Ở mọi chỗ module viết thêm bỏ qua phân quyền (`sudo()`): lọc theo người dùng hiện tại, kiểm tra bản ghi thuộc đúng khóa, và có kiểm thử tự động. Phải kiểm thử ít nhất 3 điều: <br>- học viên A không đọc, không đổi được ghi danh, lộ trình, lượt ôn câu sai của học viên B; <br>- khách không mở được `/survey/review/...`; <br>- không đổi được sang lộ trình của khóa khác | NFR-06, NFR-11 | M | Rà mã ngày 22/12/2026: `website_slides_track` và `survey_answer_review` đã lọc đúng. Kiểm thử phân quyền riêng: [Bản thử: chưa] |
| FR-ROL-11 | Khóa tài khoản nội bộ trong 1 ngày làm việc khi người đó thôi việc hoặc hết hợp đồng `[Đề xuất của BA]` | NFR-06 | S | — |

#### 3.11.5 Học viên dùng chung hệ thống với shop

- **Danh bạ:** mỗi học viên là một hồ sơ (`res.partner`) trong cùng danh bạ với khách của shop. Theo mặc định, Odoo cho **mọi người dùng nội bộ** đọc danh bạ. Vì vậy chị Hà và nhân viên bán hàng thấy họ tên, email của học viên dù không có quyền eLearning. `[Phương án BA]` Đợt 1 chấp nhận, vì chỉ thu họ tên và email (QE-04). Quyết định cuối theo OI-10 và OI-SRS-08. Nếu phải chặn thì cần viết thêm quy tắc bản ghi.
- **Một người, một tài khoản:** khách đã mua hàng ở shop học bằng chính tài khoản đó, không tạo tài khoản thứ hai cùng email.
- **Đăng ký công khai (`b2c`)** áp dụng cho cả website, không riêng khóa học. Bật nó thì ai cũng tạo được tài khoản trên website của shop, nên cần captcha (FR-ROL-07).
- **Trang `/my`** của học viên dùng chung với shop: học viên đã mua hàng sẽ thấy cả đơn hàng của mình ở đó.

### 3.12 Bán khóa thu phí (PAY), theo CR-02

Luồng nghiệp vụ: BRD mục 7.5. Mọi yêu cầu dưới đây dùng chức năng có sẵn của Odoo, trừ FR-PAY-04 (module `website_sale_slides_no_cod`). Truy vết về UR-23 đến UR-26, UR-42 đến UR-47 của URD v0.3 và về BRD. Ưu tiên theo CR-02, còn chờ duyệt.

| ID | Hệ thống phải… | Truy vết | Ưu tiên | Trạng thái |
|---|---|---|---|---|
| FR-PAY-01 | Cho đặt khóa ở chế độ ghi danh "khi thanh toán" (`enroll = payment`), gắn với một sản phẩm dịch vụ loại "Course Access". Giá khóa là giá của sản phẩm. Khóa Streamline: 10.000 đồng, chưa tính thuế (POL-11) | UR-23; IS-08, POL-11 | M | [Bản thử: đạt] |
| FR-PAY-02 | Trên trang khóa, cho khách và học viên chưa ghi danh thấy giá và nút "Thêm vào giỏ". Sản phẩm của khóa phải được đăng lên website; nếu không, khách mở trang khóa bị lỗi 403 | UR-23; IS-08 | M | [Bản thử: đạt] (kiểm qua HTTP với khách, sau khi đăng sản phẩm) |
| FR-PAY-03 | Ở bước thanh toán, cho học viên chọn "Chuyển khoản ngân hàng". Hiện số tài khoản, chủ tài khoản, tên ngân hàng của công ty, lời nhắn tiếng Việt, và mã đơn để ghi vào nội dung chuyển khoản (`so_reference_type = so_name`) | UR-24; IS-08, POL-10 | M | Danh sách phương thức nhìn từ phía học viên: [Bản thử: đạt]. Trang hướng dẫn chuyển khoản trên trình duyệt: `[Cần kiểm chứng]` |
| FR-PAY-04 | Không cho chọn COD khi giỏ có sản phẩm khóa học, kể cả khi giỏ có thêm hàng hóa và phương thức giao hàng cho phép COD. Lý do: Odoo xác nhận đơn COD ngay, nên học viên sẽ được ghi danh trước khi trả tiền | UR-42; POL-10 | M | [Bản thử: đạt] 3/3 kiểm thử tự động; kiểm thêm từ phía học viên |
| FR-PAY-05 | Khi học viên chọn chuyển khoản: để đơn ở trạng thái "Đã gửi báo giá", giao dịch ở trạng thái "Chờ", **không** ghi danh học viên | UR-25, UR-42; IS-08, POL-10 | M | [Bản thử: đạt] (đơn S00019) |
| FR-PAY-06 | Khi ROL-KT xác nhận đơn: ghi danh người mua (khách hàng của đơn) vào mọi khóa thu phí gắn với sản phẩm trong đơn | UR-25, UR-44; IS-08, POL-10 | M | [Bản thử: đạt] (đơn S00016) |
| FR-PAY-07 | Cho ROL-KT tạo hóa đơn từ đơn đã xác nhận (xuất hóa đơn theo số lượng đặt), ghi sổ hóa đơn, ghi nhận thanh toán vào sổ Ngân hàng. Bút toán hóa đơn: Nợ 131 Phải thu / Có 511 Doanh thu | UR-45; POL-15 | M | [Bản thử: đạt] (INV/2026/00001: Nợ 1311 / Có 511, 10.000 đồng; trạng thái "Đã thanh toán") |
| FR-PAY-08 | Không ghi sổ được hóa đơn khi tài khoản ngân hàng của công ty chưa được đánh dấu tin cậy. Chỉ ROL-QT (hoặc nhóm "Validate bank account") đánh dấu được, sau khi đối chiếu số tài khoản thật | UR-45; POL-15 | M | Quy tắc gốc của Odoo, đã gặp khi chạy thử. Bản thử dùng số giả định `0000000000`; số thật chờ BRD OI-16 |
| FR-PAY-09 | Hoàn tiền: ROL-KT lập hóa đơn điều chỉnh giảm từ hóa đơn gốc; ROL-VH gỡ học viên khỏi khóa bằng tay, vì Odoo không tự gỡ | UR-47; POL-13 | S | [Bản thử: chưa]. Chính sách hoàn tiền: BRD OI-02 |
| FR-PAY-10 | Cho xem doanh thu theo khóa: ô doanh thu trên khóa (tính từ báo cáo bán hàng), báo cáo bán hàng và báo cáo kế toán lọc theo sản phẩm của khóa | UR-46; POL-15 | S | [Bản thử: đạt] (khóa 232 hiện 10.000 đồng) |
| FR-PAY-11 | Áp thuế GTGT, tài khoản doanh thu riêng cho đào tạo và hóa đơn điện tử theo kết luận của kế toán. Nếu dùng Viettel SInvoice thì cài `l10n_vn_edi_viettel` (có sẵn, LGPL) | UR-26, UR-45; POL-15 | S | Chờ BRD OI-17 |
| FR-PAY-13 | Khách vãng lai (chưa đăng nhập) mua được khóa, vì website đặt "Tài khoản khách hàng" = Tùy chọn. Odoo lưu người mua thành một liên hệ, không tạo tài khoản. Trang cảm ơn sau khi đặt hàng hiện một đường dẫn tạo tài khoản gắn với liên hệ đó, chỉ hiện một lần. Khi ROL-KT xác nhận đơn, liên hệ được ghi danh (FR-PAY-06) nhưng chưa đăng nhập được. Xử lý tay: trước khi xác nhận, ROL-KT xem khách hàng của đơn đã có tài khoản chưa; chưa có thì cấp quyền portal cho liên hệ đó (Liên hệ → Hành động → Cấp quyền truy cập cổng thông tin) và báo cho khách. Odoo không tự làm bước này | UR-25, UR-44; POL-10 | M | Đọc từ mã nguồn Odoo và cấu hình bản thử; chưa chạy thử đơn khách vãng lai `[Cần kiểm chứng]`. Email mời đặt mật khẩu bị chặn bởi DEP-01. Rủi ro: OI-SRS-14 |
| FR-PAY-12 | Gửi email cho học viên khi đơn được xác nhận, báo khóa đã mở, bằng tiếng Việt | UR-25; IS-08 | S | `[Cần kiểm chứng]`; bị chặn bởi DEP-01 (chưa gửi được email) |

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

Đáp ứng UR-34. Tên trạng thái và các chuyển đổi T06, T11, T12, T13 là `[Phương án BA]`. Bảng chuyển đổi đầy đủ: `state-diagrams/StateDiagram-CauHoi_OdooAICourse_v0.2.md`.

![Vòng đời một câu hỏi](state-diagrams/StateDiagram-CauHoi_OdooAICourse_v0.2.png)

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

CR-02 không thêm trường nào. Dữ liệu là bản ghi có sẵn của Odoo: sản phẩm khóa học (`product.template`, `service_tracking = course`), liên kết khóa và sản phẩm (`slide.channel.product_id`), phương thức chuyển khoản (`payment.provider`), tài khoản ngân hàng của công ty (`res.partner.bank`), đơn hàng, giao dịch thanh toán, hóa đơn và bút toán.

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
| Lời giải thích viết lại `[Phương án BA]` | Thầy Phúc | Khi từ vòng 2 trở đi mà chỉ lời giải thích chưa đạt (chuyển đổi T06 ở mục 4.5) |
| Người duyệt, ngày duyệt, vòng | Thầy Phúc / công cụ | Có |

### 5.3 Lưu giữ và quyền sở hữu

- Ngân hàng câu hỏi và lời giải thích đã duyệt là tài sản của công ty (S4 §8). Bảng duyệt các vòng được lưu lại cùng nhau `[Đề xuất của BA: thư mục chung, giữ ít nhất đến khi đề đổi lần sau]`.
- Dữ liệu học viên: chỉ những trường ở FR-ENR-05; thời gian lưu chờ OI-10. Ai đọc được dữ liệu này: mục 3.11. Xóa tài khoản: FR-ROL-09.
- Đơn hàng, hóa đơn và bút toán của khóa thu phí là chứng từ kế toán: không xóa, kể cả khi học viên xóa tài khoản (hồ sơ chỉ bị lưu trữ, FR-ROL-09). Thời gian lưu theo quy định kế toán, kế toán xác nhận (BRD OI-17).

## 6. Yêu cầu giao diện

| ID | Giao diện | Yêu cầu |
|---|---|---|
| IF-01 | Website (học viên) | Chạy trên trình duyệt di động Chrome (Android) và Safari (iOS), hai phiên bản mới nhất; màn hình rộng từ 360 px không phải kéo ngang `[Đề xuất của BA]` |
| IF-02 | Đường dẫn đổi hạng | `POST /slides/<id khóa>/track/<id lộ trình>`, có `csrf_token`; trả về chuyển hướng 303 tới trang khóa |
| IF-03 | Đường dẫn ôn câu sai | `GET /survey/review/<mã truy cập bài khảo sát>`, cần đăng nhập |
| IF-04 | Email | Gửi qua máy chủ SMTP của dịch vụ email (DEP-01); người gửi là địa chỉ của shop; nội dung tiếng Việt |
| IF-05 | Công cụ AI | Chỉ nhận tài liệu công khai; không có kết nối từ Odoo tới công cụ AI (POL-09) |
| IF-06 | Bảng duyệt | Tệp `.xlsx`, mở được bằng Excel và Google Sheets. Mẫu: `BangDuyet_OdooAICourse_v0.1.xlsx` |
| IF-07 | Trang thanh toán chuyển khoản | Hiện thông tin ở FR-PAY-03 bằng tiếng Việt; số tiền bằng VND; không có COD khi giỏ có khóa học |
| IF-08 | Hóa đơn điện tử | Chưa chọn nhà cung cấp (BRD OI-17). Hóa đơn PDF của Odoo không thay được hóa đơn điện tử |

### 6.1 Wireframe

Mô tả thành phần của từng màn hình: `../../03-ui-prototype/Wireframe_OdooAICourse_v0.1.md`.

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
| NFR-06 | Bảo mật | Học viên chỉ xem được kết quả của chính mình (FR-ROL-05). Lộ trình đọc được bởi mọi người; chỉ nhóm quản lý eLearning được sửa. Quyền của từng vai trò theo mục 3.11 | Kiểm thử phân quyền của FR-ROL-10; rà nhóm quyền theo FR-ROL-03 |
| NFR-07 | Bảo mật | Mọi trang dùng HTTPS | Kiểm tra cấu hình |
| NFR-08 | Dữ liệu cá nhân | Tuân thủ quy định bảo vệ dữ liệu cá nhân của Việt Nam; chi tiết chờ OI-10 | Theo kết luận pháp lý |
| NFR-09 | Ngôn ngữ | Mọi chữ học viên thấy là tiếng Việt; module viết thêm có `i18n/vi.po` | Rà từng màn hình |
| NFR-10 | Dễ dùng | 4/5 người thử lần đầu đổi được hạng và bắt đầu luyện tập trong 2 phút, không cần hướng dẫn | Làm thử với 5 người |
| NFR-11 | Bảo trì | Mỗi module viết thêm có kiểm thử tự động cho mọi yêu cầu M của nó; chạy lại đạt 100% trước mỗi lần cập nhật Odoo | Kết quả kiểm thử |
| NFR-12 | Bảo trì | Không sửa mã gốc Odoo; module theo hướng dẫn của Odoo (RB-02) | Rà mã |
| NFR-13 | Đúng nội dung | 0 câu lệch đáp án so với bảng duyệt sau mỗi lần nhập | Báo cáo của FR-IMP-05 |
| NFR-14 | Thời gian mở khóa | Học viên được mở khóa trong vòng 1 ngày làm việc kể từ khi tiền về tài khoản công ty `[Đề xuất của BA]` (BRD R-09, OI-16) | Đo từ thời điểm tiền về trên sao kê tới lúc xác nhận đơn |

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
| FR-ROL | Kiểm thử tự động của FR-ROL-10. Trên hệ thống thật: đăng ký một tài khoản mới rồi thử mở `/odoo` (FR-ROL-01); đăng nhập bằng tài khoản nhân viên shop, kiểm tra không thấy menu eLearning, Surveys; rà danh sách người dùng nội bộ và nhóm (FR-ROL-03) | Anh Khôi |
| FR-PAY | Kiểm thử tự động của `website_sale_slides_no_cod` (3 bài). Làm thử cả luồng bằng trình duyệt trên điện thoại: khách xem giá → đăng ký → mua → chọn chuyển khoản → kế toán xác nhận → học viên vào học → hóa đơn, thanh toán. Đối chiếu bút toán với kế toán | Anh Khôi, kế toán |

**Điều kiện ra mắt** `[Đề xuất của BA]`: mọi FR ưu tiên M đạt; FR-ENR-02 (email), FR-EXM-08 (không chứng nhận), FR-EXM-09 (thi lại), FR-IMP-01 (chỉ nhập câu Đạt), FR-ROL-01, 05, 10 (phân quyền) và FR-ROL-07 (captcha, vì bật đăng ký công khai) phải đạt; NFR-01, 04, 05, 07 đạt.

**Điều kiện bán thật khóa thu phí (CR-02)** `[Đề xuất của BA]`: anh Nam duyệt CR-02; giải quyết bản quyền (RB-06); FR-PAY-01 đến 08 đạt trên hệ thống thật, làm bằng trình duyệt; tài khoản ngân hàng thật đã được tin cậy; kế toán chốt FR-PAY-11; DEP-01 xong để có FR-PAY-12.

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
| OI-SRS-07 | Anh Nam có cần vào Odoo để xem báo cáo tuần không, hay chỉ nhận tệp báo cáo? Nếu vào Odoo thì cần một nhóm quyền chỉ xem báo cáo, không thấy tên học viên. Odoo không có sẵn nhóm này `[Phương án BA: chị Trang lấy số liệu ở chế độ xem có sẵn (OI-SRS-06), bỏ cột tên học viên, rồi gửi tệp cho anh Nam]` | ROL-CDN, FR-RPT-05 | Anh Nam | 10/1/2027 |
| OI-SRS-08 | Nhân viên shop đọc được họ tên, email học viên trong danh bạ (mục 3.11.5): chấp nhận, hay phải chặn bằng quy tắc bản ghi viết thêm? | Mục 3.11.5, NFR-08 | Anh Nam, sau OI-10 | 15/1/2027 |
| OI-SRS-09 | Có mở bình luận, đánh giá cho học viên không? Nếu mở thì ai kiểm duyệt: chị Trang hay chị Hà? | FR-ROL-08 | Anh Nam, chị Trang | 10/1/2027 |
| OI-SRS-10 | Nhóm Surveys: User cho chị Trang sửa câu hỏi trực tiếp trên Odoo, tức là đi vòng qua bảng duyệt (BR-08, POL-06). Giữ quyền và cấm bằng quy trình, hay chỉ cho sửa qua công cụ nhập? | ROL-VH, FR-ROL-03 | Anh Nam, chị Trang | 10/1/2027 |
| OI-SRS-11 | Ai được xác nhận đơn khóa thu phí? Odoo cho mọi người có quyền Bán hàng xác nhận mọi đơn. Chỉ quy định bằng quy trình (chỉ kế toán xác nhận đơn khóa học), hay viết thêm để chặn người khác? `[Phương án BA: quy trình]` | ROL-KT, ROL-NV, FR-PAY-06 | Anh Nam | 10/1/2027 |
| OI-SRS-12 | ~~URD v0.2 chưa có UR cho việc mua khóa thu phí~~ **Đã đóng 23/12/2026:** URD v0.3 thêm UR-23 đến UR-26, UR-42 đến UR-47, UC-17, UC-18 | Mục 3.12, Phụ lục A | BA Team | Đã xong |
| OI-SRS-13 | Chuyển thiếu, thừa tiền hoặc quên ghi mã đơn thì kế toán xử lý thế nào trên Odoo (hủy đơn, chờ bổ sung, hoàn lại)? | FR-PAY-05, 06, 09 | Anh Nam, kế toán | Trước khi bán thật |
| OI-SRS-14 | Khách vãng lai mua khóa (FR-PAY-13): (1) đóng trang cảm ơn mà chưa tạo tài khoản thì không tự vào học được, chỉ chờ kế toán cấp quyền portal, mà email mời chưa gửi được (DEP-01); (2) người đã có tài khoản nhưng mua khi chưa đăng nhập thì Odoo tạo liên hệ mới trùng email và ghi danh vào liên hệ mới, đăng nhập tài khoản cũ không thấy khóa. **Đã chọn 23/12/2026: giữ nguyên Odoo, xử lý tay theo FR-PAY-13.** Xem lại trước khi bán thật. Phương án khác nếu số đơn khách vãng lai nhiều: bắt đăng nhập khi giỏ có khóa học (viết module nhỏ), hoặc đặt "Tài khoản khách hàng" = Bắt buộc cho cả website (ảnh hưởng người mua sách) | FR-PAY-06, 13; US-043, US-047 | Anh Nam, kế toán | Trước khi bán thật |

## Phụ lục A: Truy vết UR → FR

| UR | FR |
|---|---|
| UR-01 | FR-TRK-01, 05; FR-ENR-04; FR-ROL-04 |
| UR-02 | FR-TRK-01; FR-ENR-01, 03; FR-ROL-01, 07 |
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
| UR-15 | FR-RES-02, 03; FR-ROL-05 |
| UR-16 | FR-PRC-06 |
| UR-17 | FR-PRC-05; FR-REV-01 đến 04; FR-ROL-05 |
| UR-18 | FR-PRC-07; IF-01; NFR-01 |
| UR-19 | FR-PRG-01 đến 03; FR-ROL-05 |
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
| Không có UR (từ BR-08, NFR-06, NFR-08, NFR-11) | FR-ROL-02, 03, 06, 08, 09, 10, 11 |
| UR-23 | FR-PAY-01, 02 |
| UR-24 | FR-PAY-03 |
| UR-25 | FR-PAY-05, 06, 12, 13; NFR-14 |
| UR-26 | FR-PAY-11 |
| UR-42 | FR-PAY-04, 05 |
| UR-43 | FR-PAY-03, 05 |
| UR-44 | FR-PAY-06, 13 |
| UR-45 | FR-PAY-07, 08, 11 |
| UR-46 | FR-PAY-10 |
| UR-47 | FR-PAY-09 |
