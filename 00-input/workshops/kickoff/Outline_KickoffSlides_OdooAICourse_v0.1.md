# Dàn ý slide Kick-off Meeting (Agile): Khóa ôn thi lý thuyết lái xe trên Odoo, có AI hỗ trợ soạn nội dung

**Phiên bản:** 0.1 | **Trạng thái:** Bản nháp | **Tác giả:** BA Team | **Ngày:** 21/12/2026

> **Cách đọc.** Dàn ý này dựa trên các tài liệu trong thư mục `ReverseEngineering`:
> - BRD v0.6 (`Output Documents/BRD-AI-Course-Authoring-v0.6_VI.md`), là nguồn chính.
> - URD v0.1 và SRS v0.1 (`Output Documents/`).
> - Kết quả bản thử (`Input Documents/odoo-system-and-pilot-results.md`).
>
> Mã BR-, OBJ-, POL-, OI-, DEP-, R-, CR- là mã của BRD v0.6. Mã UC- là mã của URD. Mã FR- là mã của SRS.
> Thông tin chưa có trong tài liệu được ghi `TBD` và có câu hỏi ở mục **Open Questions** (Q-xx).

## 1. Thông tin buổi họp

| Hạng mục | Nội dung |
|---|---|
| Mục đích | Cả nhóm hiểu chung vì sao làm, làm gì, làm thế nào; thống nhất cách làm việc theo Agile trước Sprint đầu tiên |
| Ngày, giờ, địa điểm | `TBD` (Q-01) |
| Thời lượng | `TBD` (Q-01). Cột "Thời lượng" bên dưới là để điền sau |
| Người chủ trì | `TBD` (Q-02) |
| Người tham dự | Anh Lê Hoàng Nam (sponsor), chị Phạm Thu Trang (nội dung, vận hành), anh Võ Minh Khôi (quản trị Odoo), thầy Nguyễn Văn Phúc (kiểm duyệt), chị Đỗ Thanh Hà (bán hàng, chăm sóc khách hàng), BA Team |
| Tài liệu đọc trước | BRD v0.6, URD v0.1, SRS v0.1 |

## 2. Tổng quan các slide

| # | Slide | Mục đích | Người trình bày | Thời lượng |
|---|---|---|---|---|
| 1 | Trang bìa | Giới thiệu buổi họp | `TBD` | `TBD` |
| 2 | Chương trình họp và mục tiêu buổi họp | Cho mọi người biết buổi họp sẽ đi qua những gì | `TBD` | `TBD` |
| 3 | Vì sao làm dự án này | Nêu vấn đề và lý do làm ngay | Anh Nam `[Đề xuất của BA]` | `TBD` |
| 4 | Tầm nhìn sản phẩm (Product Vision) | Một câu tầm nhìn chung cho cả nhóm | `TBD` | `TBD` |
| 5 | Mục tiêu và thước đo thành công | OBJ-01 đến OBJ-05 | `TBD` | `TBD` |
| 6 | Phạm vi: làm gì, không làm gì | Trong và ngoài phạm vi đợt 1 | `TBD` | `TBD` |
| 7 | Người dùng và hành trình của học viên | Ai dùng, dùng thế nào | `TBD` | `TBD` |
| 8 | Quy trình làm khóa học: AI + người duyệt + Odoo | Quy trình to-be | `TBD` | `TBD` |
| 9 | Những gì bản thử đã chứng minh | Điểm xuất phát thật của nhóm | Anh Khôi `[Đề xuất của BA]` | `TBD` |
| 10 | Nhóm dự án và vai trò Agile | Ai giữ vai trò nào (PO, Scrum Master, nhóm làm) và RACI | `TBD` | `TBD` |
| 11 | Product Backlog ban đầu (các Epic) | Danh sách Epic và trạng thái | BA Team | `TBD` |
| 12 | Lộ trình và các mốc (Release Roadmap) | Mốc ngày đã biết, các đợt phát hành | `TBD` | `TBD` |
| 13 | Cách làm việc: Sprint và các buổi họp Agile | Độ dài Sprint, các sự kiện Scrum | `TBD` | `TBD` |
| 14 | Definition of Ready và Definition of Done | Tiêu chí bắt đầu và hoàn thành một story | BA Team | `TBD` |
| 15 | Phụ thuộc và rủi ro chính | Những gì có thể làm trễ ngày ra mắt | `TBD` | `TBD` |
| 16 | Quyết định cần sponsor đưa ra | Các hạng mục mở đang chặn việc ký BRD | BA Team | `TBD` |
| 17 | Bước tiếp theo và Hỏi đáp | Việc cần làm ngay sau buổi họp | `TBD` | `TBD` |

