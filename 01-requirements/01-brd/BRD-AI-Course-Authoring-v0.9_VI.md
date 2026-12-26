# Tài liệu Yêu cầu Nghiệp vụ (BRD): Khóa học trực tuyến trên Odoo, có AI hỗ trợ soạn nội dung

**Phiên bản:** 0.9 | **Trạng thái:** Bản nháp, chờ góp ý vòng 1; giá của CR-01 đã được sponsor xác nhận, phạm vi của CR-01 còn chờ duyệt; CR-02 (khóa tiếng Anh thu phí) chờ duyệt | **Tác giả:** BA Team | **Ngày:** 2026-12-26 | **Sponsor:** Lê Hoàng Nam (Nhà sáng lập, CEO)

> **Cách đọc bản này.** Khác với v0.2, bản này dựa trên các quyết định đã được sponsor xác nhận (S4) và quy tắc chuyên môn đã được người kiểm duyệt xác nhận (S5). Các ký hiệu:
> - `[Cần xác nhận với <người>]`: chưa có quyết định của người có thẩm quyền.
> - `[Giả định: …]`: điều BA tự giả định. Mỗi giả định cũng có trong mục 13.
> - `[Phương án BA]`: cách làm tạm do BA chọn ngày 22/12/2026, chưa có người xác nhận. Hạng mục mở liên quan vẫn mở.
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
| 0.5 | 2026-12-20 | BA Team | Ghi thay đổi CR-01 (S8, S9): <br>- Gom mọi hạng vào **một khóa** có chức năng chọn hạng (cách C), mặc định hạng B. <br>- Đợt 1 mở **cả 7 hạng** (A1, A, B1, B, C1, C, D1/D2/D). Bỏ đợt 2 "khóa hạng A1". <br>- Giá khóa **0 đồng** (miễn phí). Bỏ chuyển khoản và xác nhận tiền khỏi đợt 1. <br>- OBJ-04, OBJ-05 và quy tắc quyết định ngày 30/4/2027 không còn đo được theo doanh thu: target mới để trống, chờ anh Nam (OI-14). <br>Sửa các mục 1, 3, 4, 6, 7, 8, 9, 10, 11, 13, 14, 16, 17, 18, 19, 20, 21, 22 và phụ lục A. | Chưa duyệt. **CR-01 cần anh Nam duyệt** (mục 20.1) |
| 0.6 | 2026-12-20 | BA Team | Ghi xác nhận của anh Nam (S10): **khóa ôn thi lái xe miễn phí**; các khóa khác về sau có thể thu phí. <br>- POL-11 thành "đã xác nhận". <br>- Quy trình chuyển khoản, POL-10, POL-13, A-04, R-09 giữ lại cho các khóa thu phí sau này, không áp dụng cho khóa lái xe. <br>- OI-14 bỏ câu hỏi "có thu phí không"; còn lại target mới và duyệt phần phạm vi của CR-01. <br>Sửa các mục 1, 4, 5, 7, 11, 13, 16, 17, 18, 20.1, 21, 22. | Chưa duyệt |
| 0.7 | 2026-12-22 | BA Team | Không đổi phạm vi, mục tiêu hay yêu cầu nghiệp vụ. <br>- Mục 7.1: thay flowchart bằng sơ đồ BPMN có làn; ghi phương án BA cho hai nhánh ngoại lệ (OI-06 vẫn mở). <br>- R-06: thêm kết quả kiểm tra câu nối trên Odoo. <br>- DEP-06: đã có mẫu bảng duyệt v0.1, chờ thầy Phúc góp ý. <br>Sửa các mục 4.4, 7.1, 15, 16, 22. | Chưa duyệt |
| 0.8 | 2026-12-23 | BA Team | Ghi thay đổi CR-02 (S11): bán khóa tiếng Anh Streamline English Departures giá 10.000 đồng, trả bằng chuyển khoản, kế toán xác nhận đã nhận tiền thì học viên mới vào học. Đã dựng trên bản thử. <br>- Thêm IS-08, quy trình 7.5, POL-15, R-13, R-14, OI-16 đến OI-18, bên liên quan "Kế toán". <br>- Sửa OS-03, OS-05, mục 4.3, 7.4, POL-10, POL-11, mục 20.1, 21. <br>- **Chưa đưa lên hệ thống thật:** nội dung khóa thuộc bản quyền Oxford University Press (R-13) | Chưa duyệt. **CR-02 cần anh Nam duyệt** (mục 20.1) |
| 0.9 | 2026-12-26 | BA Team | Không đổi phạm vi, mục tiêu, yêu cầu nghiệp vụ hay chính sách. <br>- Mục 7.1 bước 5: viết lại vòng sửa câu chưa đạt theo POL-06 (S5 §6). Thầy Phúc ghi lý do, chị Trang sửa, thầy duyệt lại; từ vòng 2 trở đi, nếu chỉ lời giải thích chưa đạt thì thầy tự viết lại `[Phương án BA]`; lô chỉ sang bước 6 khi mọi câu đã "Đạt". Câu "quay lại bước 4" của S4 §6 vẫn được ghi lại. <br>- Mục 4.4, 7.1: trỏ tới sơ đồ BPMN v0.2 ở `../03-supplementary/business-workflows/` (đường dẫn cũ `Workflow/...v0.1` không còn file). Thêm bảng ứng 7 bước của BRD với 12 bước của sơ đồ. | Chưa duyệt |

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
| S8 | `Danh-gia-gom-hang-va-khoa-tieng-Anh_VI.md`: đánh giá gom các hạng và khả năng mở khóa tiếng Anh, gửi anh Nam | 20/12/2026 | Đánh giá của BA: 3 cách gom, ảnh hưởng tới BRD, các câu Q1–Q4 cần sponsor quyết định |
| S9 | Yêu cầu thay đổi của nhóm dự án, chuyển qua BA: chọn cách C; mở mọi hạng từ đợt 1; giá 0 đồng. Cách C đã dựng xong trên bản thử | 20/12/2026 | **Yêu cầu thay đổi CR-01.** Chưa có xác nhận bằng văn bản của anh Nam |
| S10 | Xác nhận của anh Nam, chuyển qua nhóm dự án: khóa ôn thi lái xe miễn phí; các khóa khác có thể sẽ không miễn phí | 20/12/2026 | **Quyết định của sponsor** về giá (phần 3 của CR-01) |
| S11 | Câu hỏi của anh Nam (khóa thu phí có được hạch toán vào doanh thu, có liên kết với hóa đơn, kế toán không), và yêu cầu của nhóm dự án chuyển qua BA: làm khóa tiếng Anh giá 10.000 đồng, thêm chuyển khoản, kế toán xác nhận đã nhận tiền thì học viên vào học | 23/12/2026 | **Yêu cầu thay đổi CR-02.** Chưa có xác nhận bằng văn bản của anh Nam về giá và việc bán |

Trong các nguồn, mã việc cần làm (A-xx) và mã quyết định (D-xx) được ghi kèm tên nguồn, ví dụ "S4 A-04", để không nhầm với mã giả định (A-) và mã phụ thuộc (DEP-) của BRD này.

## 1. Tóm tắt điều hành

Streamline Store là một startup nhỏ đang bán hàng online trên Odoo. Sách ôn thi lái xe là nhóm hàng bán chạy của shop: khoảng 120 cuốn mỗi tháng. Riêng tháng 11/2026 có 37 lượt khách hỏi shop có khóa ôn thi trực tuyến không (S4 §2).

Công ty muốn bán khóa học trực tuyến trên chính nền tảng Odoo đang dùng, với hai ứng dụng eLearning và Survey (S1 §1). Đội ngũ còn mỏng và chưa có kinh nghiệm đào tạo. Một lần thử gõ tay 30 câu hỏi mất 5 giờ và có 3 lỗi (S4 §2). Theo ước tính, làm tay cả khóa mất khoảng 25 ngày làm việc (S4 §3).

**Hướng đi:**
- AI chuyển tài liệu gốc thành ngân hàng câu hỏi, tự đối chiếu đáp án với bản chính thức và soạn nháp lời giải thích.
- Giáo viên dạy lái xe duyệt từng câu.
- Nội dung đã duyệt được đưa lên Odoo, trong **một khóa ôn thi lý thuyết lái xe**. Học viên chọn hạng mình thi (mặc định hạng B) và đổi hạng được bất cứ lúc nào.

Bản thử ngày 17/12/2026 đã đưa cả 600 câu lên Odoo trong một ngày làm việc (S6 §5).

**Đợt 1:** một khóa ôn thi lý thuyết gồm 7 hạng (A1, A, B1, B, C1, C, D1/D2/D), ra mắt ngày 31/1/2027. Khóa **miễn phí (0 đồng)**; anh Nam đã xác nhận (S10). Việc gom 7 hạng vào một khóa và mở cả 7 hạng từ đợt 1 còn chờ anh Nam duyệt (CR-01). Các khóa khác về sau, như tiếng Anh, có thể thu phí (S10). Ngân sách 25 triệu đồng đã được duyệt (S4 §3, §7).

