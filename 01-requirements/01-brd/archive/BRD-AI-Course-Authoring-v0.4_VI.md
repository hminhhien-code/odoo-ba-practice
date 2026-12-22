# Tài liệu Yêu cầu Nghiệp vụ (BRD): Khóa học trực tuyến trên Odoo, có AI hỗ trợ soạn nội dung

**Phiên bản:** 0.4 | **Trạng thái:** Bản nháp, chờ góp ý vòng 1 | **Tác giả:** BA Team | **Ngày:** 2026-12-20 | **Sponsor:** Lê Hoàng Nam (Nhà sáng lập, CEO)

> **Cách đọc bản này.** Khác với v0.2, bản này dựa trên các quyết định đã được sponsor xác nhận (S4) và quy tắc chuyên môn đã được người kiểm duyệt xác nhận (S5). Các ký hiệu:
> - `[Cần xác nhận với <người>]`: chưa có quyết định của người có thẩm quyền.
> - `[Giả định: …]`: điều BA tự giả định. Mỗi giả định cũng có trong mục 13.
> - `TBD`: giá trị chưa biết. Mỗi TBD có một hạng mục mở ở mục 22.
>
> Tài liệu này mô tả **doanh nghiệp cần gì**, không mô tả màn hình hay cách cài đặt. Các chi tiết đó để cho URD và SRS.

## 0. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Người duyệt |
|---|---|---|---|---|
| 0.1 | 2026-12-20 | BA Team | Bản nháp đầu tiên từ ghi chú ý tưởng | Chưa duyệt |
| 0.2 | 2026-12-20 | BA Team | Viết lại theo template 23 mục; mọi nội dung còn chờ sponsor xác nhận | Chưa duyệt |
| 0.3 | 2026-12-20 | BA Team | Viết lại từ biên bản phỏng vấn sponsor (S4), biên bản làm việc với người kiểm duyệt (S5) và kết quả bản thử (S6). Thay đổi chính: <br>- Thu hẹp phạm vi đợt 1 về khóa ôn thi lý thuyết hạng B. <br>- Đưa việc bán khóa học vào phạm vi. <br>- KPI có baseline. <br>- Thêm ngân sách, hạn, RACI có tên người, luật thi, tiêu chí kiểm duyệt, rủi ro. <br>- Các khoảng trống còn lại của bài đánh giá lần 2 thành hạng mục mở. | Chưa duyệt |
| 0.4 | 2026-12-20 | BA Team | Ghi rõ giá của bản thử: các khóa trên bản thử đang miễn phí (0 đồng) và chưa có chức năng bán khóa học. Giá bán thật 199.000 đồng (POL-11) không đổi; chỉ cấu hình khi đưa lên hệ thống thật. Sửa mục 6, A-04, mục 18. | Chưa duyệt |

**Nguồn sử dụng**

| ID | Nguồn | Ngày | Loại |
|---|---|---|---|
| S1 | `context.md`: ghi chú ý tưởng, do chị Phạm Thu Trang viết | 15/12/2026 | Ghi chú của khách hàng. Sponsor đã xác nhận là điểm xuất phát, kèm điều chỉnh (S4 D-01) |
| S2 | `system-overview.md` | 11/12/2026 | Thông tin nền về Odoo CE 20.0 |
| S3 | `use-cases.md` | 11/12/2026 | Thông tin nền: eLearning, Surveys |
| S4 | `sponsor-interview.md`: phỏng vấn anh Lê Hoàng Nam (sponsor), có chị Trang | 20/12/2026; xác nhận qua email cùng ngày | **Nguồn quyết định chính** |
| S5 | `content-expert-interview.md`: làm việc với thầy Nguyễn Văn Phúc (người kiểm duyệt) | 20/12/2026; xác nhận qua email cùng ngày | Quy tắc chuyên môn, luật thi |
| S6 | `odoo-system-and-pilot-results.md`: anh Võ Minh Khôi (quản trị Odoo) và BA Team | 20/12/2026 (bản thử làm ngày 17/12/2026) | Hiện trạng hệ thống, kết quả bản thử |
| S7 | `BRD_Input_Readiness_Review_AICourseAuthoring_2026-12-20_lan-2_VI.md` | 20/12/2026 | Đánh giá của BA. Các khoảng trống còn mở được đưa vào mục 22 |

Trong các nguồn, mã việc cần làm (A-xx) và mã quyết định (D-xx) được ghi kèm tên nguồn, ví dụ "S4 A-04", để không nhầm với mã giả định (A-) và mã phụ thuộc (DEP-) của BRD này.

## 1. Tóm tắt điều hành

Streamline Store là một startup nhỏ đang bán hàng online trên Odoo. Sách ôn thi lái xe là nhóm hàng bán chạy của shop: khoảng 120 cuốn mỗi tháng. Riêng tháng 11/2026 có 37 lượt khách hỏi shop có khóa ôn thi trực tuyến không (S4 §2).

Công ty muốn bán khóa học trực tuyến trên chính nền tảng Odoo đang dùng, với hai ứng dụng eLearning và Survey (S1 §1). Đội ngũ còn mỏng và chưa có kinh nghiệm đào tạo. Một lần thử gõ tay 30 câu hỏi mất 5 giờ và có 3 lỗi (S4 §2). Theo ước tính, làm tay cả khóa mất khoảng 25 ngày làm việc (S4 §3).

**Hướng đi:**
- AI chuyển tài liệu gốc thành ngân hàng câu hỏi, tự đối chiếu đáp án với bản chính thức và soạn nháp lời giải thích.
- Giáo viên dạy lái xe duyệt từng câu.
- Nội dung đã duyệt được đưa lên Odoo và bán ngay trên shop.

Bản thử ngày 17/12/2026 đã đưa cả 600 câu lên Odoo trong một ngày làm việc (S6 §5).

**Đợt 1:** khóa ôn thi lý thuyết hạng B, giá 199.000 đồng, ra mắt ngày 31/1/2027. Mục tiêu là 100 học viên trả tiền trước 30/4/2027. Ngân sách 25 triệu đồng đã được duyệt (S4 §3, §7).

**Quyết định cần sponsor đưa ra:**
1. Duyệt mục tiêu, phạm vi và các yêu cầu bắt buộc trong tài liệu này.
2. Quyết định hạn cập nhật theo đề thi mới (OI-01).
3. Quyết định các chính sách bán hàng còn trống: hoàn tiền, thời hạn học, thời gian mở khóa (OI-02).

## 2. Bối cảnh và phát biểu vấn đề

**Tình hình hiện tại:**
- Shop chạy Odoo Community 20.0 trên một máy chủ thuê, có website và chức năng bán hàng.
- Shop chỉ nhận tiền khi giao hàng (COD) và chưa gửi được email cho khách (S6 §1).
- Công ty chưa từng làm khóa học (S6 §2).