## 3. Nội dung từng slide

### Slide 1. Trang bìa
- Tên dự án: "Khóa ôn thi lý thuyết lái xe trên Odoo, có AI hỗ trợ soạn nội dung".
- Công ty: Streamline Store.
- Ngày họp: `TBD` (Q-01).
- Sponsor: anh Lê Hoàng Nam.

### Slide 2. Chương trình họp và mục tiêu buổi họp
- Các phần của buổi họp: lý do, tầm nhìn, phạm vi, cách làm, nhóm và vai trò, backlog, lộ trình, cách làm việc, rủi ro, bước tiếp theo.
- Kết quả mong muốn khi kết thúc buổi họp:
  1. Cả nhóm hiểu chung mục tiêu và phạm vi đợt 1.
  2. Thống nhất vai trò Agile và cách làm việc.
  3. Có danh sách việc và người phụ trách cho các hạng mục mở.

### Slide 3. Vì sao làm dự án này
- Sách ôn thi lái xe bán khoảng 120 cuốn mỗi tháng. Tháng 11/2026 có 37 lượt khách hỏi khóa ôn thi trực tuyến (BRD §1).
- Làm tay rất chậm và dễ sai: gõ tay 30 câu mất 5 giờ, có 3 lỗi. Cả khóa ước tính khoảng 25 ngày làm việc (BRD §2, P1, P2).
- Đề thi lý thuyết đổi từ 1/3/2027. Có khóa trước mốc này thì đón được người muốn thi sớm (BRD §2).
- Odoo không có sẵn luật câu điểm liệt, giải thích đáp án, ôn câu sai (BRD P4; bản thử §4).

| # | Điểm đau | Bằng chứng |
|---|---|---|
| P1 | Làm khóa học rất chậm | 30 câu mất 5 giờ; cả khóa khoảng 25 ngày làm việc |
| P2 | Gõ tay dễ sai | 3 lỗi trên 30 câu |
| P4 | Odoo không có sẵn luật câu điểm liệt | Odoo chấm theo phần trăm |
| P5 | Nội dung dễ lỗi thời | Đề thi đổi từ 1/3/2027 |
| P6 | Nguồn dữ liệu sẵn có không tin được hoàn toàn | Danh sách câu điểm liệt sai ở hạng A1, A, B1; không có giấy phép |

### Slide 4. Tầm nhìn sản phẩm (Product Vision)
- Đề xuất câu tầm nhìn theo mẫu "Dành cho… / Những người… / Sản phẩm là… / Khác với…" `[Đề xuất của BA, cần nhóm thống nhất; Q-03]`:
  - **Dành cho** người chuẩn bị thi lý thuyết lái xe (7 hạng A1, A, B1, B, C1, C, D1/D2/D),
  - **những người** cần ôn đúng bộ câu chính thức và học trên điện thoại,
  - **sản phẩm là** một khóa ôn thi trực tuyến miễn phí trên website của shop,
  - **khác với** việc tự học sách, khóa có thi thử đúng luật của từng hạng, giải thích đáp án và ôn câu sai.
- Cách làm khác biệt: AI soạn nháp, giáo viên duyệt từng câu, rồi mới đưa lên Odoo.

### Slide 5. Mục tiêu và thước đo thành công
| ID | Mục tiêu | KPI | Baseline | Target |
|---|---|---|---|---|
| OBJ-01 | Ra mắt khóa học nhanh | Số ngày làm việc để ra mắt khóa 600 câu | Khoảng 25 ngày nếu làm tay | ≤ 10 ngày làm việc |
| OBJ-02 | Không sai đáp án | Số câu sai đáp án hoặc sai hình sau ra mắt | 3 lỗi trên 30 câu | 0 |
| OBJ-03 | Ít lỗi trình bày | Số lỗi chính tả, định dạng; thời gian sửa | Chưa có | ≤ 5 lỗi mỗi khóa; sửa trong 2 ngày làm việc |
| OBJ-04 | Có người học | Số học viên đã ghi danh | 0 | `TBD` (OI-14, Q-10) |
| OBJ-05 | Phục vụ nhiều hạng | Số học viên theo từng hạng | 0 | `TBD` (OI-14, Q-10) |