**Khóa thu phí (CR-02, chờ duyệt):** khóa tiếng Anh Streamline English Departures giá 10.000 đồng đã được dựng trên bản thử. Học viên mua trên website, trả bằng chuyển khoản, và vào học sau khi kế toán xác nhận đã nhận tiền. Mỗi lần bán tạo ra đơn hàng, hóa đơn và bút toán doanh thu trong Odoo, nên doanh thu khóa học được ghi vào sổ sách của công ty. Khóa **chưa được bán thật**, vì sách và bài nghe thuộc bản quyền Oxford University Press (R-13).

Trước CR-01, đợt 1 là khóa hạng B giá 199.000 đồng, mục tiêu 100 học viên trả tiền trước 30/4/2027. Vì khóa miễn phí, mục tiêu doanh thu này không còn đo được. Target mới chờ anh Nam đặt (OI-14).

**Quyết định cần sponsor đưa ra:**
1. Duyệt mục tiêu, phạm vi và các yêu cầu bắt buộc trong tài liệu này, gồm thay đổi CR-01 (mục 20.1).
2. Đặt lại mục tiêu cho khóa lái xe miễn phí (OI-14).
3. Quyết định hạn cập nhật theo đề thi mới (OI-01).
4. Quyết định các chính sách còn trống cho khóa miễn phí: thời hạn học, ai được ghi danh (OI-02).
5. Duyệt CR-02 (khóa tiếng Anh thu phí) và chọn cách xử lý bản quyền trước khi bán thật (OI-16, OI-18).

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

**"Ra mắt"** nghĩa là khóa học đã công khai trên website và học viên ghi danh được. Trước CR-01 là "mua được" (S4 §11); định nghĩa mới chờ anh Nam duyệt. **Thời gian ra mắt** tính từ ngày có đủ tài liệu gốc đến ngày ra mắt (S4 §3).

| ID | Mục tiêu | KPI | Baseline (nguồn) | Target | Hạn | Owner |
|---|---|---|---|---|---|---|
| OBJ-01 | Ra mắt khóa học nhanh | Số ngày làm việc để ra mắt một khóa 600 câu | Khoảng 25 ngày nếu làm tay, ước tính từ lần thử (S4 §3) `[OI-11: cách tính]` | ≤ 10 ngày làm việc | Khóa gộp 7 hạng ra mắt 31/1/2027 | Chị Trang `[Giả định: A-09]` |
| OBJ-02 | Không sai đáp án | Số câu sai đáp án hoặc sai hình bị phát hiện sau khi ra mắt | 3 lỗi trên 30 câu khi làm tay (S4 §2) | 0 | Mỗi khóa | Thầy Phúc (S4 §5) |
| OBJ-03 | Ít lỗi trình bày | Số lỗi chính tả, định dạng sau khi ra mắt; thời gian sửa | Chưa có (S4 §3) | ≤ 5 lỗi mỗi khóa; sửa trong 2 ngày làm việc | Mỗi khóa | Chị Trang `[Giả định: A-09]` |
| OBJ-04 | Có người học | Số học viên đã ghi danh. Trước CR-01: số học viên đã trả tiền, target 100 | 0 | `TBD` (OI-14) | 30/4/2027 | Anh Nam `[Giả định: A-09]` |
| OBJ-05 | Phục vụ nhiều hạng | Số học viên theo từng hạng (đề xuất của BA, S8 §4). Trước CR-01: số khóa đang bán, target 2 (hạng B, A1) trước 30/6/2027 | 0 | `TBD` (OI-14) | `TBD` | Anh Nam |

**Quy tắc quyết định sau khóa đầu tiên** (S4 §3):
- Trước CR-01: đến 30/4/2027, nếu có **ít nhất 100 học viên trả tiền** và **tỉ lệ khiếu nại hoặc hoàn tiền không quá 5%**, công ty làm tiếp khóa hạng A1; nếu không đạt thì dừng mở rộng.
- Theo CR-01, mọi hạng đã có từ đợt 1 và khóa không thu tiền, nên quy tắc này không còn áp dụng được. Ngày 30/4/2027 sẽ quyết định điều gì, dựa trên số liệu nào: **chờ anh Nam (OI-14)**.

> **Lưu ý của BA về OBJ-01.** Theo POL-08, lời giải thích đưa tới học viên phải được soạn mới, nên phải duyệt đủ 600 câu. Bộ 250 câu (A1, A) và 300 câu (B1) nằm trong bộ 600 câu, nên mở 7 hạng **không thêm câu cần duyệt**. Thầy Phúc chỉ cần kiểm tra thêm danh sách câu điểm liệt và cấu trúc đề của 6 hạng còn lại, khoảng 1–2 giờ (S8 §4). Với khoảng 50 câu mỗi giờ (S5 §8) và tối đa 10 giờ mỗi tuần của thầy Phúc (S4 §5), riêng việc duyệt đã mất khoảng 6–7 ngày làm việc. Target 10 ngày khả thi nhưng rất sát (R-07, OI-11).

## 4. Phạm vi

### 4.1 Trong phạm vi

| ID | Nội dung | Nguồn |
|---|---|---|
| IS-01 | Một khóa ôn thi lý thuyết lái xe gồm 7 hạng: A1, A, B1, B, C1, C và D1/D2/D (chung một đề). Mỗi hạng dùng đúng bộ câu của hạng đó, đều lấy từ bộ 600 câu chính thức. Trước CR-01: chỉ hạng B | S4 §4, D-02; S9 (CR-01) |
| IS-02 | Nội dung của mỗi hạng: bài hướng dẫn cấu trúc đề, luyện tập, ôn câu sai, thi thử đúng luật của hạng đó | S4 §4; S9 |
| IS-03 | Khóa đặt trên website của shop hiện có, **miễn phí (0 đồng)** (anh Nam xác nhận, S10); học viên có tài khoản tự ghi danh, không cần nhân viên. Trước CR-01: giá 199.000 đồng, nhận chuyển khoản, nhân viên xác nhận tiền về rồi mở khóa | S4 §4, D-03; S9 (CR-01) |
| IS-04 | Quy trình làm khóa: xác nhận quy định → AI soạn nháp → người kiểm duyệt → đưa lên Odoo → ra mắt | S4 §6 |
| IS-05 | Cập nhật khóa theo đề thi mới áp dụng từ 1/3/2027, cho mọi hạng trong khóa | S4 §4; S9 |
| IS-06 | Báo cáo hằng tuần cho sponsor | S4 §8 |
| IS-07 | Chọn hạng trong khóa: mặc định hạng B, đổi hạng bất cứ lúc nào; học viên chỉ thấy bài và tiến độ của hạng đang chọn | S8 §3 (cách C); S9 |
| IS-08 | **(CR-02, chờ duyệt)** Bán khóa tiếng Anh Streamline English Departures giá 10.000 đồng. Học viên mua trên website, trả bằng chuyển khoản. Kế toán xác nhận đã nhận tiền thì học viên mới vào học. Mỗi lần bán có đơn hàng, hóa đơn và bút toán doanh thu trong Odoo. Chỉ trên bản thử cho tới khi giải quyết xong bản quyền (R-13) | S11 |

### 4.2 Ngoài phạm vi

| ID | Nội dung | Lý do | Nguồn |
|---|---|---|---|
| OS-01 | Xây lại website hoặc hệ thống bán hàng | Dùng lại shop hiện có | S1 §2; S4 §4 |
| OS-02 | Ứng dụng di động riêng | Học viên dùng web trên điện thoại | S4 §4 |
| OS-03 | Cổng thanh toán trực tuyến (thẻ, ví điện tử). Nhận chuyển khoản cho khóa lái xe | Khóa lái xe miễn phí (S10). Khóa thu phí trả bằng chuyển khoản theo CR-02 (IS-08); cổng thanh toán trực tuyến để sau | S4 §4; S10; S11 |
| OS-04 | Thi thực hành, sa hình, mô phỏng tình huống | Ngoài phạm vi đợt này | S4 §4 |
| OS-05 | Khóa kỹ năng ngắn hạn. Khóa tiếng Anh, trừ phần bán thử của CR-02 (IS-08) | Đợt này chỉ đánh giá Odoo làm được tới đâu (xem 4.4). Chức năng chọn hạng được làm theo kiểu chung để dùng lại cho trình độ tiếng Anh (S8 §5.1). Các khóa này có thể thu phí (S10) | S4 §4; S8; S10; S11 |
| OS-06 | Chứng chỉ hoàn thành | Học viên dễ nhầm là giấy tờ có giá trị | S4 D-04; S5 §8 |
| OS-07 | Bảng xếp hạng, email nhắc học | Để sau | S4 §4 |
| OS-08 | Sửa mã gốc của Odoo | Ràng buộc C-01 | S4 §4 |