**Vì sao làm bây giờ** (S4 §2):
- Khách đang hỏi: 37 lượt trong tháng 11/2026.
- Đề thi lý thuyết đổi từ 1/3/2027, nhiều câu hơn. Có khóa trước thời điểm này thì đón được người muốn thi sớm.
- Có AI hỗ trợ, việc làm khóa nhanh hơn nhiều so với làm tay.

**Điểm đau và nguyên nhân gốc:**

| # | Điểm đau | Bằng chứng | Nguyên nhân gốc | Nguồn |
|---|---|---|---|---|
| P1 | Làm khóa học rất chậm | Gõ tay 30 câu mất 5 giờ; cả khóa khoảng 25 ngày làm việc | Mọi bước đều làm tay | S4 §2, §3 |
| P2 | Gõ tay dễ sai | 3 lỗi trên 30 câu (2 sai đáp án, 1 sai hình) | Chép tay câu hỏi, đáp án và hình | S4 §2 |
| P3 | Đội chưa có chuyên môn đào tạo | Không có người làm đào tạo | Startup nhỏ, mới vào mảng này | S1 §1 |
| P4 | Odoo không có sẵn luật câu điểm liệt | Odoo chấm theo phần trăm; phải cấu hình điểm riêng mới làm được | Kỳ thi sát hạch có luật trượt đặc thù | S1 §3; S6 §4 |
| P5 | Nội dung dễ lỗi thời | Đề thi đổi từ 1/3/2027 | Quy định thay đổi theo thời gian | S5 §3 |
| P6 | Nguồn dữ liệu sẵn có không tin được hoàn toàn | Danh sách câu điểm liệt sai ở hạng A1, A, B1; dữ liệu không có giấy phép | Lấy từ ứng dụng của bên thứ ba | S5 §4; S6 §2, §3 |

## 3. Mục tiêu nghiệp vụ và thước đo thành công

**"Ra mắt"** nghĩa là khóa học đã công khai và mua được trên website. **Thời gian ra mắt** tính từ ngày có đủ tài liệu gốc đến ngày ra mắt (S4 §3).

| ID | Mục tiêu | KPI | Baseline (nguồn) | Target | Hạn | Owner |
|---|---|---|---|---|---|---|
| OBJ-01 | Ra mắt khóa học nhanh | Số ngày làm việc để ra mắt một khóa 600 câu | Khoảng 25 ngày nếu làm tay, ước tính từ lần thử (S4 §3) `[OI-11: cách tính]` | ≤ 10 ngày làm việc | Khóa hạng B ra mắt 31/1/2027 | Chị Trang `[Giả định: A-09]` |
| OBJ-02 | Không sai đáp án | Số câu sai đáp án hoặc sai hình bị phát hiện sau khi ra mắt | 3 lỗi trên 30 câu khi làm tay (S4 §2) | 0 | Mỗi khóa | Thầy Phúc (S4 §5) |
| OBJ-03 | Ít lỗi trình bày | Số lỗi chính tả, định dạng sau khi ra mắt; thời gian sửa | Chưa có (S4 §3) | ≤ 5 lỗi mỗi khóa; sửa trong 2 ngày làm việc | Mỗi khóa | Chị Trang `[Giả định: A-09]` |
| OBJ-04 | Có người mua | Số học viên đã trả tiền | 0 | 100 | 30/4/2027 | Anh Nam `[Giả định: A-09]` |
| OBJ-05 | Mở rộng | Số khóa đang bán | 0 | 2 (hạng B, hạng A1) | 30/6/2027 | Anh Nam |

**Quy tắc quyết định sau khóa đầu tiên** (S4 §3):
- Đến 30/4/2027, nếu có **ít nhất 100 học viên trả tiền** và **tỉ lệ khiếu nại hoặc hoàn tiền không quá 5%**, công ty làm tiếp khóa hạng A1.
- Nếu không đạt, công ty dừng mở rộng và xem lại cách bán.

> **Lưu ý của BA về OBJ-01.** Theo POL-08, lời giải thích đem bán phải được soạn mới, nên phải duyệt đủ 600 câu. Với khoảng 50 câu mỗi giờ (S5 §8) và tối đa 10 giờ mỗi tuần của thầy Phúc (S4 §5), riêng việc duyệt đã mất khoảng 6–7 ngày làm việc. Target 10 ngày khả thi nhưng rất sát (R-07, OI-11).

## 4. Phạm vi

### 4.1 Trong phạm vi

| ID | Nội dung | Nguồn |
|---|---|---|
| IS-01 | Khóa ôn thi lý thuyết lái xe hạng B, dùng bộ 600 câu chính thức | S4 §4, D-02 |
| IS-02 | Nội dung khóa: bài hướng dẫn cấu trúc đề, luyện tập, ôn câu sai, thi thử đúng luật | S4 §4 |
| IS-03 | Bán khóa học trên shop hiện có, giá 199.000 đồng, nhận chuyển khoản; nhân viên xác nhận tiền về rồi mở khóa | S4 §4, D-03 |
| IS-04 | Quy trình làm khóa: xác nhận quy định → AI soạn nháp → người kiểm duyệt → đưa lên Odoo → ra mắt | S4 §6 |
| IS-05 | Cập nhật khóa theo đề thi mới áp dụng từ 1/3/2027 | S4 §4 |
| IS-06 | Báo cáo hằng tuần cho sponsor | S4 §8 |

### 4.2 Ngoài phạm vi

| ID | Nội dung | Lý do | Nguồn |
|---|---|---|---|
| OS-01 | Xây lại website hoặc hệ thống bán hàng | Dùng lại shop hiện có | S1 §2; S4 §4 |
| OS-02 | Ứng dụng di động riêng | Học viên dùng web trên điện thoại | S4 §4 |
| OS-03 | Cổng thanh toán trực tuyến | Để sau; đợt 1 nhận chuyển khoản | S4 §4 |
| OS-04 | Thi thực hành, sa hình, mô phỏng tình huống | Ngoài phạm vi đợt này | S4 §4 |
| OS-05 | Khóa tiếng Anh, khóa kỹ năng ngắn hạn | Đợt này chỉ đánh giá Odoo làm được tới đâu (xem 4.4) | S4 §4 |
| OS-06 | Chứng chỉ hoàn thành | Học viên dễ nhầm là giấy tờ có giá trị | S4 D-04; S5 §8 |
| OS-07 | Bảng xếp hạng, email nhắc học | Để sau | S4 §4 |
| OS-08 | Sửa mã gốc của Odoo | Ràng buộc C-01 | S4 §4 |

### 4.3 Phân giai đoạn