- Ghi chú cho người trình bày: khóa lái xe miễn phí (anh Nam đã xác nhận, S10), nên mục tiêu doanh thu cũ (100 học viên trả tiền trước 30/4/2027) không còn dùng được. Target mới chờ anh Nam.

### Slide 6. Phạm vi: làm gì, không làm gì
| Trong phạm vi đợt 1 | Ngoài phạm vi |
|---|---|
| Một khóa ôn thi lý thuyết gồm 7 hạng, mặc định hạng B, đổi hạng bất cứ lúc nào (IS-01, IS-07) | Xây lại website hoặc hệ thống bán hàng (OS-01) |
| Mỗi hạng có: bài hướng dẫn cấu trúc đề, luyện tập, ôn câu sai, thi thử đúng luật (IS-02) | Ứng dụng di động riêng (OS-02) |
| Khóa miễn phí, học viên tự ghi danh (IS-03) | Cổng thanh toán, nhận chuyển khoản (OS-03) |
| Quy trình làm khóa: AI soạn nháp → người duyệt → đưa lên Odoo (IS-04) | Thi thực hành, sa hình, mô phỏng (OS-04) |
| Cập nhật theo đề thi mới từ 1/3/2027 (IS-05) | Khóa tiếng Anh, khóa kỹ năng (OS-05) |
| Báo cáo hằng tuần cho sponsor (IS-06) | Chứng chỉ hoàn thành (OS-06); bảng xếp hạng, email nhắc học (OS-07) |

- Ghi chú: việc gom 7 hạng vào một khóa và mở cả 7 hạng từ đợt 1 (CR-01, phần 1 và 2) còn chờ anh Nam duyệt.

### Slide 7. Người dùng và hành trình của học viên
| Nhóm người dùng | Cần làm được gì | Ca sử dụng (URD) |
|---|---|---|
| Khách, học viên | Xem khóa, tạo tài khoản, ghi danh, chọn hạng, luyện tập, thi thử, xem giải thích, ôn câu sai, xem tiến độ | UC-01 đến UC-09 |
| Chị Trang | Soạn nội dung có AI hỗ trợ | UC-10 |
| Thầy Phúc | Duyệt câu theo lô | UC-11 |
| Anh Khôi, thầy Phúc, chị Trang | Đưa lên bản thử, làm thử như học viên | UC-12 |
| Anh Nam | Duyệt ra mắt, xem báo cáo tuần | UC-13, UC-14 |
| Chị Hà | Trả lời học viên | UC-15 |

- Hình minh họa hành trình học viên (BRD §7.3): tạo tài khoản → ghi danh miễn phí → thấy hạng B → đổi sang hạng mình thi → luyện tập → thi thử → xem giải thích → ôn câu sai.

### Slide 8. Quy trình làm khóa học: AI + người duyệt + Odoo
- 7 bước (BRD §7.1):
  1. Anh Nam quyết định mở khóa mới.
  2. Thầy Phúc xác nhận văn bản quy định và luật chấm điểm.
  3. Chị Trang gom tài liệu gốc.
  4. AI chuyển tài liệu thành câu hỏi, đối chiếu đáp án, soạn nháp lời giải thích.
  5. Thầy Phúc duyệt theo lô (tối đa 100 câu mỗi lô). Câu chưa đạt quay lại bước 4.
  6. Anh Khôi đưa lên bản thử; thầy Phúc và chị Trang làm thử như học viên.
  7. Anh Nam duyệt ra mắt.
- Quy tắc quan trọng cần nhắc:
  - Không câu nào đến tay học viên khi chưa được duyệt "Đạt" (BR-08).
  - Một câu đạt khi đủ 5 tiêu chí (POL-05).
  - Không dùng ảnh và lời giải thích chưa được phép, kể cả khi khóa miễn phí (POL-08).
- Dùng sơ đồ trong BRD §7.1. Hai nhánh ngoại lệ còn chưa rõ (OI-06).

### Slide 9. Những gì bản thử đã chứng minh
| Hạng mục | Kết quả | Nguồn |
|---|---|---|
| Đưa 600 câu lên Odoo | Xong trong khoảng 1 ngày làm việc, có AI hỗ trợ. Chưa gồm thời gian duyệt | Bản thử §5 |
| Đối chiếu đáp án | 557 câu khớp 100%; 43 câu cần giáo viên xác nhận | Bản thử §3 |
| Luật câu điểm liệt | Làm được bằng cách cấu hình điểm | Bản thử §4 |
| Giải thích đáp án, ôn câu sai | Làm được bằng module nhỏ `survey_answer_review`; 8/8 kiểm thử tự động đạt | Bản thử §4 |
| Chọn hạng trong một khóa | Làm được bằng module nhỏ; 7/7 kiểm thử tự động đạt | BRD A-10 |
| Chưa thử | Học trên điện thoại, tự nộp khi hết giờ, tắt chứng nhận | BRD A-02, A-03, A-05 |
| Chặn ra mắt | Máy chủ chưa nâng cấp, chưa gửi được email; nội dung `sathachlaixe` chưa có giấy phép | Bản thử §6 |