### 4.3 Phân giai đoạn

| Đợt | Nội dung | Hạn | Điều kiện |
|---|---|---|---|
| 1 | Khóa gộp 7 hạng theo đề hiện hành, miễn phí | Ra mắt 31/1/2027 | DEP-01 (máy chủ, email) xong trước 20/1/2027; anh Nam duyệt CR-01 |
| 1b | Cập nhật mọi hạng theo đề mới (hạng B: 50 câu; các hạng khác: `TBD`, OI-03) | `TBD`: "trước 1/3/2027" (S4 §7) hay "10 ngày làm việc sau khi có văn bản" (S5 §7) | **OI-01**. Phụ thuộc DEP-02, DEP-03 |

| CR-02 | Khóa tiếng Anh thu phí 10.000 đồng, chuyển khoản, kế toán xác nhận (IS-08) | Bản thử: xong ngày 23/12/2026. Bán thật: `TBD` | Anh Nam duyệt CR-02 (OI-16); có giấy phép hoặc nội dung tự soạn (OI-18); kế toán chốt thuế và hóa đơn (OI-17); có tài khoản ngân hàng thật |

Đợt 2 "khóa hạng A1" của v0.4 được bỏ, vì hạng A1 đã có trong đợt 1 (CR-01).

### 4.4 Sản phẩm phân tích bàn giao (không phải yêu cầu nghiệp vụ)

S1 §4 yêu cầu một bộ tài liệu để cả nhóm hiểu bài toán:
1. Bức tranh tổng thể: BRD này.
2. Quy trình phối hợp Người làm nội dung + AI + Odoo: mục 7 và sơ đồ BPMN `../03-supplementary/business-workflows/Workflow-LamKhoaHoc_OdooAICourse_v0.2.bpmn`.
3. Đánh giá Odoo làm được tới đâu với các môn khác, như tiếng Anh: tài liệu riêng. S6 §4 đã có kết quả bước đầu.

## 5. Các bên liên quan

| Bên liên quan | Vai trò | Mối quan tâm | Ảnh hưởng | Cách làm việc |
|---|---|---|---|---|
| Lê Hoàng Nam | Sponsor; quyết định ra mắt; ký BRD (2 giờ/tuần) | Doanh thu, tốc độ ra mắt, rủi ro pháp lý | Cao | Duyệt tài liệu, báo cáo tuần |
| Phạm Thu Trang | Người làm nội dung; chủ trì vận hành khóa học (20 giờ/tuần) | Không phải gõ lại; ít lỗi | Cao | Góp ý BRD, workshop |
| Võ Minh Khôi | Quản trị Odoo (bán thời gian, thuê ngoài, 8 giờ/tuần); đưa nội dung lên Odoo | Hệ thống ổn định, không đụng dữ liệu shop | Trung bình | Góp ý BRD, kiểm tra hệ thống |
| Thầy Nguyễn Văn Phúc | Giáo viên lái xe, kiểm duyệt nội dung (tối đa 10 giờ/tuần, 250.000 đồng/giờ) | Đúng chuyên môn, duyệt nhanh | Cao, về chuyên môn | Buổi làm việc, bảng duyệt |
| Thầy Trần Đức Long | Người duyệt thay (dự kiến, chưa thỏa thuận) | — | Thấp | `[OI-07]` |
| Đỗ Thanh Hà | Bán hàng, chăm sóc khách hàng; trả lời học viên. Xác nhận chuyển khoản chỉ khi có khóa thu phí, không phải khóa lái xe (S10) | Trả lời học viên nhanh, ít khiếu nại | Trung bình | **Chưa được hỏi** `[OI-02, OI-09]` |
| Học viên | Người ghi danh và học khóa, theo hạng mình thi | Đậu kỳ thi; học trên điện thoại | Cao, quyết định số học viên (OBJ-04) | Mới biết qua lời giáo viên `[OI-09]` |
| Kế toán (chưa xác định người) | Với khóa thu phí (CR-02): đối chiếu sao kê, xác nhận đơn để mở khóa, xuất hóa đơn, ghi nhận thanh toán | Ghi nhận đúng doanh thu, thuế, hóa đơn | Trung bình | **Chưa được hỏi** `[OI-17]` |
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
| Xác nhận chuyển khoản, mở khóa cho học viên (chỉ cho khóa thu phí; không dùng cho khóa lái xe) | I | — | C | — | R | S4 §4, §5 `[Cần xác nhận A với anh Nam]` |
| Theo dõi văn bản quy định mới | I | I | — | R | — | S4 §10 `[Cần xác nhận A; OI-04]` |
| Cập nhật khóa khi quy định đổi | A | R | R | R | I | S5 §7 `[Giả định: anh Nam là A]` |
| Báo cáo tuần | I | R | C | — | C | S4 §8 `[Giả định: chị Trang lập; A-09]` |
| Duyệt BRD | A | C | C | — | — | S4 §1 |

## 6. Hiện trạng (as-is)

**Hệ thống** (S6 §1):

| Môi trường | Hiện trạng |
|---|---|
| Hệ thống chạy thật | Odoo CE 20.0 trên máy chủ ảo thuê, 2 nhân CPU, 4 GB RAM. Có Website, eCommerce. Chỉ có COD. Chưa gửi được email; shop báo đơn qua điện thoại và Zalo |
| Bản sao để thử | Trên máy anh Khôi, phục hồi từ bản sao lưu ngày 10/12/2026. Bản thử khóa học làm trên một bản sao riêng. Từ 20/12/2026, bản thử có **một khóa "Ôn thi lý thuyết lái xe" gồm 7 hạng**, mặc định hạng B, có nút đổi hạng (cách C, S9). 7 khóa riêng trước đó đã được gỡ khỏi website nhưng chưa xóa. Khóa **miễn phí (0 đồng)**; ai đăng nhập cũng ghi danh được; chưa cài chức năng bán khóa học |

**Quy trình làm khóa học:** chưa có. Lần duy nhất là chị Trang thử gõ tay 30 câu: mất 5 giờ, có 3 lỗi (S4 §2).

**Khối lượng:** 600 câu trong bộ câu hỏi chính thức, 318 câu có hình. Mỗi đề hạng B rút 30 câu (S6 §2; S5 §2). Hạng A1, A dùng bộ 250 câu, hạng B1 dùng bộ 300 câu; cả hai bộ đều nằm trong bộ 600 câu (S8 §4).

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
5. Thầy Phúc duyệt theo lô. Câu chưa đạt được sửa rồi duyệt lại theo POL-06 (S5 §6). S4 §6 gọi vòng này là "quay lại bước 4":
   - Thầy Phúc ghi lý do. Chị Trang sửa; lời giải thích có thể nhờ AI soạn lại. Câu hỏi, đáp án và hình chỉ được sửa cho khớp bản PDF.
   - Thầy Phúc duyệt lại. Từ vòng 2 trở đi, nếu chỉ lời giải thích chưa đạt thì thầy tự viết lại `[Phương án BA: cách đếm vòng chờ thầy Phúc xác nhận]`.
   - Lô chỉ sang bước 6 khi mọi câu trong lô đã "Đạt".
6. Anh Khôi đưa nội dung đã duyệt lên bản thử. Thầy Phúc và chị Trang làm thử như học viên.
7. Anh Nam duyệt; khóa (hoặc hạng mới trong khóa) được công khai cho học viên ghi danh. **Kết thúc.**

Mở thêm một hạng hoặc một trình độ về sau đi theo đúng quy trình này. Kết quả là một hạng mới **trong khóa đang có**, không phải một khóa mới.

![Quy trình làm và ra mắt khóa học](../03-supplementary/business-workflows/Workflow-LamKhoaHoc_OdooAICourse_v0.2.png)

File BPMN để sửa: `../03-supplementary/business-workflows/Workflow-LamKhoaHoc_OdooAICourse_v0.2.bpmn` (mở bằng bpmn.io). Sơ đồ chia 7 bước trên thành 12 bước: bước 1–4 giữ nguyên số, bước 5 ứng với 5–8, bước 6 ứng với 9–10, bước 7 ứng với 11–12.

**Ngoại lệ** `[Phương án BA]`, chờ thầy Phúc và anh Nam xác nhận (OI-06):
- Lỗi phát hiện ở bước 6: chỉ câu có lỗi quay về sửa rồi duyệt lại. Các câu khác giữ nguyên.
- Anh Nam không duyệt ở bước 7: khóa chưa công khai; các câu được nêu lỗi quay về sửa. Khi nào tạm dừng hoặc hủy khóa: `TBD`.

### 7.2 Quy trình con: cập nhật khi quy định đổi (S5 §7)