| Đợt | Nội dung | Hạn | Điều kiện |
|---|---|---|---|
| 1 | Khóa hạng B theo đề hiện hành (30 câu) | Ra mắt 31/1/2027 | DEP-01 (máy chủ, email) xong trước 20/1/2027 |
| 1b | Cập nhật khóa hạng B theo đề mới (50 câu) | `TBD`: "trước 1/3/2027" (S4 §7) hay "10 ngày làm việc sau khi có văn bản" (S5 §7) | **OI-01**. Phụ thuộc DEP-02, DEP-03 |
| 2 | Khóa hạng A1 | 30/6/2027 | Đạt quy tắc quyết định ngày 30/4/2027 (mục 3) |

### 4.4 Sản phẩm phân tích bàn giao (không phải yêu cầu nghiệp vụ)

S1 §4 yêu cầu một bộ tài liệu để cả nhóm hiểu bài toán:
1. Bức tranh tổng thể: BRD này.
2. Quy trình phối hợp Người làm nội dung + AI + Odoo: mục 7 và sơ đồ BPMN (sẽ vẽ).
3. Đánh giá Odoo làm được tới đâu với các môn khác, như tiếng Anh: tài liệu riêng. S6 §4 đã có kết quả bước đầu.

## 5. Các bên liên quan

| Bên liên quan | Vai trò | Mối quan tâm | Ảnh hưởng | Cách làm việc |
|---|---|---|---|---|
| Lê Hoàng Nam | Sponsor; quyết định ra mắt; ký BRD (2 giờ/tuần) | Doanh thu, tốc độ ra mắt, rủi ro pháp lý | Cao | Duyệt tài liệu, báo cáo tuần |
| Phạm Thu Trang | Người làm nội dung; chủ trì vận hành khóa học (20 giờ/tuần) | Không phải gõ lại; ít lỗi | Cao | Góp ý BRD, workshop |
| Võ Minh Khôi | Quản trị Odoo (bán thời gian, thuê ngoài, 8 giờ/tuần); đưa nội dung lên Odoo | Hệ thống ổn định, không đụng dữ liệu shop | Trung bình | Góp ý BRD, kiểm tra hệ thống |
| Thầy Nguyễn Văn Phúc | Giáo viên lái xe, kiểm duyệt nội dung (tối đa 10 giờ/tuần, 250.000 đồng/giờ) | Đúng chuyên môn, duyệt nhanh | Cao, về chuyên môn | Buổi làm việc, bảng duyệt |
| Thầy Trần Đức Long | Người duyệt thay (dự kiến, chưa thỏa thuận) | — | Thấp | `[OI-07]` |
| Đỗ Thanh Hà | Bán hàng, chăm sóc khách hàng; xác nhận chuyển khoản; trả lời học viên | Xác nhận tiền nhanh, ít khiếu nại | Trung bình | **Chưa được hỏi** `[OI-02, OI-09]` |
| Học viên | Người mua và học khóa | Đậu kỳ thi; học trên điện thoại | Cao, quyết định doanh thu | Mới biết qua lời giáo viên `[OI-09]` |
| Người tư vấn pháp lý | Tư vấn về dữ liệu cá nhân của học viên | — | Trung bình | Chưa xác định (S4 A-03) `[OI-10]` |
| Cục Cảnh sát giao thông | Ban hành bộ câu hỏi và cấu trúc đề | — | Cao (bên ngoài) | Theo dõi văn bản `[OI-04]` |

### 5.1 RACI

R = thực hiện · A = chịu trách nhiệm cuối cùng · C = được hỏi ý kiến · I = được thông báo.

| Việc / quyết định | Anh Nam | Chị Trang | Anh Khôi | Thầy Phúc | Chị Hà | Nguồn |
|---|---|---|---|---|---|---|
| Quyết định mở khóa mới | A, R | C | I | C | I | S4 §6 bước 1 |
| Xác nhận văn bản và luật chấm điểm | I | C | — | A, R | — | S4 §6 bước 2 |
| Gom tài liệu gốc | I | A, R | — | C | — | S4 §6 bước 3 |
| AI soạn nháp, đối chiếu đáp án | — | A, R | C | — | — | S4 §6 bước 4 `[Cần xác nhận A với chị Trang]` |
| Kiểm duyệt nội dung | I | C | — | A, R | — | S4 §5, §6 bước 5 |
| Đưa nội dung lên bản thử, làm thử như học viên | — | R | A, R | R | — | S4 §6 bước 6 |
| Duyệt ra mắt | A, R | C | C | C | I | S4 §5, §6 bước 7 |
| Xác nhận chuyển khoản, mở khóa cho học viên | I | — | C | — | R | S4 §4, §5 `[Cần xác nhận A với anh Nam]` |
| Theo dõi văn bản quy định mới | I | I | — | R | — | S4 §10 `[Cần xác nhận A; OI-04]` |
| Cập nhật khóa khi quy định đổi | A | R | R | R | I | S5 §7 `[Giả định: anh Nam là A]` |
| Báo cáo tuần | I | R | C | — | C | S4 §8 `[Giả định: chị Trang lập; A-09]` |
| Duyệt BRD | A | C | C | — | — | S4 §1 |

## 6. Hiện trạng (as-is)

**Hệ thống** (S6 §1):

| Môi trường | Hiện trạng |
|---|---|
| Hệ thống chạy thật | Odoo CE 20.0 trên máy chủ ảo thuê, 2 nhân CPU, 4 GB RAM. Có Website, eCommerce. Chỉ có COD. Chưa gửi được email; shop báo đơn qua điện thoại và Zalo |
| Bản sao để thử | Trên máy anh Khôi, phục hồi từ bản sao lưu ngày 10/12/2026. Bản thử khóa học làm trên một bản sao riêng, gồm 7 khóa (hạng A1, A, B1, B, C1, C và một khóa chung cho D1, D2, D). **Mọi khóa trên bản thử đều miễn phí (0 đồng)**, ai đăng nhập cũng vào học được; chưa cài chức năng bán khóa học |

**Quy trình làm khóa học:** chưa có. Lần duy nhất là chị Trang thử gõ tay 30 câu: mất 5 giờ, có 3 lỗi (S4 §2).

**Khối lượng:** 600 câu trong bộ câu hỏi chính thức, 318 câu có hình. Mỗi đề hạng B rút 30 câu (S6 §2; S5 §2).

**Nguồn dữ liệu** (S6 §2, §3):

| Nguồn | Tình trạng |
|---|---|
| Bộ 600 câu chính thức (PDF) | Nguồn gốc để đối chiếu |
| Dữ liệu ứng dụng mã nguồn mở `sathachlaixe` | Đáp án khớp với PDF. Danh sách câu điểm liệt sai ở hạng A1, A, B1. 3 câu thiếu lời giải thích. **Không có giấy phép**, nên chỉ được dùng thử nội bộ |