### Slide 10. Nhóm dự án và vai trò Agile
| Vai trò Agile | Người | Thời gian mỗi tuần | Ghi chú |
|---|---|---|---|
| Sponsor, người ra quyết định cuối | Anh Nam | 2 giờ | BRD §5 |
| Product Owner | `TBD` (Q-04) | `TBD` | Người sắp xếp ưu tiên backlog. BRD ghi anh Nam quyết định MoSCoW (§20) |
| Scrum Master | `TBD` (Q-05) | `TBD` | Chưa có trong tài liệu |
| Nhóm làm (Development Team) | Chị Trang (nội dung, 20 giờ), anh Khôi (Odoo, 8 giờ), BA Team (`TBD`) | Xem cột trái | BRD C-04 |
| Chuyên gia nội dung | Thầy Phúc | Tối đa 10 giờ | Người duyệt thay: thầy Long, chưa thỏa thuận (OI-07) |
| Đại diện người dùng | Chị Hà | `TBD` | Chưa được hỏi (OI-09) |

- Kèm bảng RACI rút gọn từ BRD §5.1 (các việc: kiểm duyệt nội dung, đưa lên bản thử, duyệt ra mắt, cập nhật khi quy định đổi, báo cáo tuần).

### Slide 11. Product Backlog ban đầu (các Epic)
Epic được gom theo nhóm chức năng của SRS §3. Ưu tiên lấy theo MoSCoW của BRD và SRS.

| Epic | Nội dung | BR liên quan | Ưu tiên | Trạng thái trên bản thử |
|---|---|---|---|---|
| Khóa học và chọn hạng (TRK) | Một khóa, 7 hạng, mặc định B, đổi hạng | BR-01, BR-19 | M | Đã làm được; chờ duyệt CR-01 |
| Ghi danh và tài khoản (ENR) | Tự tạo tài khoản, email kích hoạt, ghi danh một nút | BR-07 | M | Ghi danh làm được; email chưa (DEP-01) |
| Luyện tập (PRC) | Luyện theo hạng, hiện đáp án và giải thích ngay | BR-04, BR-06 | M | Đã làm được |
| Thi thử (EXM) | Đúng cấu trúc đề và luật câu điểm liệt từng hạng; đồng hồ; tự nộp khi hết giờ | BR-02, BR-16 | M / S | Phần lớn làm được; tự nộp chưa thử (A-03) |
| Kết quả và giải thích (RES) | Đạt/trượt, xem lại từng câu | BR-04 | M | Đã làm được |
| Ôn câu sai (REV) | Bài ôn chỉ gồm câu làm sai | BR-05 | M | Đã làm được |
| Tiến độ (PRG) | Tiến độ tính theo hạng | BR-19 | M | Đã làm được |
| Soạn, duyệt, nhập nội dung (CNT, IMP) | AI soạn nháp, bảng duyệt theo lô, lưu vết người duyệt | BR-08, BR-09, BR-10, BR-11 | M | Nhập làm được; bảng duyệt chưa có (DEP-06) |
| Cập nhật nội dung (UPD) | Cập nhật theo đề mới trong 10 ngày làm việc | BR-12, BR-13 | M / S | Chưa làm |
| Báo cáo tuần (RPT) | 5 chỉ số, tách theo hạng | BR-14 | S | Chưa làm |
| Hạ tầng và đưa lên hệ thống thật | Nâng cấp máy chủ, cài email, cài module, nhập nội dung đã duyệt | DEP-01; BRD §18 | M | Chưa làm |

- Ghi chú: số story, ước lượng (story point) và thứ tự Sprint: `TBD` (Q-07). Sẽ làm ở buổi Backlog Refinement và Sprint Planning đầu tiên.