- **Trigger:** có văn bản chính thức mới.
- **Cách làm:** không gỡ khóa đang mở. Cập nhật trong 10 ngày làm việc, cho mọi hạng bị ảnh hưởng, và thông báo cho học viên.
- **Trong giai đoạn chuyển tiếp:** đến hết 28/2/2027, khóa có cả đề theo cấu trúc cũ và cấu trúc mới.

### 7.3 Quy trình ghi danh và chọn hạng (CR-01)

Học viên tạo tài khoản (nhận email xác nhận, DEP-01) → vào khóa và ghi danh miễn phí → thấy hạng B (mặc định) → đổi sang hạng mình thi nếu cần → học và thi thử theo hạng đó. Hệ thống nhớ hạng đã chọn của từng học viên. Tiến độ tính theo hạng đang học.

Quy trình chuyển khoản và xác nhận tiền của v0.4 (S4 §4, D-03) không dùng cho khóa lái xe, vì khóa này miễn phí (S10). Quy trình này dùng cho khóa thu phí, chi tiết ở mục 7.5 (CR-02), cùng các chính sách đi kèm (POL-10, POL-13, OI-02).

### 7.4 Thay đổi cho từng bên

| Bên | Thay đổi |
|---|---|
| Chị Trang | Từ gõ tay sang gom tài liệu và kiểm tra bản nháp của AI |
| Thầy Phúc | Duyệt theo lô trên bảng duyệt, không phải soạn từ đầu |
| Chị Hà | Thêm việc trả lời học viên về khóa học, kể cả cách chọn và đổi hạng. Không phải xác nhận chuyển khoản trong đợt 1 |
| Anh Khôi | Thêm việc vận hành eLearning và Survey; nâng cấp máy chủ, cài email |
| Học viên | Có khóa ôn thi trực tuyến miễn phí trên shop, chọn đúng hạng mình thi |
| Kế toán (CR-02) | Thêm việc xác nhận chuyển khoản cho khóa thu phí trong Odoo, xuất hóa đơn, ghi nhận thanh toán. Cần quyền Bán hàng và Hóa đơn |

### 7.5 Quy trình mua khóa thu phí bằng chuyển khoản (CR-02)

1. **Học viên:** mở trang khóa, thấy giá, bấm "Thêm vào giỏ", đăng nhập hoặc tạo tài khoản, chọn "Chuyển khoản ngân hàng".
2. **Hệ thống:** tạo đơn hàng ở trạng thái "đã gửi báo giá", hiện số tài khoản của công ty và mã đơn để ghi vào nội dung chuyển khoản. Học viên **chưa** vào học được.
3. **Học viên:** chuyển khoản, ghi mã đơn ở nội dung.
4. **Kế toán:** đối chiếu sao kê ngân hàng với mã đơn và số tiền, rồi xác nhận đơn.
5. **Hệ thống:** ngay khi đơn được xác nhận, ghi danh học viên vào khóa.
6. **Kế toán:** tạo hóa đơn từ đơn hàng và ghi nhận thanh toán vào sổ ngân hàng. Bút toán: Nợ 131 Phải thu / Có 511 Doanh thu; sau đó Nợ 112 Ngân hàng / Có 131.

Giỏ hàng có khóa học thì không cho chọn thanh toán khi nhận hàng (COD), kể cả khi giỏ có thêm sách: COD xác nhận đơn ngay, nên học viên sẽ vào học trước khi trả tiền (POL-10, POL-15).

Ngoại lệ chưa có chính sách: chuyển thiếu hoặc thừa tiền, quên ghi mã đơn, học viên muốn hoàn tiền (POL-13, OI-02). Khi hoàn tiền, kế toán lập hóa đơn điều chỉnh giảm; Odoo không tự gỡ học viên khỏi khóa, nên phải gỡ bằng tay.

## 8. Phân tích gap

| Lĩnh vực | As-is | To-be | Gap | Đáp ứng bởi |
|---|---|---|---|---|
| Sản xuất nội dung | Chưa có; gõ tay chậm và sai | AI soạn nháp, máy đối chiếu đáp án | Không có cách làm nhanh và đúng | BR-01, BR-10 |
| Kiểm duyệt | Không có | Duyệt từng câu theo tiêu chí, có lưu vết | Không có quy trình và tiêu chí | BR-08, BR-09, BR-11 |
| Chấm điểm thi thử | Odoo chấm theo phần trăm | Đúng cấu trúc đề và luật câu điểm liệt | Thiếu luật trượt đặc thù | BR-02, BR-15 |
| Học tập | — | Giải thích đáp án, ôn câu sai, học trên điện thoại | Odoo không có sẵn giải thích và ôn câu sai (S6 §4) | BR-04, BR-05, BR-06, BR-16 |
| Ghi danh | Chưa gửi được email | Tự tạo tài khoản và ghi danh miễn phí, nhận email tài khoản | Thiếu email | BR-07, DEP-01 |
| Nhiều hạng | Mỗi hạng một khóa riêng; Odoo tính tiến độ trên mọi bài của khóa | Một khóa, chọn hạng, tiến độ theo hạng | Odoo không có sẵn chức năng chọn hạng (S8 §3) | BR-19 |
| Thay đổi quy định | Không có | Cập nhật trong hạn, có thông báo | Không có quy trình | BR-12, BR-13 |
| Quản lý | Không có số liệu | Báo cáo tuần, tách theo hạng | Không có báo cáo | BR-14 |

## 9. Yêu cầu nghiệp vụ

MoSCoW: M = Must, S = Should, C = Could, W = Won't (đợt này).

| ID | Yêu cầu | Mục tiêu | Ưu tiên | Nguồn | Trạng thái |
|---|---|---|---|---|---|
| BR-01 | Công ty phải mở cho học viên một khóa ôn thi lý thuyết lái xe gồm 7 hạng. Mỗi hạng có đủ bộ câu của hạng đó, lấy từ bộ 600 câu chính thức, giữ nguyên văn | OBJ-04, OBJ-05 | M | S4 §4, §9; S5 §2; S9 | Nội dung câu hỏi: đã xác nhận. Phạm vi 7 hạng: **chờ duyệt CR-01** |
| BR-02 | Học viên phải làm được bài thi thử đúng cấu trúc đề và luật đạt đang áp dụng **của hạng đang chọn** (POL-02, bảng 11.1). Sai câu điểm liệt là trượt | OBJ-02, OBJ-04 | M | S4 §4 (1); S5 §2 | Hạng B: đã xác nhận. 6 hạng còn lại: chờ thầy Phúc kiểm tra (OI-15) |
| BR-03 | Câu hỏi có hình phải hiển thị đúng hình của câu đó | OBJ-02 | M | S4 §4 (2); S5 §5 | Đã xác nhận |
| BR-04 | Học viên phải được xem lời giải thích sau khi trả lời | OBJ-04 | M | S4 §4 (3) | Đã xác nhận |
| BR-05 | Học viên phải ôn lại được các câu mình đã làm sai | OBJ-04 | M | S4 §4 (4) | Đã xác nhận |
| BR-06 | Học viên phải học được trên điện thoại | OBJ-04 | M | S4 §4 (5); S5 §8 | Đã xác nhận |
| BR-07 | Học viên phải tự tạo tài khoản, ghi danh và vào học được, không cần nhân viên. Trước CR-01: tự mua, nhân viên xác nhận chuyển khoản | OBJ-04 | M | S4 §4 (6), D-03; S9 | **Chờ duyệt CR-01**. Chính sách đi kèm: OI-02 |
| BR-08 | Không câu hỏi, đáp án, hình hay lời giải thích nào được đến tay học viên khi chưa được người kiểm duyệt đánh dấu "Đạt" theo tiêu chí ở POL-05 | OBJ-02, OBJ-03 | M | S1 §4; S4 §6; S5 §5 | Đã xác nhận |
| BR-09 | Công ty phải biết ai đã duyệt câu nào, vào ngày nào | OBJ-02 | M | S4 §9 | Đã xác nhận |
| BR-10 | Người làm nội dung không phải gõ lại câu hỏi và đáp án. Tài liệu gốc được chuyển thành dữ liệu câu hỏi, đáp án được đối chiếu tự động với bản chính thức, và lời giải thích được soạn nháp có AI hỗ trợ | OBJ-01, OBJ-02 | M | S1 §2; S4 §6 bước 4 | Đã xác nhận |
| BR-11 | Văn bản quy định và luật chấm điểm phải được người kiểm duyệt xác nhận trước khi soạn nội dung | OBJ-02 | M | S4 §6 bước 2 | Đã xác nhận |
| BR-12 | Khi có văn bản quy định mới, mọi hạng bị ảnh hưởng phải được cập nhật trong 10 ngày làm việc, và học viên được thông báo | OBJ-02 | M | S5 §7 | Đã xác nhận. Liên quan OI-01 |
| BR-13 | Đến hết 28/2/2027, khóa phải có cả đề theo cấu trúc cũ và cấu trúc mới | OBJ-04 | S | S5 §7 | Chờ quyết định về hạn (OI-01) và về đề cũ sau 1/3/2027 (OI-04) |
| BR-14 | Sponsor phải xem được mỗi tuần, **tách theo hạng**: số học viên mới, tỉ lệ đạt thi thử, 10 câu bị sai nhiều nhất; và số câu chờ duyệt. Trước CR-01 có thêm số học viên đã trả tiền và doanh thu | OBJ-04, OBJ-05 | S | S4 §8; S8 §4 | Chỉ số: đã xác nhận. Tách theo hạng, bỏ doanh thu: chờ duyệt CR-01 |
| BR-15 | Học viên phải biết câu nào là câu điểm liệt | OBJ-04 | S | S5 §8 | Ý kiến chuyên môn, `[Cần xác nhận ưu tiên với anh Nam]` |
| BR-16 | Bài thi thử phải giống phần mềm sát hạch thật về cách làm bài: có đồng hồ đếm ngược, chuyển qua lại giữa các câu | OBJ-04 | S | S5 §8 | Ý kiến chuyên môn, `[Cần xác nhận ưu tiên với anh Nam]` |
| BR-17 | Cấp chứng chỉ hoàn thành | — | W | S4 D-04 | Không làm |
| BR-18 | Bảng xếp hạng, email nhắc học | — | W | S4 §4 | Để sau |
| BR-19 | Trong khóa, học viên phải chọn được hạng mình thi, mặc định hạng B, và đổi hạng bất cứ lúc nào. Học viên chỉ thấy bài của hạng đang chọn. Tiến độ và việc hoàn thành khóa tính theo hạng đó. Hệ thống nhớ hạng đã chọn của từng học viên | OBJ-04, OBJ-05 | M | S8 §3 (cách C); S9 | **Chờ duyệt CR-01**. Đã làm được trên bản thử (A-10) |