**Sơ đồ as-is:** không vẽ, vì chưa có quy trình. BA đề xuất chỉ mô tả lần thử làm tay `[Cần xác nhận với anh Nam; OI-13]`.

## 7. Tương lai (to-be)

### 7.1 Quy trình làm và ra mắt một khóa (S4 §6, "thống nhất sơ bộ")

1. Anh Nam quyết định mở khóa mới.
2. Thầy Phúc xác nhận văn bản quy định đang áp dụng và luật chấm điểm, **trước** khi AI soạn nháp.
3. Chị Trang gom tài liệu gốc.
4. AI chuyển tài liệu thành dữ liệu câu hỏi, đối chiếu đáp án với bản chính thức và soạn nháp lời giải thích.
5. Thầy Phúc duyệt theo lô. Câu chưa đạt quay lại bước 4 (quy tắc ở POL-06).
6. Anh Khôi đưa nội dung đã duyệt lên bản thử. Thầy Phúc và chị Trang làm thử như học viên.
7. Anh Nam duyệt; khóa được công khai và mở bán. **Kết thúc.**

```mermaid
flowchart LR
  A[Nam: quyết định mở khóa] --> B[Phúc: xác nhận quy định, luật chấm]
  B --> C[Trang: gom tài liệu gốc]
  C --> D[AI: soạn dữ liệu câu hỏi, đối chiếu đáp án, nháp giải thích]
  D --> E{Phúc: duyệt từng câu}
  E -- Sửa --> D
  E -- Đạt --> F[Khôi: đưa lên bản thử; Phúc, Trang làm thử]
  F --> G{Nam: duyệt ra mắt}
  G -- Đồng ý --> H([Khóa công khai, mở bán])
  G -- Không đồng ý --> X[[TBD: OI-06]]
```

Chưa xác định: lỗi phát hiện ở bước 6 quay về đâu, và anh Nam không duyệt ở bước 7 thì sao (OI-06).

### 7.2 Quy trình con: cập nhật khi quy định đổi (S5 §7)

- **Trigger:** có văn bản chính thức mới.
- **Cách làm:** không gỡ khóa đang bán. Cập nhật trong 10 ngày làm việc và thông báo cho học viên. Học viên đã mua được dùng bản cập nhật miễn phí.
- **Trong giai đoạn chuyển tiếp:** đến hết 28/2/2027, khóa có cả đề theo cấu trúc cũ và cấu trúc mới.

### 7.3 Quy trình bán và mở khóa (S4 §4, D-03)

Học viên chọn khóa trên website → chuyển khoản → chị Hà xác nhận tiền về → học viên được vào học.

Các chính sách cho quy trình này chưa có: hoàn tiền, thời hạn học, thời gian mở khóa, xử lý chuyển sai tiền (**OI-02**). Quy trình sẽ được chi tiết hóa sau buổi làm việc với chị Hà.

### 7.4 Thay đổi cho từng bên

| Bên | Thay đổi |
|---|---|
| Chị Trang | Từ gõ tay sang gom tài liệu và kiểm tra bản nháp của AI |
| Thầy Phúc | Duyệt theo lô trên bảng duyệt, không phải soạn từ đầu |
| Chị Hà | Thêm việc xác nhận chuyển khoản cho khóa học và trả lời học viên |
| Anh Khôi | Thêm việc vận hành eLearning và Survey; nâng cấp máy chủ, cài email |
| Học viên | Có khóa ôn thi trực tuyến mua ngay trên shop |

## 8. Phân tích gap

| Lĩnh vực | As-is | To-be | Gap | Đáp ứng bởi |
|---|---|---|---|---|
| Sản xuất nội dung | Chưa có; gõ tay chậm và sai | AI soạn nháp, máy đối chiếu đáp án | Không có cách làm nhanh và đúng | BR-01, BR-10 |
| Kiểm duyệt | Không có | Duyệt từng câu theo tiêu chí, có lưu vết | Không có quy trình và tiêu chí | BR-08, BR-09, BR-11 |
| Chấm điểm thi thử | Odoo chấm theo phần trăm | Đúng cấu trúc đề và luật câu điểm liệt | Thiếu luật trượt đặc thù | BR-02, BR-15 |
| Học tập | — | Giải thích đáp án, ôn câu sai, học trên điện thoại | Odoo không có sẵn giải thích và ôn câu sai (S6 §4) | BR-04, BR-05, BR-06, BR-16 |
| Bán hàng | Chỉ COD; chưa gửi được email | Chuyển khoản, tự mua, nhận email tài khoản | Thiếu cách thanh toán phù hợp và email | BR-07, DEP-01 |
| Thay đổi quy định | Không có | Cập nhật trong hạn, có thông báo | Không có quy trình | BR-12, BR-13 |
| Quản lý | Không có số liệu | Báo cáo tuần | Không có báo cáo | BR-14 |

## 9. Yêu cầu nghiệp vụ

MoSCoW: M = Must, S = Should, C = Could, W = Won't (đợt này).