### Slide 12. Lộ trình và các mốc (Release Roadmap)
| Ngày | Mốc | Nguồn |
|---|---|---|
| 27/12/2026 | Có mẫu bảng duyệt (DEP-06) | BRD §15 |
| 30/12/2026 | Có toàn văn Thông tư 108/2026 (DEP-02) | BRD §15 |
| 31/12/2026 | BRD được duyệt | BRD C-03 |
| 5/1/2027 | Kết quả duyệt thử 100 câu đầu tiên (DEP-07); thầy Phúc kiểm tra cấu trúc đề 6 hạng (OI-15) | BRD §15, §22 |
| 10/1/2027 | Chốt người duyệt thay (DEP-05) | BRD §15 |
| 15/1/2027 | Kết luận pháp lý về dữ liệu học viên (DEP-04) | BRD §15 |
| 20/1/2027 | Máy chủ nâng cấp, gửi được email (DEP-01) | BRD §15 |
| **31/1/2027** | **Release 1: ra mắt khóa gộp 7 hạng, miễn phí** | BRD §4.3 |
| 1/3/2027 | Đề thi mới có hiệu lực | BRD §2 |
| `TBD` | Release 1b: cập nhật mọi hạng theo đề mới (OI-01) | BRD §4.3 |
| 30/4/2027 | Anh Nam xem số học viên theo hạng; nội dung quyết định `TBD` (OI-14) | BRD §19 |

- Ngày bắt đầu Sprint 1 và số Sprint đến 31/1/2027: `TBD` (Q-06).

### Slide 13. Cách làm việc: Sprint và các buổi họp Agile
| Sự kiện | Mục đích | Tần suất, thời lượng | Người tham gia |
|---|---|---|---|
| Sprint | Một vòng làm việc ngắn, có kết quả dùng được | Độ dài `TBD` (Q-06) | Cả nhóm |
| Sprint Planning | Chọn story cho Sprint, đặt Sprint Goal | `TBD` | PO, nhóm làm |
| Daily Stand-up | Cập nhật tiến độ, nêu vướng mắc | `TBD` (Q-08) | Nhóm làm |
| Backlog Refinement | Làm rõ và ước lượng story | `TBD` | PO, BA, nhóm làm |
| Sprint Review | Demo trên bản thử cho sponsor và người dùng | Cuối mỗi Sprint | Cả nhóm, anh Nam, thầy Phúc, chị Hà |
| Sprint Retrospective | Rút kinh nghiệm cách làm | Cuối mỗi Sprint | Nhóm làm |
| Báo cáo tuần cho sponsor | 5 chỉ số ở BR-14 | Hằng tuần | Chị Trang lập `[Giả định: A-09]` |

- Lưu ý khi chọn lịch: nhiều người làm bán thời gian (anh Nam 2 giờ, anh Khôi 8 giờ, thầy Phúc tối đa 10 giờ mỗi tuần; BRD C-04).
- Công cụ quản lý backlog và kênh liên lạc: `TBD` (Q-09). Hiện shop liên lạc với khách qua điện thoại và Zalo (BRD §2).

### Slide 14. Definition of Ready và Definition of Done
Đề xuất của BA, cần nhóm thống nhất trong buổi họp (Q-11).

| Loại | Tiêu chí đề xuất | Căn cứ |
|---|---|---|
| Definition of Ready | Story có mẫu "Là… tôi muốn… để…", có tiêu chí chấp nhận Given/When/Then, truy vết được tới BR, không còn hạng mục mở đang chặn | Cách viết của URD, SRS |
| Definition of Done (tính năng) | Chạy được trên bản thử; kiểm thử tự động đạt; thử trên điện thoại; không sửa mã gốc Odoo | BR-06; C-01; A-10 |
| Definition of Done (nội dung) | Mọi câu được thầy Phúc duyệt "Đạt" theo 5 tiêu chí; có lưu vết người duyệt và ngày duyệt; không dùng ảnh, lời giải thích chưa được phép | BR-08, BR-09; POL-05, POL-08 |
| Definition of Done (ra mắt) | Làm thử như học viên trên bản thử; anh Nam duyệt; dữ liệu shop không bị ảnh hưởng | BRD §7.1 bước 6, 7; SR-08 |