## 10. Yêu cầu của các bên liên quan (mức nghiệp vụ)

| ID | Bên liên quan | Nhu cầu | Truy vết BR | Ưu tiên | Nguồn |
|---|---|---|---|---|---|
| SR-01 | Thầy Phúc | Duyệt theo lô, mỗi lô không quá 100 câu, mỗi câu ghi được kết quả (Đạt / Sửa) và lý do | BR-08, BR-09 | M | S5 §8 |
| SR-02 | Thầy Phúc | Máy đối chiếu đáp án trước, để thầy chỉ xem kỹ những câu máy không khẳng định được | BR-10 | M | S5 §8 |
| SR-03 | Chị Trang | Không phải gõ lại câu hỏi và đáp án | BR-10 | M | S1 §2 |
| SR-04 | Học viên | Học từng lần ngắn, 10–15 phút, trên điện thoại | BR-06 | M | S5 §8 (theo giáo viên) |
| SR-05 | Học viên | Hiểu vì sao đáp án đúng; lời giải thích không dạy mẹo đoán đáp án | BR-04 | M | S5 §5, §8 |
| SR-06 | Anh Nam | Báo cáo tuần để quyết định ngày 30/4/2027 | BR-14 | S | S4 §3, §8 |
| SR-07 | Chị Hà | Trả lời được học viên về cách ghi danh, chọn và đổi hạng. Trước CR-01: xác nhận chuyển khoản và mở khóa nhanh | BR-07, BR-19 | M | S4 §4; S9 `[Cần xác nhận với chị Hà; OI-09]` |
| SR-08 | Anh Khôi | Đưa khóa học lên hệ thống thật mà không ảnh hưởng dữ liệu và đơn hàng của shop | BR-01 | M | S6 §1 |
| SR-09 | Học viên | Vào khóa là biết ngay mình đang học hạng nào, và đổi hạng mà không mất kết quả đã học | BR-19 | M | S8 §3; S9 |

## 11. Chính sách và quy tắc nghiệp vụ (mức nghiệp vụ)

Chi tiết từng quy tắc và bảng quyết định chấm điểm sẽ nằm trong SRS.

| ID | Chính sách / quy tắc | Căn cứ | Owner |
|---|---|---|---|
| POL-01 | Câu hỏi chỉ lấy từ bộ 600 câu chính thức, giữ nguyên văn | Công văn 2262/CSGT-P5 (07/5/2025); S4 §9; S5 §2 | Thầy Phúc |
| POL-02 | Luật đạt đang áp dụng đến hết 28/2/2027: mỗi đề đúng 1 câu điểm liệt, câu bỏ trống tính là sai. Theo hạng: xem bảng 11.1. Hạng B: 30 câu, phải đúng 27, 20 phút, số câu theo chương 8 / 1 / 1 / 1 / 1 / 9 / 9 | Công văn 2262; S5 §2 | Thầy Phúc |
| POL-03 | Danh sách câu điểm liệt lấy theo phụ lục Công văn 2262, không theo bất kỳ ứng dụng nào. Hạng A1, A: 20 câu; hạng B1: 30 câu; hạng B, C1, C, D1/D2/D: 60 câu | Công văn 2262, Phụ lục III; S5 §4, Phụ lục | Thầy Phúc |
| POL-04 | Đề hạng B từ 1/3/2027 (dự kiến): 50 câu, phải đúng 45, 33 phút. Chưa rõ còn câu điểm liệt hay không; có thể có câu hỏi xem clip và câu nối. Đề mới của các hạng khác: `TBD` | Thông tư 108/2026/TT-BCA (chưa có toàn văn); S5 §3 | Thầy Phúc `[OI-03]` |
| POL-05 | Một câu **đạt** khi đủ 5 điều: <br>1. Câu hỏi và đáp án đúng nguyên văn. <br>2. Đáp án đúng khớp phần gạch chân trong bản PDF. <br>3. Hình đúng là hình của câu đó. <br>4. Câu đúng chương và đánh dấu điểm liệt đúng. <br>5. Lời giải thích không mâu thuẫn với đáp án, dễ hiểu, không dạy mẹo. | S5 §5 | Thầy Phúc |
| POL-06 | Câu bị từ chối: thầy Phúc ghi lý do → chị Trang sửa (lời giải thích có thể nhờ AI soạn lại) → thầy duyệt lại. Sau 2 vòng mà vẫn chưa đạt thì thầy Phúc tự viết lời giải thích. Câu hỏi, đáp án và hình chỉ được sửa cho khớp bản PDF | S5 §6 | Thầy Phúc |
| POL-07 | Khi quy định đổi: không gỡ khóa; cập nhật trong 10 ngày làm việc; thông báo cho học viên. Với khóa thu phí: cập nhật miễn phí cho học viên đã mua | S5 §7 | Anh Nam `[Giả định: A-09]` |
| POL-08 | Không đưa tới học viên ảnh và lời giải thích lấy từ nguồn chưa được phép, **kể cả khi khóa miễn phí**. Lời giải thích dùng trong khóa do AI soạn mới và thầy Phúc duyệt | S4 §9, D-05 (ghi "khi bán"). Áp dụng cho khóa miễn phí là cách hiểu của BA `[Cần xác nhận với anh Nam]` | Anh Nam |
| POL-09 | Chỉ đưa tài liệu công khai vào công cụ AI. Không đưa dữ liệu học viên vào công cụ AI | S4 §9 | Anh Nam |
| POL-10 | Với khóa thu phí (các khóa khác ngoài lái xe): nhận chuyển khoản, không nhận COD; chỉ mở khóa sau khi đã xác nhận tiền về. **Không áp dụng cho khóa lái xe.** Theo CR-02, người xác nhận tiền về là kế toán (trước đây ghi là chị Hà, OI-16). Không nhận COD kể cả khi giỏ có thêm sách (mục 7.5) | S4 §4, D-03; S10; S11 | Anh Nam |
| POL-11 | Giá khóa ôn thi lái xe: **0 đồng** (miễn phí) cho mọi hạng. **Anh Nam đã xác nhận.** Trước CR-01: 199.000 đồng cho khóa hạng B. Các khóa khác có thể có giá; giá đặt khi mở khóa đó. Odoo đặt giá theo khóa, nên một khóa chỉ có một giá (S8 §1, Q3). Khóa tiếng Anh Streamline English Departures: **10.000 đồng**, chưa tính thuế GTGT (CR-02) `[Cần xác nhận với anh Nam]` | S4 §4; S10; S11 | Anh Nam |
| POL-12 | Không cấp chứng chỉ hoàn thành | S4 D-04 | Anh Nam |
| POL-13 | Thời hạn học, ai được ghi danh (mọi người có tài khoản hay chỉ khách của shop): `TBD`. Hoàn tiền, thời gian mở khóa sau chuyển khoản, chuyển sai tiền, hóa đơn: chỉ cần cho khóa thu phí, trước khi mở khóa thu phí đầu tiên | S9; S10 | Anh Nam `[OI-02]` |
| POL-14 | Hạng mặc định khi học viên vào khóa lần đầu: hạng B | S9; S8 §1 | Anh Nam `[Chờ duyệt CR-01]` |
| POL-15 | Mỗi lần bán khóa thu phí phải có đơn hàng, hóa đơn và ghi nhận thanh toán trong Odoo, để doanh thu khóa học vào sổ sách của công ty. Thuế suất, tài khoản doanh thu riêng cho đào tạo, hóa đơn điện tử, thời điểm ghi nhận doanh thu: `TBD` (OI-17) | S11 | Anh Nam, kế toán `[Chờ duyệt CR-02]` |