| ID | Yêu cầu | Mục tiêu | Ưu tiên | Nguồn | Trạng thái |
|---|---|---|---|---|---|
| BR-01 | Công ty phải bán được một khóa ôn thi lý thuyết hạng B gồm đủ 600 câu của bộ câu hỏi chính thức, giữ nguyên văn | OBJ-04, OBJ-05 | M | S4 §4, §9; S5 §2 | Đã xác nhận |
| BR-02 | Học viên phải làm được bài thi thử đúng cấu trúc đề và luật đạt đang áp dụng. Hiện hành: 30 câu rút theo chương, phải đúng 27 câu, 20 phút, sai câu điểm liệt là trượt | OBJ-02, OBJ-04 | M | S4 §4 (1); S5 §2 | Đã xác nhận |
| BR-03 | Câu hỏi có hình phải hiển thị đúng hình của câu đó | OBJ-02 | M | S4 §4 (2); S5 §5 | Đã xác nhận |
| BR-04 | Học viên phải được xem lời giải thích sau khi trả lời | OBJ-04 | M | S4 §4 (3) | Đã xác nhận |
| BR-05 | Học viên phải ôn lại được các câu mình đã làm sai | OBJ-04 | M | S4 §4 (4) | Đã xác nhận |
| BR-06 | Học viên phải học được trên điện thoại | OBJ-04 | M | S4 §4 (5); S5 §8 | Đã xác nhận |
| BR-07 | Học viên phải tự mua và vào học được; nhân viên chỉ cần xác nhận chuyển khoản | OBJ-04 | M | S4 §4 (6), D-03 | Đã xác nhận. Chính sách đi kèm: OI-02 |
| BR-08 | Không câu hỏi, đáp án, hình hay lời giải thích nào được đến tay học viên khi chưa được người kiểm duyệt đánh dấu "Đạt" theo tiêu chí ở POL-05 | OBJ-02, OBJ-03 | M | S1 §4; S4 §6; S5 §5 | Đã xác nhận |
| BR-09 | Công ty phải biết ai đã duyệt câu nào, vào ngày nào | OBJ-02 | M | S4 §9 | Đã xác nhận |
| BR-10 | Người làm nội dung không phải gõ lại câu hỏi và đáp án. Tài liệu gốc được chuyển thành dữ liệu câu hỏi, đáp án được đối chiếu tự động với bản chính thức, và lời giải thích được soạn nháp có AI hỗ trợ | OBJ-01, OBJ-02 | M | S1 §2; S4 §6 bước 4 | Đã xác nhận |
| BR-11 | Văn bản quy định và luật chấm điểm phải được người kiểm duyệt xác nhận trước khi soạn nội dung | OBJ-02 | M | S4 §6 bước 2 | Đã xác nhận |
| BR-12 | Khi có văn bản quy định mới, khóa phải được cập nhật trong 10 ngày làm việc. Học viên đã mua được thông báo và được dùng bản cập nhật miễn phí | OBJ-02 | M | S5 §7 | Đã xác nhận. Liên quan OI-01 |
| BR-13 | Đến hết 28/2/2027, khóa phải có cả đề theo cấu trúc cũ và cấu trúc mới | OBJ-04 | S | S5 §7 | Chờ quyết định về hạn (OI-01) và về đề cũ sau 1/3/2027 (OI-04) |
| BR-14 | Sponsor phải xem được mỗi tuần: số học viên mới và đã trả tiền, doanh thu khóa học, tỉ lệ đạt thi thử, 10 câu bị sai nhiều nhất, số câu chờ duyệt | OBJ-04, OBJ-05 | S | S4 §8 | Đã xác nhận |
| BR-15 | Học viên phải biết câu nào là câu điểm liệt | OBJ-04 | S | S5 §8 | Ý kiến chuyên môn, `[Cần xác nhận ưu tiên với anh Nam]` |
| BR-16 | Bài thi thử phải giống phần mềm sát hạch thật về cách làm bài: có đồng hồ đếm ngược, chuyển qua lại giữa các câu | OBJ-04 | S | S5 §8 | Ý kiến chuyên môn, `[Cần xác nhận ưu tiên với anh Nam]` |
| BR-17 | Cấp chứng chỉ hoàn thành | — | W | S4 D-04 | Không làm |
| BR-18 | Bảng xếp hạng, email nhắc học | — | W | S4 §4 | Để sau |

## 10. Yêu cầu của các bên liên quan (mức nghiệp vụ)

| ID | Bên liên quan | Nhu cầu | Truy vết BR | Ưu tiên | Nguồn |
|---|---|---|---|---|---|
| SR-01 | Thầy Phúc | Duyệt theo lô, mỗi lô không quá 100 câu, mỗi câu ghi được kết quả (Đạt / Sửa) và lý do | BR-08, BR-09 | M | S5 §8 |
| SR-02 | Thầy Phúc | Máy đối chiếu đáp án trước, để thầy chỉ xem kỹ những câu máy không khẳng định được | BR-10 | M | S5 §8 |
| SR-03 | Chị Trang | Không phải gõ lại câu hỏi và đáp án | BR-10 | M | S1 §2 |
| SR-04 | Học viên | Học từng lần ngắn, 10–15 phút, trên điện thoại | BR-06 | M | S5 §8 (theo giáo viên) |
| SR-05 | Học viên | Hiểu vì sao đáp án đúng; lời giải thích không dạy mẹo đoán đáp án | BR-04 | M | S5 §5, §8 |
| SR-06 | Anh Nam | Báo cáo tuần để quyết định ngày 30/4/2027 | BR-14 | S | S4 §3, §8 |
| SR-07 | Chị Hà | Xác nhận chuyển khoản và mở khóa nhanh, ít sai sót | BR-07 | M | S4 §4 `[Cần xác nhận với chị Hà; OI-09]` |
| SR-08 | Anh Khôi | Đưa khóa học lên hệ thống thật mà không ảnh hưởng dữ liệu và đơn hàng của shop | BR-01 | M | S6 §1 |

## 11. Chính sách và quy tắc nghiệp vụ (mức nghiệp vụ)

Chi tiết từng quy tắc và bảng quyết định chấm điểm sẽ nằm trong SRS.

| ID | Chính sách / quy tắc | Căn cứ | Owner |
|---|---|---|---|
| POL-01 | Câu hỏi chỉ lấy từ bộ 600 câu chính thức, giữ nguyên văn | Công văn 2262/CSGT-P5 (07/5/2025); S4 §9; S5 §2 | Thầy Phúc |
| POL-02 | Luật đạt hạng B đang áp dụng đến hết 28/2/2027: 30 câu, phải đúng 27, 20 phút, mỗi đề đúng 1 câu điểm liệt, câu bỏ trống tính là sai. Số câu theo chương: 8 / 1 / 1 / 1 / 1 / 9 / 9 | Công văn 2262; S5 §2 | Thầy Phúc |
| POL-03 | Danh sách câu điểm liệt lấy theo phụ lục Công văn 2262, không theo bất kỳ ứng dụng nào. Hạng B dùng danh sách 60 câu | Công văn 2262, Phụ lục III; S5 §4, Phụ lục | Thầy Phúc |
| POL-04 | Đề hạng B từ 1/3/2027 (dự kiến): 50 câu, phải đúng 45, 33 phút. Chưa rõ còn câu điểm liệt hay không; có thể có câu hỏi xem clip và câu nối | Thông tư 108/2026/TT-BCA (chưa có toàn văn); S5 §3 | Thầy Phúc `[OI-03]` |
| POL-05 | Một câu **đạt** khi đủ 5 điều: <br>1. Câu hỏi và đáp án đúng nguyên văn. <br>2. Đáp án đúng khớp phần gạch chân trong bản PDF. <br>3. Hình đúng là hình của câu đó. <br>4. Câu đúng chương và đánh dấu điểm liệt đúng. <br>5. Lời giải thích không mâu thuẫn với đáp án, dễ hiểu, không dạy mẹo. | S5 §5 | Thầy Phúc |
| POL-06 | Câu bị từ chối: thầy Phúc ghi lý do → chị Trang sửa (lời giải thích có thể nhờ AI soạn lại) → thầy duyệt lại. Sau 2 vòng mà vẫn chưa đạt thì thầy Phúc tự viết lời giải thích. Câu hỏi, đáp án và hình chỉ được sửa cho khớp bản PDF | S5 §6 | Thầy Phúc |
| POL-07 | Khi quy định đổi: không gỡ khóa; cập nhật trong 10 ngày làm việc; thông báo cho học viên; cập nhật miễn phí cho học viên đã mua | S5 §7 | Anh Nam `[Giả định: A-09]` |
| POL-08 | Không bán ảnh và lời giải thích lấy từ nguồn chưa được phép. Lời giải thích đem bán do AI soạn mới và thầy Phúc duyệt | S4 §9, D-05 | Anh Nam |
| POL-09 | Chỉ đưa tài liệu công khai vào công cụ AI. Không đưa dữ liệu học viên vào công cụ AI | S4 §9 | Anh Nam |
| POL-10 | Khóa học nhận chuyển khoản, không nhận COD. Chỉ mở khóa sau khi đã xác nhận tiền về | S4 §4, D-03 | Anh Nam |
| POL-11 | Giá khóa hạng B: 199.000 đồng | S4 §4 | Anh Nam |
| POL-12 | Không cấp chứng chỉ hoàn thành | S4 D-04 | Anh Nam |
| POL-13 | Hoàn tiền, thời hạn học, thời gian mở khóa sau khi chuyển khoản, xử lý chuyển sai tiền, hóa đơn: `TBD` | — | Anh Nam `[OI-02]` |