### Slide 15. Phụ thuộc và rủi ro chính
| ID | Rủi ro | Khả năng / Ảnh hưởng | Cách giảm |
|---|---|---|---|
| R-01 | Đề thi đổi 1/3/2027, khóa lỗi thời ngay sau ra mắt | Cao / Cao | Có cả đề cũ và mới đến 28/2/2027; quy trình cập nhật 10 ngày |
| R-02 | Thầy Phúc bận, không có người duyệt thay | Trung bình / Cao | Thỏa thuận với thầy Long (DEP-05) |
| R-03 | Máy chủ và email không kịp | Trung bình / Cao | Hạn nội bộ 20/1/2027 |
| R-04 | AI soạn giải thích sai mà người duyệt bỏ sót | Trung bình / Cao | 5 tiêu chí duyệt; máy đối chiếu đáp án trước |
| R-07 | Không kịp duyệt để đạt target 10 ngày | Trung bình / Trung bình | Đo tốc độ thật qua 100 câu đầu (DEP-07) |
| R-08 | Không có nguồn hình hợp lệ | Trung bình / Cao | Thử cắt hình từ PDF sớm (OI-05) |
| R-12 | Khóa miễn phí, mục tiêu ngày 30/4/2027 chưa có số mới | Cao / Cao | Anh Nam đặt target trước khi ký BRD (OI-14) |

- Phụ thuộc bên ngoài: Thông tư 108/2026 (DEP-02), bộ câu hỏi mới của Cục CSGT (DEP-03), tư vấn pháp lý (DEP-04).

### Slide 16. Quyết định cần sponsor đưa ra
| ID (BRD) | Quyết định | Hạn | Chặn việc gì |
|---|---|---|---|
| OI-14 | Duyệt CR-01 phần 1, 2 (gom một khóa, mở 7 hạng); đặt target mới cho OBJ-04, OBJ-05 | 27/12/2026 | Ký BRD |
| OI-01 | Hạn cập nhật theo đề mới | 31/12/2026 | Ký BRD, Release 1b |
| OI-02 | Thời hạn học; ai được ghi danh | 28/12/2026 | Ký BRD |
| OI-05 | Nguồn hình hợp lệ cho hệ thống thật | 28/12/2026 | Kế hoạch ra mắt |
| OI-06 | Xử lý ngoại lệ trong quy trình làm khóa | 28/12/2026 | Sơ đồ quy trình to-be |

### Slide 17. Bước tiếp theo và Hỏi đáp
| Việc | Người phụ trách | Hạn |
|---|---|---|
| Chốt vai trò PO, Scrum Master | Anh Nam `[Đề xuất của BA]` | `TBD` |
| Chốt độ dài Sprint, lịch họp, công cụ | `TBD` | `TBD` |
| Backlog Refinement đầu tiên: viết story, ước lượng | BA Team, nhóm làm | `TBD` |
| Gửi mẫu bảng duyệt | BA Team | 27/12/2026 |
| Góp ý BRD vòng 1 | Chị Trang, anh Khôi | `TBD` |
| Phỏng vấn chị Hà | BA Team | 28/12/2026 (OI-09) |
| Sprint Planning 1 | `TBD` | `TBD` |

- Phần cuối: Hỏi đáp.

## 4. Open Questions

| ID | Câu hỏi | Hỏi ai |
|---|---|---|
| Q-01 | Ngày, giờ, địa điểm (hay họp online) và thời lượng buổi kick-off? | Anh Nam |
| Q-02 | Ai chủ trì buổi họp? Ai trình bày từng slide? | Anh Nam, BA Team |
| Q-03 | Nhóm có đồng ý với câu tầm nhìn đề xuất ở slide 4 không? | Cả nhóm |
| Q-04 | Ai là Product Owner: anh Nam (người quyết định MoSCoW theo BRD §20), chị Trang hay người khác? | Anh Nam |
| Q-05 | Ai là Scrum Master? | Anh Nam |
| Q-06 | Sprint dài bao lâu? Sprint 1 bắt đầu ngày nào? Có bao nhiêu Sprint trước ngày ra mắt 31/1/2027? | Anh Nam, nhóm làm |
| Q-07 | Số story, ước lượng và thứ tự Sprint của từng Epic? | PO, nhóm làm |
| Q-08 | Có họp Daily Stand-up hằng ngày không, khi nhiều người làm bán thời gian? Nếu không thì thay bằng gì? | Nhóm làm |
| Q-09 | Dùng công cụ nào để quản lý backlog và liên lạc trong nhóm? | Nhóm làm |
| Q-10 | Target mới của OBJ-04, OBJ-05 (trùng OI-14 của BRD)? | Anh Nam |
| Q-11 | Nhóm có đồng ý với Definition of Ready và Definition of Done đề xuất ở slide 14 không? | Cả nhóm |
| Q-12 | Thời gian BA Team dành cho dự án mỗi tuần? | BA Team |