### 11.1 Cấu trúc đề theo hạng, áp dụng đến hết 28/2/2027

Số câu theo phần: quy định chung / điểm liệt / văn hóa giao thông / kỹ thuật lái xe / cấu tạo sửa chữa / báo hiệu / sa hình. Hạng A1, A, B1 có một câu chung cho "kỹ thuật lái xe hoặc cấu tạo sửa chữa", nên chỉ có 6 phần.

| Hạng | Bộ câu | Số câu theo phần | Tổng | Phải đúng | Thời gian | Câu điểm liệt |
|---|---|---|---|---|---|---|
| A1 | 250 | 8 / 1 / 1 / 1 (gộp) / 8 / 6 | 25 | 21 | 19 phút | 20 |
| A | 250 | 8 / 1 / 1 / 1 (gộp) / 8 / 6 | 25 | 23 | 19 phút | 20 |
| B1 | 300 | 8 / 1 / 1 / 1 (gộp) / 8 / 6 | 25 | 23 | 19 phút | 30 |
| B | 600 | 8 / 1 / 1 / 1 / 1 / 9 / 9 | 30 | 27 | 20 phút | 60 |
| C1 | 600 | 10 / 1 / 1 / 2 / 1 / 10 / 10 | 35 | 32 | 22 phút | 60 |
| C | 600 | 10 / 1 / 1 / 2 / 1 / 14 / 11 | 40 | 36 | 24 phút | 60 |
| D1, D2, D | 600 | 10 / 1 / 1 / 2 / 1 / 16 / 14 | 45 | 41 | 26 phút | 60 |

Căn cứ: số câu theo phần khớp với báo chí dẫn Công văn 2262. Số câu phải đúng và thời gian lấy theo dữ liệu đang dùng trên bản thử, chưa có văn bản đối chiếu. Chỉ hạng B đã được thầy Phúc xác nhận (S5 §2). 6 hạng còn lại cần thầy kiểm tra (**OI-15**).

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
| A-04 | Với các khóa thu phí sau này: bán khóa học bằng chuyển khoản làm được trên shop hiện có. Chưa thử; không cần cho khóa lái xe vì khóa này miễn phí (S10) | Không thu phí được khi cần | Anh Khôi |
| A-05 | Tắt được việc cấp chứng nhận khi đậu bài thi thử. Bản thử hiện vẫn cấp (S6 §6) | Vi phạm POL-12 | Anh Khôi |
| A-06 | Thầy Phúc duyệt được khoảng 50 câu mỗi giờ (S5 §8) | Không đạt OBJ-01 | Thầy Phúc (S5 A-04, 5/1/2027) |
| A-07 | Hình lấy từ bản PDF chính thức đủ rõ và được phép dùng `[Giả định của BA]` | Không có hình hợp lệ để đưa lên khóa (POL-08) | Chị Trang, anh Khôi `[OI-05]` |
| A-08 | Baseline 25 ngày (OBJ-01) là ước tính hợp lý | Không đo được mức cải thiện | Chị Trang `[OI-11]` |
| A-09 | Người chịu trách nhiệm KPI và các mục "Giả định" trong RACI như ghi ở mục 3, 5.1, 11 `[Giả định của BA]` | Không rõ ai chịu trách nhiệm | Anh Nam `[OI-11]` |
| A-10 | Chức năng chọn hạng (BR-19) chạy đúng bằng một module nhỏ bổ sung, không sửa mã gốc của Odoo. Đã kiểm chứng trên bản thử ngày 20/12/2026: lọc bài theo hạng, tiến độ theo hạng, đổi hạng, mặc định hạng B (7/7 bài kiểm thử tự động đạt). Chưa thử trên điện thoại | Không đáp ứng BR-19 | Anh Khôi (OI-08) |
| A-11 | Mọi hạng dùng chung bộ 600 câu, nên mở 7 hạng không làm tăng khối lượng duyệt câu hỏi (S8 §4) | Không đạt OBJ-01 | Thầy Phúc |

## 14. Ràng buộc

| ID | Ràng buộc | Nguồn |
|---|---|---|
| C-01 | Chỉ dùng Odoo đang chạy (Community 20.0) với eLearning và Survey. Được viết module nhỏ bổ sung, không sửa mã gốc của Odoo. Chức năng chọn hạng (BR-19) là một module như vậy | S4 §4 |
| C-02 | Ngân sách đợt 1: 25 triệu đồng, đã duyệt. Máy chủ và email nằm ngoài ngân sách này | S4 §7 |
| C-03 | Hạn: BRD duyệt trước 31/12/2026; khóa gộp 7 hạng ra mắt 31/1/2027; bản cập nhật theo đề mới `TBD` (OI-01) | S4 §7; S9 |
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
| DEP-06 | Mẫu bảng duyệt. Đã có bản v0.1 (`BangDuyet_OdooAICourse_v0.1.xlsx`), chờ thầy Phúc góp ý | Nội bộ | BA Team (S5 A-03) | 27/12/2026 |
| DEP-07 | Kết quả duyệt thử 100 câu đầu tiên | Nội bộ | Thầy Phúc (S5 A-04) | 5/1/2027 |
| DEP-08 | Công cụ AI (Claude Code), tối đa 1 triệu đồng mỗi tháng | Bên ngoài | Anh Khôi | Đang dùng |

## 16. Rủi ro

| ID | Rủi ro | Khả năng | Ảnh hưởng | Giảm thiểu | Owner | Nguồn |
|---|---|---|---|---|---|---|
| R-01 | Đề thi đổi ngày 1/3/2027, khóa lỗi thời ngay sau khi ra mắt | Cao | Cao | Có cả đề cũ và mới đến hết 28/2/2027 (BR-13); quy trình cập nhật 10 ngày (BR-12) | Thầy Phúc | S4 §10 |
| R-02 | Thầy Phúc bận, không có người duyệt thay | Trung bình | Cao | Thỏa thuận với thầy Long (DEP-05) | Chị Trang | S4 §10 |
| R-03 | Máy chủ chưa nâng cấp và chưa gửi được email kịp ngày ra mắt | Trung bình | Cao | Hạn nội bộ 20/1/2027, trước ra mắt 11 ngày | Anh Khôi | S4 §10 |
| R-04 | AI soạn lời giải thích sai mà người duyệt bỏ sót | Trung bình | Cao | 5 tiêu chí (POL-05); máy đối chiếu đáp án trước (SR-02) | Thầy Phúc | S4 §10 |
| R-05 | Vướng quyền sử dụng nội dung | Thấp | Cao | POL-08; không dùng dữ liệu `sathachlaixe` khi đưa khóa lên, kể cả miễn phí | Anh Nam | S4 §10 |
| R-06 | Odoo không làm được dạng câu hỏi mới của đề 2027 (xem clip, câu nối) | Trung bình | Cao | Kiểm chứng ngay khi có DEP-02; sponsor chọn hướng xử lý (OI-01). Câu nối: Odoo không chấm điểm dạng bảng, có thể tách mỗi cặp thành một câu trắc nghiệm. Câu xem clip: cần thiết kế riêng (SRS, OI-SRS-05) | Anh Khôi | S7 §5.1 (BA nhận thấy) |
| R-07 | Không kịp duyệt để đạt target 10 ngày | Trung bình | Trung bình | Đo tốc độ thật (DEP-07); chia lô; máy đối chiếu đáp án trước | Chị Trang | S7 §5.2 (BA nhận thấy) |
| R-08 | Không có nguồn hình hợp lệ, hoặc hình cắt từ PDF không rõ | Trung bình | Cao | Làm thử cắt hình từ PDF sớm (OI-05) | Chị Trang | S7 §6 (BA nhận thấy) |
| R-09 | Với khóa thu phí: học viên chờ lâu mới được mở khóa vì xác nhận chuyển khoản làm tay | Thấp (khóa lái xe miễn phí) | Trung bình | Đặt thời hạn mở khóa (OI-02) | Chị Hà | BA nhận thấy |
| R-10 | Phải kiểm thử 7 bài thi thử thay vì 1, có thể làm trễ ngày ra mắt 31/1/2027 | Trung bình | Trung bình | Đã kiểm thử tự động cả 7 hạng trên bản thử; thầy Phúc kiểm tra cấu trúc đề sớm (OI-15) | Anh Khôi | S8 §4 |
| R-11 | Module chọn hạng là phần viết thêm, cần được giữ chạy khi Odoo cập nhật | Thấp | Trung bình | Module nhỏ, có kiểm thử tự động; chạy lại kiểm thử mỗi lần cập nhật Odoo | Anh Khôi | BA nhận thấy |
| R-12 | Khóa lái xe miễn phí (S10) không đem lại doanh thu; mục tiêu và quy tắc quyết định ngày 30/4/2027 chưa có số mới | Cao | Cao | Anh Nam đặt target mới trước khi ký BRD (OI-14) | Anh Nam | BA nhận thấy |
| R-13 | Khóa tiếng Anh thu phí dùng sách và bài nghe Streamline English Departures, thuộc bản quyền Oxford University Press ("All rights reserved"). Bán khi chưa có giấy phép là vi phạm bản quyền | Cao, nếu bán bằng nội dung hiện tại | Cao | Chỉ bán thử trên bản thử. Trước khi bán thật: mua giấy phép, hoặc tự soạn bài theo cùng chương trình và tự thu âm (OI-18) | Anh Nam | Đánh giá khóa Streamline (decision paper), R1 |
| R-14 | Bán khóa thu phí khi chưa chốt thuế GTGT và hóa đơn điện tử: hóa đơn PDF của Odoo không thay được hóa đơn điện tử theo quy định thuế | Trung bình | Cao | Kế toán chốt thuế suất và cách xuất hóa đơn điện tử trước khi bán thật. Odoo Community có sẵn module nối với Viettel SInvoice (`l10n_vn_edi_viettel`) (OI-17) | Kế toán, anh Nam | BA nhận thấy |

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
- Doanh thu khóa học: **0 đồng** trong đợt 1, vì khóa lái xe miễn phí (S10). Trước CR-01 dự kiến khoảng 20 triệu đồng trong 3 tháng đầu (100 học viên × 199.000 đồng).
- Doanh thu bán kèm sách ôn thi (S4 §7). Chưa có số ước tính `TBD` (OI-14).
- Thời gian làm một khóa giảm từ khoảng 25 ngày xuống tối đa 10 ngày (OBJ-01).
- Lợi ích không đo bằng tiền: đáp ứng nhu cầu khách đang hỏi, có kinh nghiệm cho các khóa sau.