## 12. Kỳ vọng phi chức năng ở mức cao

- **Ngôn ngữ:** tiếng Việt (S4 §9).
- **Thiết bị:** học được trên điện thoại qua trình duyệt (S4 §4).
- **Dữ liệu cá nhân:** chỉ thu thập họ tên, email và số điện thoại của học viên. Phải tuân thủ quy định bảo vệ dữ liệu cá nhân của Việt Nam; cách làm cụ thể chờ tư vấn pháp lý (S4 §9; OI-10).
- **Lưu vết:** biết ai duyệt câu nào, ngày nào (S4 §9; BR-09).
- **Quyền sử dụng nội dung:** xem POL-08.
- **An toàn dữ liệu của shop:** việc đưa khóa học lên không được làm mất hay đổi dữ liệu bán hàng hiện có (S6 §1).
- **Email:** học viên nhận được email để tạo tài khoản và lấy lại mật khẩu (S4 §7).
- Các con số cụ thể, như thời gian tải trang hay số học viên đồng thời, sẽ xác định trong SRS.

## 13. Giả định

| ID | Giả định | Ảnh hưởng nếu sai | Người xác minh |
|---|---|---|---|
| A-01 | Luật câu điểm liệt chấm đúng trên Odoo khi mỗi đề có đúng 1 câu điểm liệt. Đã kiểm chứng trên bản thử (S6 §4) | Nếu đề mới có 0 hoặc nhiều hơn 1 câu điểm liệt, phải làm lại cách chấm | Thầy Phúc (đề mới), anh Khôi |
| A-02 | Học trên điện thoại chạy tốt. Chưa thử (S6 §6) | Không đáp ứng BR-06 | Anh Khôi |
| A-03 | Bài thi tự nộp khi hết giờ. Chưa thử (S6 §6) | Thi thử không giống thi thật (BR-16) | Anh Khôi |
| A-04 | Bán khóa học bằng chuyển khoản làm được trên shop hiện có. Chưa thử: bản thử chưa cài chức năng bán khóa học, các khóa đang miễn phí (S6 §6) | Không đáp ứng BR-07 | Anh Khôi |
| A-05 | Tắt được việc cấp chứng nhận khi đậu bài thi thử. Bản thử hiện vẫn cấp (S6 §6) | Vi phạm POL-12 | Anh Khôi |
| A-06 | Thầy Phúc duyệt được khoảng 50 câu mỗi giờ (S5 §8) | Không đạt OBJ-01 | Thầy Phúc (S5 A-04, 5/1/2027) |
| A-07 | Hình lấy từ bản PDF chính thức đủ rõ và được phép dùng `[Giả định của BA]` | Không có hình hợp lệ để bán (POL-08) | Chị Trang, anh Khôi `[OI-05]` |
| A-08 | Baseline 25 ngày (OBJ-01) là ước tính hợp lý | Không đo được mức cải thiện | Chị Trang `[OI-11]` |
| A-09 | Người chịu trách nhiệm KPI và các mục "Giả định" trong RACI như ghi ở mục 3, 5.1, 11 `[Giả định của BA]` | Không rõ ai chịu trách nhiệm | Anh Nam `[OI-11]` |

## 14. Ràng buộc

| ID | Ràng buộc | Nguồn |
|---|---|---|
| C-01 | Chỉ dùng Odoo đang chạy (Community 20.0) với eLearning và Survey. Được viết module nhỏ bổ sung, không sửa mã gốc của Odoo | S4 §4 |
| C-02 | Ngân sách đợt 1: 25 triệu đồng, đã duyệt. Máy chủ và email nằm ngoài ngân sách này | S4 §7 |
| C-03 | Hạn: BRD duyệt trước 31/12/2026; khóa hạng B ra mắt 31/1/2027; bản cập nhật theo đề mới `TBD` (OI-01) | S4 §7 |
| C-04 | Thời gian nhân sự mỗi tuần: anh Nam 2 giờ, chị Trang 20 giờ, anh Khôi 8 giờ, thầy Phúc tối đa 10 giờ | S4 §5 |
| C-05 | Câu hỏi giữ nguyên văn bộ câu hỏi chính thức | S5 §2 |
| C-06 | Chỉ dùng nội dung được phép (POL-08) và không đưa dữ liệu học viên vào AI (POL-09) | S4 §9 |

## 15. Phụ thuộc

Mã DEP- dùng để không nhầm với mã quyết định D-xx trong S4.

| ID | Phụ thuộc | Loại | Owner | Cần trước |
|---|---|---|---|---|
| DEP-01 | Nâng cấp máy chủ đang chạy shop, cài dịch vụ gửi email | Nội bộ (chi phí của shop) | Anh Khôi (S4 A-04) | 20/1/2027 |
| DEP-02 | Toàn văn Thông tư 108/2026 và văn bản hướng dẫn bài thi mới | Bên ngoài | Thầy Phúc (S5 A-01) | 30/12/2026 |
| DEP-03 | Bộ câu hỏi chính thức cho đề thi từ 1/3/2027 | Bên ngoài (Cục CSGT) | Thầy Phúc theo dõi | Chưa biết ngày ban hành |
| DEP-04 | Kết luận tư vấn pháp lý về dữ liệu học viên | Bên ngoài | Anh Nam (S4 A-03) | 15/1/2027 |
| DEP-05 | Người duyệt thay (thầy Long) | Bên ngoài | Thầy Phúc, chị Trang (S5 A-02) | 10/1/2027 |
| DEP-06 | Mẫu bảng duyệt | Nội bộ | BA Team (S5 A-03) | 27/12/2026 |
| DEP-07 | Kết quả duyệt thử 100 câu đầu tiên | Nội bộ | Thầy Phúc (S5 A-04) | 5/1/2027 |
| DEP-08 | Công cụ AI (Claude Code), tối đa 1 triệu đồng mỗi tháng | Bên ngoài | Anh Khôi | Đang dùng |

## 16. Rủi ro

| ID | Rủi ro | Khả năng | Ảnh hưởng | Giảm thiểu | Owner | Nguồn |
|---|---|---|---|---|---|---|
| R-01 | Đề thi đổi ngày 1/3/2027, khóa lỗi thời ngay sau khi ra mắt | Cao | Cao | Có cả đề cũ và mới đến hết 28/2/2027 (BR-13); quy trình cập nhật 10 ngày (BR-12) | Thầy Phúc | S4 §10 |
| R-02 | Thầy Phúc bận, không có người duyệt thay | Trung bình | Cao | Thỏa thuận với thầy Long (DEP-05) | Chị Trang | S4 §10 |
| R-03 | Máy chủ chưa nâng cấp và chưa gửi được email kịp ngày ra mắt | Trung bình | Cao | Hạn nội bộ 20/1/2027, trước ra mắt 11 ngày | Anh Khôi | S4 §10 |
| R-04 | AI soạn lời giải thích sai mà người duyệt bỏ sót | Trung bình | Cao | 5 tiêu chí (POL-05); máy đối chiếu đáp án trước (SR-02) | Thầy Phúc | S4 §10 |
| R-05 | Vướng quyền sử dụng nội dung | Thấp | Cao | POL-08; không dùng dữ liệu `sathachlaixe` khi bán | Anh Nam | S4 §10 |
| R-06 | Odoo không làm được dạng câu hỏi mới của đề 2027 (xem clip, câu nối) | Trung bình | Cao | Kiểm chứng ngay khi có DEP-02; sponsor chọn hướng xử lý (OI-01) | Anh Khôi | S7 §5.1 (BA nhận thấy) |
| R-07 | Không kịp duyệt để đạt target 10 ngày | Trung bình | Trung bình | Đo tốc độ thật (DEP-07); chia lô; máy đối chiếu đáp án trước | Chị Trang | S7 §5.2 (BA nhận thấy) |
| R-08 | Không có nguồn hình hợp lệ, hoặc hình cắt từ PDF không rõ | Trung bình | Cao | Làm thử cắt hình từ PDF sớm (OI-05) | Chị Trang | S7 §6 (BA nhận thấy) |
| R-09 | Học viên chờ lâu mới được mở khóa vì xác nhận chuyển khoản làm tay | Trung bình | Trung bình | Đặt thời hạn mở khóa (OI-02) | Chị Hà | BA nhận thấy |

## 17. Tóm tắt chi phí / lợi ích

**Chi phí** (S4 §7):

| Khoản | Số tiền |
|---|---|
| Ngân sách đợt 1 (đã duyệt) | 25 triệu đồng |
| Trong đó: kiểm duyệt | Khoảng 40 giờ × 250.000 đồng = 10 triệu đồng |
| Trong đó: công cụ AI | Tối đa 1 triệu đồng mỗi tháng |
| Trong đó: quản trị Odoo, dự phòng | Phần còn lại; chưa chia chi tiết |
| Ngoài ngân sách: nâng cấp máy chủ, dịch vụ email | Chi phí của shop; chưa có số `TBD` |

**Lợi ích:**
- Khoảng 20 triệu đồng doanh thu trong 3 tháng đầu (100 học viên × 199.000 đồng), cộng doanh thu bán kèm sách ôn thi (S4 §7).
- Thời gian làm một khóa giảm từ khoảng 25 ngày xuống tối đa 10 ngày (OBJ-01).
- Lợi ích không đo bằng tiền: đáp ứng nhu cầu khách đang hỏi, có kinh nghiệm cho các khóa sau.

**Hoàn vốn:** doanh thu 3 tháng đầu thấp hơn ngân sách. Chưa có kỳ vọng hoàn vốn sau bao lâu (OI-12).

**Các phương án đã xem xét:**

| Phương án | Kết quả | Nguồn |
|---|---|---|
| Làm tay | Khoảng 25 ngày mỗi khóa; 3 lỗi trên 30 câu | S4 §2, §3 |
| Có AI hỗ trợ, có người duyệt (**chọn**) | Bản thử đưa 600 câu lên trong 1 ngày, đáp án khớp bản PDF chính thức | S6 §3, §5 |
| Nền tảng khác hoặc xây ứng dụng riêng | Bị loại theo ràng buộc C-01 | S4 §4 |

## 18. Yêu cầu chuyển giao (mức cao)

- **Đưa lên hệ thống thật** (S6 §1): sao lưu hệ thống thật → cài eLearning, Survey và module bổ sung → nhập lại nội dung đã duyệt. Không chép cơ sở dữ liệu của bản thử, để giữ các đơn hàng phát sinh từ 10/12/2026.
- **Bật bán khóa học:** cài chức năng bán khóa học trên hệ thống thật, đổi khóa từ miễn phí sang phải mua, đặt giá 199.000 đồng (POL-11). Trên bản thử, các khóa đang miễn phí (0 đồng).
- **Nội dung của bản thử không được bán nguyên trạng:** lời giải thích và hình lấy từ `sathachlaixe` phải được thay theo POL-08 trước khi ra mắt.
- **Hướng dẫn sử dụng:**
  - Thầy Phúc: dùng bảng duyệt.
  - Chị Hà: xác nhận chuyển khoản và mở khóa.
  - Chị Trang: vận hành khóa học và lập báo cáo tuần.
- **Ra mắt:** làm thử như học viên trên bản thử (bước 6), anh Nam duyệt, rồi mới công khai.
- **Hỗ trợ sau ra mắt:**
  - Chị Hà trả lời học viên.
  - Lỗi trình bày được sửa trong 2 ngày làm việc (OBJ-03).
  - Nội dung được cập nhật theo POL-07.

## 19. Tiêu chí thành công và hiện thực hóa lợi ích

- Mỗi tuần, anh Nam xem 5 chỉ số ở BR-14. Người lập báo cáo: chị Trang `[Giả định: A-09]`.
- Thời gian ra mắt khóa hạng B (OBJ-01) được tính và báo cáo ngay sau ngày ra mắt.
- Lỗi sau ra mắt (OBJ-02, OBJ-03) được ghi nhận liên tục từ phản hồi của học viên.
- **Ngày 30/4/2027:** anh Nam áp dụng quy tắc quyết định ở mục 3 để quyết định có làm khóa hạng A1 hay không.

## 20. Quản trị

- **Ký duyệt BRD:**
  - Chị Trang và anh Khôi góp ý; anh Nam ký duyệt.
  - Tối đa 2 vòng góp ý, mỗi vòng 3 ngày làm việc; hạn duyệt 31/12/2026 (S4 §1, §7).
  - BA đề xuất mời thêm thầy Phúc góp ý riêng mục 11 `[Cần xác nhận với anh Nam]`.