**Hoàn vốn:** khóa lái xe miễn phí không tự hoàn vốn. Ngân sách 25 triệu đồng chỉ hoàn lại qua bán kèm sách, hoặc qua các khóa thu phí sau này (S10). Kỳ vọng hoàn vốn: OI-12, OI-14.

**Các phương án đã xem xét:**

| Phương án | Kết quả | Nguồn |
|---|---|---|
| Làm tay | Khoảng 25 ngày mỗi khóa; 3 lỗi trên 30 câu | S4 §2, §3 |
| Có AI hỗ trợ, có người duyệt (**chọn**) | Bản thử đưa 600 câu lên trong 1 ngày, đáp án khớp bản PDF chính thức | S6 §3, §5 |
| Nền tảng khác hoặc xây ứng dụng riêng | Bị loại theo ràng buộc C-01 | S4 §4 |
| Mỗi hạng một khóa riêng | Học viên phải tự tìm đúng khóa; không có trải nghiệm chọn hạng | S8 §2 |
| Một khóa, xếp các hạng thành từng phần hoặc có trang chọn hạng (cách A, B) | Tiến độ sai: học xong hạng B chỉ hiện khoảng 15% | S8 §3 |
| Một khóa có chức năng chọn hạng (cách C, **chọn**) | Tiến độ đúng theo hạng; cần một module nhỏ; dùng lại được cho khóa tiếng Anh | S8 §3, §5.1; S9 |

## 18. Yêu cầu chuyển giao (mức cao)

- **Đưa lên hệ thống thật** (S6 §1): sao lưu hệ thống thật → cài eLearning, Survey và các module bổ sung (giải thích đáp án và ôn câu sai; chọn hạng) → nhập lại nội dung đã duyệt cho 7 hạng. Không chép cơ sở dữ liệu của bản thử, để giữ các đơn hàng phát sinh từ 10/12/2026.
- **Giá:** khóa lái xe để miễn phí (0 đồng), như trên bản thử (S10). Không cần cài chức năng bán khóa học trong đợt 1. Bước "bật bán khóa học" của v0.4 chuyển sang lúc mở khóa thu phí đầu tiên.
- **Nội dung của bản thử không được đưa lên nguyên trạng, kể cả miễn phí:** lời giải thích và hình lấy từ `sathachlaixe` phải được thay theo POL-08 trước khi ra mắt.
- **Hướng dẫn sử dụng:**
  - Thầy Phúc: dùng bảng duyệt.
  - Chị Hà: trả lời học viên về ghi danh, chọn và đổi hạng.
  - Chị Trang: vận hành khóa học và lập báo cáo tuần.
- **Ra mắt:** làm thử như học viên trên bản thử (bước 6), anh Nam duyệt, rồi mới công khai.
- **Hỗ trợ sau ra mắt:**
  - Chị Hà trả lời học viên.
  - Lỗi trình bày được sửa trong 2 ngày làm việc (OBJ-03).
  - Nội dung được cập nhật theo POL-07.

## 19. Tiêu chí thành công và hiện thực hóa lợi ích

- Mỗi tuần, anh Nam xem 5 chỉ số ở BR-14. Người lập báo cáo: chị Trang `[Giả định: A-09]`.
- Thời gian ra mắt khóa gộp 7 hạng (OBJ-01) được tính và báo cáo ngay sau ngày ra mắt.
- Lỗi sau ra mắt (OBJ-02, OBJ-03) được ghi nhận liên tục từ phản hồi của học viên.
- **Ngày 30/4/2027:** anh Nam xem số học viên theo từng hạng. Quyết định gì ở mốc này: chờ OI-14 (mục 3).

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

### 20.1 Nhật ký yêu cầu thay đổi

| ID | Thay đổi | Người đề nghị | Ngày | Ảnh hưởng | Trạng thái |
|---|---|---|---|---|---|
| CR-01 | 1. Gom mọi hạng vào một khóa có chức năng chọn hạng, mặc định hạng B (cách C). <br>2. Mở cả 7 hạng từ đợt 1. <br>3. Giá 0 đồng | Nhóm dự án, chuyển qua BA (S9). Căn cứ: đánh giá S8 | 20/12/2026 | - **Phạm vi:** IS-01, IS-03, IS-07, mục 4.3; bỏ đợt 2. <br>- **Mục tiêu:** OBJ-04, OBJ-05 và quy tắc ngày 30/4/2027 mất target (OI-14). <br>- **Giá, bán hàng:** POL-10, POL-11, BR-07, quy trình 7.3. <br>- **Chi phí:** ngân sách không đổi; module chọn hạng đã làm trên bản thử; thêm 1–2 giờ của thầy Phúc (OI-15). <br>- **Hạn:** không đổi; rủi ro R-10. <br>- **Doanh thu:** khóa học không có doanh thu (R-12) | **Phần 3 (giá 0 đồng): anh Nam đã xác nhận (S10).** Phần 1, 2 (gom một khóa, mở 7 hạng): chờ anh Nam duyệt. Cách C đã dựng trên bản thử, không ảnh hưởng hệ thống thật |
| CR-02 | Bán khóa tiếng Anh Streamline English Departures giá 10.000 đồng: <br>1. Học viên mua trên website, trả bằng chuyển khoản. <br>2. Kế toán xác nhận đã nhận tiền thì học viên mới vào học. <br>3. Mỗi lần bán có hóa đơn và bút toán doanh thu trong Odoo | Nhóm dự án, chuyển qua BA (S11), sau câu hỏi của anh Nam về doanh thu và kế toán | 23/12/2026 | - **Phạm vi:** thêm IS-08, quy trình 7.5; sửa OS-03, OS-05, mục 4.3. <br>- **Chính sách:** POL-10 (người xác nhận là kế toán), POL-11 (giá), thêm POL-15. <br>- **Bên liên quan:** thêm kế toán. <br>- **Hệ thống:** dùng module có sẵn của Odoo (bán khóa học, chuyển khoản, hóa đơn); thêm một module nhỏ ẩn COD khi giỏ có khóa học. <br>- **Chi phí:** không phát sinh phí phần mềm; giấy phép nội dung chưa biết (OI-18). <br>- **Doanh thu:** có doanh thu từ khóa học, ghi vào tài khoản 511. <br>- **Rủi ro:** R-13 (bản quyền), R-14 (thuế, hóa đơn) | **Chờ anh Nam duyệt (OI-16).** Đã dựng và chạy thử trên bản thử ngày 23/12/2026; không ảnh hưởng hệ thống thật. Không bán thật khi chưa xử lý R-13 |