- **Kiểm soát thay đổi:**
  - Thay đổi về phạm vi, ngân sách, hạn hoặc mục tiêu phải được anh Nam duyệt.
  - Thay đổi về luật thi hoặc tiêu chí kiểm duyệt phải được thầy Phúc xác nhận.
  - Mọi thay đổi được ghi vào bảng kiểm soát tài liệu (mục 0).
- **Ưu tiên:** MoSCoW, do anh Nam quyết định.

## 21. Thuật ngữ

| Thuật ngữ | Định nghĩa | Nguồn |
|---|---|---|
| Ra mắt | Khóa học đã công khai và mua được trên website | S4 §11 |
| Thời gian ra mắt | Từ ngày có đủ tài liệu gốc đến ngày ra mắt | S4 §3 |
| Đạt kiểm duyệt | Câu được thầy Phúc đánh dấu "Đạt" trên bảng duyệt, theo POL-05 | S4 §11; S5 §5 |
| Câu điểm liệt | Câu mà sai thì trượt, dù các câu khác đúng hết. Mỗi đề hiện hành có đúng 1 câu | S1 §3; S5 §2 |
| Chương | Nhóm câu hỏi dùng để rút đề | S5 §2 |
| Lô duyệt | Một lần gửi tối đa 100 câu cho người kiểm duyệt | S5 §8 |
| Bộ 600 câu | Bộ câu hỏi sát hạch lý thuyết do Cục CSGT ban hành theo Công văn 2262 | S5 §1 |
| Mở khóa | Cho học viên vào học sau khi đã xác nhận tiền về. Thời hạn: `TBD` | S4 §4 `[OI-02]` |
| Bản thử | Bản sao Odoo trên máy anh Khôi, dùng để thử, không có dữ liệu thật mới | S6 §1 |

## 22. Hạng mục mở

| ID | Câu hỏi / khoảng trống | Owner | Hạn | Chặn | Gap trong S7 |
|---|---|---|---|---|---|
| OI-01 | Hạn cập nhật theo đề mới. "Trước 1/3/2027" (S4 §7) có thể không đạt được khi chưa biết ngày ban hành bộ câu hỏi mới. Đề xuất đổi thành "trong 10 ngày làm việc kể từ khi có bộ câu hỏi chính thức". Nếu Odoo không làm được dạng câu mới, chọn hướng xử lý nào? | Anh Nam (sau DEP-02) | 31/12/2026 | **Ký duyệt BRD** (C-03, đợt 1b) | X-01 |
| OI-02 | Chính sách bán hàng: hoàn tiền, thời hạn học, thời gian mở khóa sau khi chuyển khoản (kể cả ngoài giờ), xử lý chuyển sai tiền, có xuất hóa đơn không | Anh Nam, chị Hà | 28/12/2026 | **Ký duyệt BRD** (POL-13); quy trình 7.3 | G-19 |
| OI-03 | Toàn văn TT 108/2026. Đề mới còn câu điểm liệt không? Có câu xem clip và câu nối không? | Thầy Phúc | 30/12/2026 | POL-04, đợt 1b | G-10 |
| OI-04 | Sau 1/3/2027 có giữ đề theo cấu trúc cũ không? Ai theo dõi văn bản mới, xem ở đâu, bao lâu một lần? | Thầy Phúc, anh Nam | 30/12/2026 | BR-13, RACI | G-10 |
| OI-05 | Nguồn hình hợp lệ cho bản bán: cắt từ PDF chính thức hay nguồn khác? Ai làm, mất bao lâu, có đủ rõ trên điện thoại không? | Chị Trang, anh Khôi; anh Nam quyết định | 28/12/2026 | Kế hoạch ra mắt (A-07, R-08) | G-18 |
| OI-06 | Ngoại lệ trong quy trình: lỗi phát hiện ở bước 6 quay về đâu? Anh Nam không duyệt ra mắt thì sao? 43 câu có đáp án không rõ trong PDF thì ai quyết định? Khi nào tạm dừng hoặc hủy một khóa? | Thầy Phúc, anh Nam | 28/12/2026 (workshop) | BPMN to-be | G-07, G-17 |
| OI-07 | Thầy Long có nhận lời làm người duyệt thay không? | Thầy Phúc, chị Trang | 10/1/2027 | R-02 | G-05 |
| OI-08 | Kiểm chứng các giả định A-02 đến A-05 trên bản thử | Anh Khôi | 15/1/2027 | Ra mắt | G-14 |
| OI-09 | Hỏi chị Hà về xác nhận chuyển khoản. Khảo sát nhanh khách đã hỏi khóa học | BA Team | 28/12/2026 (chị Hà); 10/1/2027 (khảo sát) | SR-07; URD | G-09 |
| OI-10 | Kết luận pháp lý về dữ liệu học viên | Anh Nam | 15/1/2027 | Mục 12; ra mắt | G-12 |
| OI-11 | Cách tính baseline 25 ngày. Target 10 ngày có tính thời gian duyệt không? Xác nhận owner của KPI và các mục giả định trong RACI (A-09) | Anh Nam, chị Trang | 27/12/2026 | — | G-03 |
| OI-12 | Kỳ vọng hoàn vốn sau bao lâu? Chi phí máy chủ và email là bao nhiêu? | Anh Nam, anh Khôi | 27/12/2026 | — | G-13 |
| OI-13 | Đồng ý không vẽ sơ đồ as-is, chỉ mô tả lần thử làm tay | Anh Nam | 27/12/2026 | — | G-06 |

## 23. Phê duyệt

| Tên | Vai trò | Quyết định (Duyệt / Duyệt có góp ý / Không duyệt) | Ngày | Chữ ký |
|---|---|---|---|---|
| Phạm Thu Trang | Người góp ý: vận hành, nội dung | | | |
| Võ Minh Khôi | Người góp ý: hệ thống Odoo | | | |
| Lê Hoàng Nam | Sponsor, người ký duyệt | | | |

## Phụ lục A: Truy vết (OBJ → BR → SR)

| Mục tiêu | Yêu cầu nghiệp vụ | Yêu cầu của các bên liên quan |
|---|---|---|
| OBJ-01 Ra mắt nhanh | BR-10 | SR-02, SR-03 |
| OBJ-02 Không sai đáp án | BR-02, BR-03, BR-08, BR-09, BR-10, BR-11, BR-12 | SR-01, SR-02 |
| OBJ-03 Ít lỗi trình bày | BR-08 | SR-01 |
| OBJ-04 Có người mua | BR-01, BR-02, BR-04, BR-05, BR-06, BR-07, BR-13, BR-14, BR-15, BR-16 | SR-04, SR-05, SR-06, SR-07, SR-08 |
| OBJ-05 Mở rộng | BR-01, BR-14 | SR-06 |