## 21. Thuật ngữ

| Thuật ngữ | Định nghĩa | Nguồn |
|---|---|---|
| Ra mắt | Khóa học đã công khai trên website và học viên ghi danh được. Trước CR-01: "mua được" | S4 §11; S9 |
| Thời gian ra mắt | Từ ngày có đủ tài liệu gốc đến ngày ra mắt | S4 §3 |
| Đạt kiểm duyệt | Câu được thầy Phúc đánh dấu "Đạt" trên bảng duyệt, theo POL-05 | S4 §11; S5 §5 |
| Câu điểm liệt | Câu mà sai thì trượt, dù các câu khác đúng hết. Mỗi đề hiện hành có đúng 1 câu | S1 §3; S5 §2 |
| Chương | Nhóm câu hỏi dùng để rút đề | S5 §2 |
| Lô duyệt | Một lần gửi tối đa 100 câu cho người kiểm duyệt | S5 §8 |
| Bộ 600 câu | Bộ câu hỏi sát hạch lý thuyết do Cục CSGT ban hành theo Công văn 2262 | S5 §1 |
| Mở khóa | Với khóa thu phí: cho học viên vào học sau khi đã xác nhận tiền về. Trong Odoo, đó là lúc kế toán xác nhận đơn hàng (mục 7.5). Không dùng cho khóa lái xe (miễn phí) | S4 §4; S10; S11 `[OI-02]` |
| Ghi danh | Học viên có tài khoản bấm tham gia khóa để vào học. Khóa miễn phí nên không cần nhân viên duyệt | S9 |
| Hạng | Hạng giấy phép lái xe mà học viên ôn thi. Khóa có 7 hạng: A1, A, B1, B, C1, C, D1/D2/D (ba hạng D dùng chung một đề) | S8; S9 |
| Đổi hạng | Học viên chuyển sang học hạng khác trong cùng khóa. Kết quả đã học của hạng cũ vẫn được giữ | S8 §3 |
| Hạng mặc định | Hạng học viên thấy khi vào khóa lần đầu: hạng B (POL-14) | S9 |
| Bản thử | Bản sao Odoo trên máy anh Khôi, dùng để thử, không có dữ liệu thật mới | S6 §1 |

## 22. Hạng mục mở

| ID | Câu hỏi / khoảng trống | Owner | Hạn | Chặn | Gap trong S7 |
|---|---|---|---|---|---|
| OI-01 | Hạn cập nhật theo đề mới. "Trước 1/3/2027" (S4 §7) có thể không đạt được khi chưa biết ngày ban hành bộ câu hỏi mới. Đề xuất đổi thành "trong 10 ngày làm việc kể từ khi có bộ câu hỏi chính thức". Nếu Odoo không làm được dạng câu mới, chọn hướng xử lý nào? | Anh Nam (sau DEP-02) | 31/12/2026 | **Ký duyệt BRD** (C-03, đợt 1b) | X-01 |
| OI-02 | Chính sách cho khóa miễn phí: thời hạn học; ai được ghi danh. Các chính sách bán hàng (hoàn tiền, mở khóa sau chuyển khoản, chuyển sai tiền, hóa đơn) chỉ cần trước khi mở khóa thu phí đầu tiên (S10) | Anh Nam, chị Hà | 28/12/2026 | **Ký duyệt BRD** (POL-13) | G-19 |
| OI-03 | Toàn văn TT 108/2026. Đề mới còn câu điểm liệt không? Có câu xem clip và câu nối không? Cấu trúc đề mới của từng hạng, không chỉ hạng B? | Thầy Phúc | 30/12/2026 | POL-04, đợt 1b | G-10 |
| OI-04 | Sau 1/3/2027 có giữ đề theo cấu trúc cũ không? Ai theo dõi văn bản mới, xem ở đâu, bao lâu một lần? | Thầy Phúc, anh Nam | 30/12/2026 | BR-13, RACI | G-10 |
| OI-05 | Nguồn hình hợp lệ cho bản đưa lên hệ thống thật: cắt từ PDF chính thức hay nguồn khác? Ai làm, mất bao lâu, có đủ rõ trên điện thoại không? | Chị Trang, anh Khôi; anh Nam quyết định | 28/12/2026 | Kế hoạch ra mắt (A-07, R-08) | G-18 |
| OI-06 | Ngoại lệ trong quy trình: lỗi phát hiện ở bước 6 quay về đâu? Anh Nam không duyệt ra mắt thì sao? 43 câu có đáp án không rõ trong PDF thì ai quyết định? Khi nào tạm dừng hoặc hủy một khóa? Phương án BA cho hai câu đầu: xem mục 7.1. Hai câu sau: `TBD` | Thầy Phúc, anh Nam | 28/12/2026 (workshop) | BPMN to-be | G-07, G-17 |
| OI-07 | Thầy Long có nhận lời làm người duyệt thay không? | Thầy Phúc, chị Trang | 10/1/2027 | R-02 | G-05 |
| OI-08 | Kiểm chứng các giả định A-02, A-03, A-05 và A-10 (chọn hạng trên điện thoại) trên bản thử | Anh Khôi | 15/1/2027 | Ra mắt | G-14 |
| OI-09 | Hỏi chị Hà về việc trả lời học viên (ghi danh, chọn hạng). Khảo sát nhanh khách đã hỏi khóa học, gồm họ thi hạng nào | BA Team | 28/12/2026 (chị Hà); 10/1/2027 (khảo sát) | SR-07; URD | G-09 |
| OI-10 | Kết luận pháp lý về dữ liệu học viên | Anh Nam | 15/1/2027 | Mục 12; ra mắt | G-12 |
| OI-11 | Cách tính baseline 25 ngày. Target 10 ngày có tính thời gian duyệt không? Xác nhận owner của KPI và các mục giả định trong RACI (A-09) | Anh Nam, chị Trang | 27/12/2026 | — | G-03 |
| OI-12 | Kỳ vọng hoàn vốn sau bao lâu? Chi phí máy chủ và email là bao nhiêu? | Anh Nam, anh Khôi | 27/12/2026 | — | G-13 |
| OI-13 | Đồng ý không vẽ sơ đồ as-is, chỉ mô tả lần thử làm tay | Anh Nam | 27/12/2026 | — | G-06 |
| OI-14 | Duyệt phần 1, 2 của CR-01 (gom một khóa, mở 7 hạng). Với khóa lái xe miễn phí: target mới của OBJ-04 và OBJ-05 là gì? Ngày 30/4/2027 quyết định điều gì, dựa trên số liệu nào? Ước tính doanh thu bán kèm sách? (Câu "có thu phí không" đã có trả lời ở S10) | Anh Nam | 27/12/2026 | **Ký duyệt BRD** (mục 3, 17, 20.1) | Mới (CR-01) |
| OI-15 | Thầy Phúc kiểm tra cấu trúc đề, số câu phải đúng, thời gian và danh sách câu điểm liệt của 6 hạng A1, A, B1, C1, C, D1/D2/D (bảng 11.1). Khoảng 1–2 giờ | Thầy Phúc | 5/1/2027 | BR-02, ra mắt | Mới (CR-01) |
| OI-16 | Duyệt CR-02: giá 10.000 đồng (đã gồm hay chưa gồm thuế), có bán khóa tiếng Anh không. Ai xác nhận chuyển khoản: kế toán (theo S11) hay chị Hà (theo S10)? Kế toán là ai? Số tài khoản ngân hàng thật của công ty? Học viên chờ tối đa bao lâu thì được mở khóa (R-09)? | Anh Nam | 10/1/2027 | Bán thật (CR-02) | Mới (CR-02) |
| OI-17 | Kế toán chốt: thuế GTGT của dịch vụ đào tạo (hoặc không chịu thuế, tùy ngành nghề đăng ký); có tách tài khoản doanh thu đào tạo (ví dụ 5113) khỏi doanh thu bán sách không; xuất hóa đơn điện tử bằng nhà cung cấp nào; ghi nhận doanh thu ngay khi bán hay phân bổ theo thời hạn học (Odoo Community không tự phân bổ) | Kế toán, anh Nam | 10/1/2027 | Bán thật (POL-15, R-14) | Mới (CR-02) |
| OI-18 | Bản quyền khóa tiếng Anh: mua giấy phép của Oxford University Press, tự soạn nội dung theo cùng chương trình và tự thu âm, hay chọn giáo trình khác? | Anh Nam | `TBD` | Bán thật (R-13) | Mới (CR-02) |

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
| OBJ-04 Có người học | BR-01, BR-02, BR-04, BR-05, BR-06, BR-07, BR-13, BR-14, BR-15, BR-16, BR-19 | SR-04, SR-05, SR-06, SR-07, SR-08, SR-09 |
| OBJ-05 Phục vụ nhiều hạng | BR-01, BR-14, BR-19 | SR-06, SR-09 |
