# Đánh giá mức sẵn sàng của đầu vào (lần 2): Bán khóa học trực tuyến trên Odoo, có AI hỗ trợ soạn nội dung

**Ngày:** 2026-12-20 · **Người đánh giá:** Claude, cho BA Team · **Số nguồn đã xem:** 6 · **Sản phẩm đích:** BRD, BPMN (as-is / to-be)

> Đây là lần đánh giá lại, sau bài `BRD_Input_Readiness_Review_AICourseAuthoring_2026-12-20_VI.md` (lần 1, kết luận Not ready, 34,8%). Lần này có thêm 3 nguồn mới: S4, S5, S6.
>
> - Mã khoảng trống giữ theo lần 1. Khoảng trống mới đánh số từ G-19. Mâu thuẫn đánh số X-01, X-02.
> - Không tính là nguồn: các bản BRD trong `Output Documents/` và các báo cáo đánh giá trước, vì chúng được suy ra từ chính các đầu vào này.
> - S4, S5, S6 tự ghi là **tài liệu giả lập để thực hành**. Bài này đánh giá chúng như tài liệu thật của khách hàng.

> **Cập nhật sau đánh giá (20/12/2026, cuối ngày)**
>
> Các nguồn đã được sửa, nên hai vấn đề sau đã được gỡ:
> - **Q-01 đã gỡ.** S4 và S5 nay ghi buổi làm việc chiều 20/12/2026 và xác nhận qua email cùng ngày. S6 ghi ngày 20/12/2026.
> - **X-02 đã gỡ.** S6 §1 bản sửa ghi:
>   - Shop thật chạy trên một máy chủ ảo thuê theo tháng.
>   - `streamline_vn` trên máy anh Khôi là bản sao phục hồi từ bản sao lưu ngày 10/12/2026.
>   - Khóa học sẽ được đưa lên hệ thống thật bằng cách chạy lại công cụ nhập dữ liệu.
>
>   S4 §7 và A-04 đổi thành "nâng cấp máy chủ, cài dịch vụ gửi email".
>
> Kết quả sau cập nhật:
> - **BRD-09** chuyển sang Covered. **J1** chuyển sang Covered.
> - **BRD:** 16 Covered, 6 Partial, 1 Conflicting (BRD-17, X-01), tức **84,8%** (39/46).
> - **Kết luận vẫn là Conditionally ready**, vì X-01 phải được sponsor quyết định trước khi ký duyệt.
> - Đạt cổng viết BRD: từ 70% trở lên và không thiếu mục Core nào.
>
> Các bảng bên dưới giữ nguyên như lúc đánh giá.

## 1. Tóm tắt điều hành

- **Kết luận chung:** **Sẵn sàng có điều kiện (Conditionally ready).** Có thể bắt đầu viết BRD v0.3 ngay. Chưa nên ký duyệt khi hai mâu thuẫn X-01 và X-02 chưa được sponsor quyết định.
- **Điều chỉnh mức kết luận:** điểm BRD là 82,6%, thuộc mức Ready. Tôi hạ xuống một bậc vì hai mục Core đang **Conflicting**:
  - **BRD-09:** hiện trạng hệ thống (X-02).
  - **BRD-17:** hạn cập nhật theo đề thi mới (X-01).

  Cả hai ảnh hưởng trực tiếp tới hạn ra mắt 31/1/2027.
- **Những gì đã thay đổi so với lần 1:**
  - Sponsor đã được xác định và đã xác nhận bằng email. Đã có người ký duyệt (BRD-23), mục tiêu đo được kèm baseline, phạm vi, ngân sách, hạn chót và rủi ro.
  - Đã có luật thi hạng B, tiêu chí kiểm duyệt và vòng lặp khi câu bị từ chối.
  - Các giới hạn của Odoo mà S1 nêu đã được kiểm chứng trên hệ thống.
  - Trong 18 khoảng trống cũ: **7 đã đóng hẳn**, 3 chỉ còn ý nhỏ mức Low, 8 còn một phần.
- **5 việc chặn nhiều nhất hiện nay:**
  - **X-02:** Shop đang bán ở đâu? S1 và S4 nói shop đang bán online, còn S6 nói chưa có máy chủ thật.
  - **X-01:** Hạn "sẵn sàng trước 1/3/2027" phụ thuộc vào ngày cơ quan nhà nước ban hành văn bản, mà ngày đó chưa biết.
  - **G-19 (mới):** Chưa có chính sách bán khóa học: hoàn tiền, thời hạn truy cập, thời gian mở khóa sau khi chuyển khoản. Mục tiêu ở S4 §3 lại đo tỉ lệ hoàn tiền.
  - **G-18:** Chưa rõ ảnh của bản bán thật lấy từ đâu. D-05 cấm dùng ảnh của app khác, nhưng bản thử đang dùng ảnh của `sathachlaixe`.
  - **G-10:** Chưa có toàn văn Thông tư 108/2026. Chưa rõ đề mới còn câu điểm liệt hay không.

### Mức sẵn sàng theo sản phẩm

| Sản phẩm | Số mục | Covered | Partial | Missing | Conflicting | N/A | Sẵn sàng % | Kết luận | Mục Core bị thiếu |
|---|---|---|---|---|---|---|---|---|---|
| BRD | 23 | 15 | 6 | 0 | 2 | 0 | **82,6%** (38/46) | **Conditionally ready** (đã hạ từ Ready, xem trên) | Không có |
| BPMN (as-is / to-be) | 13 | 7 | 6 | 0 | 0 | 0 | **76,9%** (20/26) | **Conditionally ready** | Không có |

So với lần 1: BRD tăng từ 34,8% lên 82,6%, BPMN tăng từ 42,3% lên 76,9%.

## 2. Danh mục nguồn

| ID | Tên | Loại | Ngày / phiên bản | Tác giả / người nói (vai trò) | Nội dung | Trạng thái truy cập | Độ tin cậy / ghi chú |
|---|---|---|---|---|---|---|---|
| S1 | `context.md` | Ghi chú ý tưởng | 15/12/2026, theo S4 §1 | Phạm Thu Trang (người làm nội dung), theo S4 §1 | Bối cảnh, ý định, loại khóa học, vướng mắc, mong muốn | Đã đọc | Sponsor đã xác nhận là điểm xuất phát, có điều chỉnh (S4 D-01) |
| S2 | `system-overview.md` | Mô tả nền tảng | 11/12/2026 | BA Team | Tổng quan Odoo CE 20.0 | Đã đọc | Chỉ là nền |
| S3 | `use-cases.md` | Danh mục nền tảng | 11/12/2026 | BA Team | Use case eLearning, Surveys | Đã đọc | Chỉ là nền |
| S4 | `sponsor-interview.md` | Biên bản phỏng vấn | 21/12/2026; xác nhận qua email 22/12/2026 | Lê Hoàng Nam (CEO, **sponsor**); Phạm Thu Trang | Vấn đề, KPI, phạm vi, đội ngũ, quy trình to-be sơ bộ, ngân sách, hạn, báo cáo, dữ liệu, rủi ro, thuật ngữ, quyết định D-01–D-05 | Đã đọc | **Nguồn có thẩm quyền chính.** Đã được sponsor xác nhận |
| S5 | `content-expert-interview.md` | Biên bản làm việc | 23/12/2026; xác nhận qua email 24/12/2026 | Thầy Nguyễn Văn Phúc (giáo viên lái xe, người kiểm duyệt); Phạm Thu Trang | Văn bản đang áp dụng, luật chấm điểm, thay đổi từ 1/3/2027, tiêu chí kiểm duyệt, vòng lặp từ chối, nhu cầu của người kiểm duyệt và học viên, danh sách câu điểm liệt | Đã đọc | Có thẩm quyền về chuyên môn. Một số con số chưa đối chiếu được với văn bản (S5 §2, ghi chú BA). Số liệu sau 1/3/2027 lấy từ dự thảo |
| S6 | `odoo-system-and-pilot-results.md` | Thông tin hệ thống, kết quả bản thử | 21/12/2026 (bản thử làm ngày 17/12/2026) | Võ Minh Khôi (quản trị Odoo); BA Team | Hiện trạng Odoo, nguồn dữ liệu, lỗi dữ liệu, kiểm chứng giới hạn Odoo, kết quả bản thử, giới hạn còn lại | Đã đọc | Kết quả kỹ thuật được kiểm chứng trên hệ thống. Không phải nguồn của quyết định nghiệp vụ |

Không có link hay hình ảnh nào cần mở.

> **Lưu ý về ngày.** S4, S5 và S6 ghi ngày 21–24/12/2026, sau ngày đánh giá này (20/12/2026). Bài này tạm coi các xác nhận qua email là đã có. BA nên sửa ngày trên tài liệu hoặc ngày đánh giá cho khớp (Q-01, mục 5.6).

**Phân tích phát biểu (S4, S5, S6):**

| Loại | Số lượng | Nội dung |
|---|---|---|
| Quyết định | 5 + các quy tắc đã xác nhận | S4 D-01 đến D-05. S4 §3 (KPI), §4 (phạm vi, các mục bắt buộc), §7 (ngân sách). S5 §5–§7 (tiêu chí và quy tắc kiểm duyệt) |
| Phát biểu | Nhiều | S4 §2 (bằng chứng về vấn đề). S5 §2–§3 (luật thi). S6 §1–§6 (hiện trạng và kiểm chứng) |
| Điểm còn mở | 6 | S5 §1 (toàn văn TT 108). S5 §3 (dạng câu hỏi mới; câu điểm liệt sau 2027). S5 §7 (người duyệt thay). S4 §9 (tư vấn pháp lý). S4 §5 (người duyệt thay). S6 §6 (các giới hạn chưa thử) |
| Việc cần làm | 9 | S4 A-01 đến A-05; S5 A-01 đến A-04. Hai tài liệu cùng dùng mã A-01..., nên bài này ghi kèm tên nguồn (S4 A-01, S5 A-01) |
| Bất đồng | 2 | X-01, X-02 (mục 5.1) |

## 3. Checklist nội dung đầu ra

### 3.1 BRD

| Ref | Mục / thành phần | Cấp | Trạng thái | Bằng chứng (nguồn + vị trí) | Nội dung đã có trong đầu vào | **Nội dung còn thiếu cho mục này** | Gap ID |
|---|---|---|---|---|---|---|---|
| BRD-01 | Kiểm soát tài liệu | Detail | Covered | S4 §1 | Tác giả và ngày của S1. Người góp ý BRD: chị Trang, anh Khôi. Người ký: anh Nam. Tối đa 2 vòng, mỗi vòng 3 ngày làm việc | — | — |
| BRD-02 | Tóm tắt điều hành | Derived | Covered | S4 §2–§4, §7 | Đủ để viết: vấn đề, mục tiêu đo được, phạm vi, ngân sách, hạn | — | — |
| BRD-03 | Bối cảnh và phát biểu vấn đề | Core | Covered | S4 §2; S1 §1 | Có bằng chứng về nhu cầu: khoảng 120 cuốn sách ôn thi mỗi tháng, 37 lượt hỏi khóa trực tuyến trong tháng 11. Đề thi đổi từ 1/3/2027. Làm tay 30 câu mất 5 giờ, sai 3 lỗi. Bản thử có AI: 600 câu trong 1 ngày | — | — |
| BRD-04 | Mục tiêu nghiệp vụ và thước đo | Core | Covered | S4 §3 | Định nghĩa "ra mắt" và cách tính thời gian. 5 KPI, mỗi KPI có cách đo, hiện trạng, mục tiêu, hạn | (Nhỏ) Cách tính baseline "khoảng 25 ngày" chưa được ghi. Chưa ghi người chịu trách nhiệm của từng KPI. Chưa kiểm tra mục tiêu 10 ngày với năng lực duyệt thật (xem 5.2) | G-03 (Low) |
| BRD-05 | Phạm vi: trong phạm vi | Core | Covered | S4 §4; D-02, D-03 | Khóa hạng B 600 câu; nội dung khóa; bán với giá 199.000 đồng, chuyển khoản; quy trình AI + kiểm duyệt; cập nhật theo đề mới | — | — |
| BRD-06 | Phạm vi: ngoài phạm vi | Core | Covered | S4 §4 | Xây lại website hoặc hệ thống bán hàng, app di động, cổng thanh toán, thi thực hành, tiếng Anh và kỹ năng ngắn hạn (chỉ đánh giá), chứng chỉ (D-04) | — | — |
| BRD-07 | Các bên liên quan | Core | Covered | S4 §5; S5 (người tham dự) | Đủ 5 người, có tên, vai trò và thời gian dành cho dự án. Học viên được mô tả gián tiếp | (Nhỏ) Người tư vấn pháp lý chưa được xác định. Người duyệt thay chưa nhận lời | G-05, G-12 |
| BRD-08 | RACI / trách nhiệm | Detail | Partial | S4 §5, §6; S5 §6 | Người thực hiện từng bước. Người chịu trách nhiệm về chuyên môn (thầy Phúc) và về quyết định ra mắt (anh Nam) | Chưa có ma trận R/A/C/I đã được xác nhận. **Người duyệt thay** chưa có (S5 A-02, hạn 10/1/2027). Chưa rõ ai theo dõi thay đổi quy định hằng ngày (S4 §10 chỉ ghi người theo dõi rủi ro) | G-05 |
| BRD-09 | Tóm tắt hiện trạng (as-is) | Core | **Conflicting** | S1 §1; S4 §2; S6 §1 | Chưa có quy trình làm khóa học; chỉ có một lần thử làm tay (S4 §2). Khối lượng: 600 câu (S6 §2) | **X-02:** S1 §1 và S4 §2 nói shop đang bán online (khoảng 120 cuốn mỗi tháng). S6 §1 ghi Odoo chạy trên máy cá nhân, chưa có máy chủ thật, chưa có email. Cần biết shop thật đang chạy ở đâu, và khóa học sẽ đưa lên hệ thống nào | X-02 |
| BRD-10 | Tóm tắt tương lai (to-be) | Core | Partial | S4 §6 ("thống nhất sơ bộ"); S5 §6, §7 | 7 bước làm khóa học, có người thực hiện từng bước. Vòng lặp từ chối. Cách cập nhật khi quy định đổi | **Luồng bán và mở khóa cho học viên** chưa được mô tả, dù đã thuộc phạm vi (D-03, S4 §4 mục 6): học viên mua → chuyển khoản → chị Hà xác nhận → mở khóa. Quy trình 7 bước mới là bản sơ bộ, cần workshop xác nhận | G-07, G-19 |
| BRD-11 | Yêu cầu nghiệp vụ | Core | Covered | S4 §4 ("Bắt buộc phải có", "Không cần") | 6 năng lực bắt buộc cho khóa đầu tiên; các mục không cần. Sponsor đã quyết định | — | — |
| BRD-12 | Yêu cầu theo từng bên liên quan | Detail | Partial | S5 §8; S4 §8 | Nhu cầu của người kiểm duyệt (bảng tính, đợt ≤ 100 câu, khoảng 50 câu mỗi giờ). Nhu cầu của học viên, qua lời giáo viên. Nhu cầu báo cáo của sponsor | **Bộ phận bán hàng (chị Hà)** chưa được hỏi: cách đối soát chuyển khoản, mở khóa, trả lời học viên. **Học viên** chưa được hỏi trực tiếp. Nhu cầu của anh Khôi khi vận hành | G-09 |
| BRD-13 | Quy tắc và chính sách nghiệp vụ | Detail | Partial | S5 §2, §4–§7, Phụ lục; S4 §9 | Luật chấm điểm hạng B (30 câu, 27 câu phải đúng, 20 phút, 1 câu điểm liệt). Số câu theo chương. Danh sách câu điểm liệt. 5 tiêu chí kiểm duyệt. Quy tắc từ chối. Quy tắc khi luật đổi | **Toàn văn TT 108/2026** (S5 A-01). Câu điểm liệt sau 1/3/2027. Dạng câu hỏi mới. **Chính sách bán hàng:** hoàn tiền (S4 §3 đo tỉ lệ hoàn tiền nhưng chưa có chính sách), thời hạn truy cập, hóa đơn. Sau 1/3/2027 còn giữ đề theo cấu trúc cũ hay không | G-10, G-19 |
| BRD-14 | Nhu cầu dữ liệu và báo cáo | Detail | Covered | S4 §8 | 5 chỉ số xem hằng tuần. Ngân hàng câu hỏi thuộc sở hữu công ty | — | — |
| BRD-15 | Kỳ vọng phi chức năng (mức nghiệp vụ) | Detail | Partial | S4 §4 (học trên điện thoại), §9 | Quyền sử dụng nội dung, dữ liệu được đưa vào AI, dữ liệu học viên được thu thập, lưu vết người duyệt, tiếng Việt, học trên điện thoại | **Kết luận tư vấn pháp lý** về dữ liệu cá nhân (S4 A-03, hạn 15/1/2027) | G-12 |
| BRD-16 | Giả định | Detail | Partial | S6 §4, §6 | Các giả định đã kiểm chứng hoặc nêu được giới hạn | Chưa có danh sách giả định, mỗi giả định có người xác minh. Các giả định chưa thử: học trên điện thoại; tự nộp bài khi hết giờ; bán khóa học bằng chuyển khoản; tắt được chứng nhận; máy chủ sẵn sàng trước 20/1/2027 | G-14 |
| BRD-17 | Ràng buộc | Core | **Conflicting** | S4 §4, §5, §7; S5 §3, §7; S6 §4 | Ràng buộc nền tảng (Odoo CE 20 + eLearning + Survey, chỉ thêm module nhỏ). Ngân sách 25 triệu đồng. Các hạn. Năng lực nhân sự. Giới hạn Odoo đã kiểm chứng | **X-01:** S4 §7 yêu cầu bản cập nhật theo đề mới "sẵn sàng trước 1/3/2027". Nhưng S5 §3 cho biết chưa rõ khi nào bộ câu hỏi mới được ban hành và đề mới có dạng câu hỏi nào; S5 §7 cho phép cập nhật trong 10 ngày làm việc sau khi có văn bản. S6 §4 chưa kiểm chứng câu hỏi dạng video và câu nối trên Odoo | X-01 |
| BRD-18 | Phụ thuộc | Detail | Covered | S4 §7, A-03, A-04; S5 A-01, A-02; S6 §1 | Máy chủ, tên miền, email (anh Khôi, 20/1/2027). Công cụ AI (Claude Code). Người kiểm duyệt. Văn bản TT 108. Tư vấn pháp lý. Mỗi phụ thuộc có người phụ trách và hạn | — | — |
| BRD-19 | Rủi ro và giảm thiểu | Detail | Covered | S4 §10 | 5 rủi ro, có khả năng xảy ra, mức ảnh hưởng và người theo dõi | (Gợi ý thêm) Rủi ro BA nhận thấy: Odoo không làm được dạng câu hỏi mới; không kịp duyệt trong 10 ngày; chưa có nguồn ảnh hợp lệ (mục 5.2) | — |
| BRD-20 | Chi phí / lợi ích | Detail | Covered | S4 §7 | Ngân sách 25 triệu đồng đã duyệt, có phân bổ. Lợi ích kỳ vọng khoảng 20 triệu đồng sau 3 tháng, cộng bán kèm sách | (Nhỏ) Doanh thu 3 tháng thấp hơn ngân sách. Chưa nêu sau bao lâu thì hoàn vốn | G-13 (Low) |
| BRD-21 | Tiêu chí thành công / hiện thực hóa lợi ích | Detail | Covered | S4 §3 (quyết định sau khóa đầu tiên), §8 | Quy tắc quyết định ngày 30/4/2027 (≥ 100 học viên, khiếu nại hoặc hoàn tiền ≤ 5%). Báo cáo hằng tuần | (Nhỏ) Chưa ghi ai lập báo cáo | G-03 (Low) |
| BRD-22 | Thuật ngữ | Detail | Covered | S4 §11; S5 §2, §5 | "Ra mắt", "đạt kiểm duyệt", "câu điểm liệt", "chương" đã được định nghĩa. "Khóa kỹ năng ngắn hạn" nằm ngoài phạm vi | — | — |
| BRD-23 | Phê duyệt và ký duyệt | Core | Covered | S4 §1 | Anh Nam ký duyệt; 2 vòng góp ý; hạn duyệt BRD 31/12/2026 (S4 §7) | — | — |

**Tổng kết:** 23 mục · 15 Covered · 6 Partial · 0 Missing · 2 Conflicting · 0 N/A · Sẵn sàng **82,6%** · Mục Core bị thiếu: **không có** · Mục Core mâu thuẫn: **BRD-09, BRD-17**

### 3.2 BPMN (as-is / to-be)

- **Quy trình chính:** "làm và ra mắt một khóa học" (S4 §6).
- **Quy trình phụ:** "cập nhật khóa khi quy định đổi" (S5 §7).
- **Quy trình còn thiếu mô tả:** "bán và mở khóa cho học viên".

| Ref | Thành phần | Cấp | Trạng thái | Bằng chứng | Nội dung đã có trong đầu vào | **Nội dung còn thiếu** | Gap ID |
|---|---|---|---|---|---|---|---|
| BP-01 | Tên, mục đích và ranh giới quy trình | Core | Covered | S4 §6 (bước 1 và 7), §3 | Bắt đầu khi anh Nam quyết định mở khóa. Kết thúc khi khóa được công khai và mở bán | — | — |
| BP-02 | Sự kiện khởi đầu / trigger | Core | Covered | S4 §6 bước 1; S5 §7 | Mở khóa mới: anh Nam quyết định. Cập nhật khóa: khi có văn bản chính thức | — | — |
| BP-03 | Người tham gia: pool và lane | Core | Covered | S4 §5, §6 | Anh Nam, thầy Phúc, chị Trang, AI, anh Khôi, Odoo (bản thử và hệ thống chạy thật) | (Nhỏ) Lane của người duyệt thay | G-05 |
| BP-04 | Các bước theo thứ tự, kèm người thực hiện | Core | Covered | S4 §6 | 7 bước, mỗi bước có người thực hiện. Bước kiểm tra quy định nằm **trước** bước AI soạn nháp | (Nhỏ) Đây là bản "thống nhất sơ bộ", cần xác nhận lại trong workshop | G-07 |
| BP-05 | Gateway: điểm quyết định và điều kiện | Core | Covered | S5 §5, §6; S4 §6 bước 5, 7 | Duyệt từng câu theo 5 tiêu chí (Đạt / Sửa). Anh Nam duyệt ra mắt | — | — |
| BP-06 | Ngoại lệ, vòng lặp, leo thang | Core (to-be) | Partial | S5 §6, §7 | Vòng lặp từ chối (tối đa 2 vòng, sau đó thầy Phúc tự viết). Lỗi ở câu hỏi, đáp án, hình chỉ được sửa cho khớp PDF. Cách xử lý khi luật đổi sau ra mắt | Lỗi phát hiện ở **bước 6** (làm thử như học viên) quay về bước nào. **Anh Nam không duyệt** ở bước 7 thì sao. Người duyệt vắng. Câu có đáp án không rõ trong PDF (39 câu nhiều gạch chân, 4 câu không tìm thấy, S6 §3): ai quyết định | G-17 |
| BP-07 | Sự kiện kết thúc / kết quả | Core | Partial | S4 §6 bước 7; S5 §7 | Thành công: công khai và mở bán. Không gỡ khóa đang bán khi luật đổi | Kết quả **hủy hoặc tạm dừng** một khóa (ví dụ khi không kịp duyệt hoặc không đạt KPI ngày 30/4/2027) | G-17 |
| BP-08 | Dữ liệu và tài liệu | Detail | Partial | S6 §2, §3; S5 §8 | Nguồn: PDF chính thức, Công văn 2262. Bảng duyệt có các cột cụ thể. Mã câu `GPLX-NNN` | **Nguồn ảnh hợp lệ cho bản bán thật.** D-05 không cho dùng ảnh của app khác; ảnh hiện có lấy từ `sathachlaixe` (270 tệp). Phải lấy ảnh từ PDF chính thức hay từ nguồn khác, và ai làm | G-18 |
| BP-09 | Hệ thống ở từng bước | Detail | Covered | S4 §6; S6 §1, §5 | AI (Claude Code) ở bước 4; bảng tính ở bước 5; bản thử Odoo ở bước 6; hệ thống chạy thật ở bước 7 | — | — |
| BP-10 | Luồng thông điệp với bên ngoài | Detail | Partial | S5 §1, §7 | Văn bản từ cơ quan nhà nước là trigger. Thông báo cho học viên khi cập nhật | **Cách theo dõi** văn bản mới: ai theo dõi, xem ở đâu, bao lâu một lần | G-10 |
| BP-11 | Thời gian, khối lượng, SLA | Core | Covered | S4 §3, §5, §7; S5 §7, §8 | Mục tiêu ra mắt ≤ 10 ngày làm việc. Duyệt khoảng 50 câu mỗi giờ, mỗi đợt ≤ 100 câu. Thời gian mỗi tuần của từng người. Sửa lỗi trình bày trong 2 ngày. Cập nhật trong 10 ngày khi luật đổi | (Nhỏ) Tốc độ duyệt còn là ước tính, sẽ đo ở S5 A-04 (5/1/2027). Chưa có thời hạn mở khóa sau khi học viên chuyển khoản | G-03, G-19 |
| BP-12 | As-is so với to-be và điểm đau theo bước | Core | Partial | S4 §2; S6 §2 | Chưa có quy trình as-is, chỉ có một lần thử làm tay. Điểm đau đã có số liệu | **Quyết định** có cần sơ đồ as-is hay không. BA đề xuất không vẽ, chỉ mô tả lần thử. Cần sponsor đồng ý | G-06 (Low) |
| BP-13 | Quy trình con và mức chi tiết | Detail | Partial | S5 §6, §7 | Quy trình con kiểm duyệt có vòng lặp. Quy trình con cập nhật khi luật đổi | Quy trình **bán và mở khóa cho học viên**. Quy trình **chuyển nội dung từ bản thử sang hệ thống chạy thật** | G-19, X-02 |

**Tổng kết:** 13 mục · 7 Covered · 6 Partial · 0 Missing · 0 Conflicting · 0 N/A · Sẵn sàng **76,9%** · Mục Core bị thiếu: **không có**

## 4. Kiểm tra chéo theo miền thông tin (A, B, C, D, L, J (mức cao))

C = Covered · P = Partial · M = Missing · X = Conflicting · N/A = không áp dụng.

| Miền | Kết quả | Hạng mục chưa được nêu ở mục 3 |
|---|---|---|
| A. Bối cảnh và chiến lược | C | A3 (KPI và baseline): C. A4 (business case): C. Chỉ còn ghi chú về hoàn vốn (G-13, Low) |
| B. Các bên liên quan | C/P | B2 (sponsor, người ký): C. B3: có số người, nhưng **chân dung học viên chỉ có qua lời giáo viên** (P). B5 (thời gian của chuyên gia): C, đã có số giờ và đơn giá |
| C. Hiện trạng | X/P | **C2 X:** hệ thống đang chạy ở đâu (X-02). C4 (khối lượng): C. C5 (tài liệu mẫu): C, nhưng còn thiếu nguồn ảnh (G-18) |
| D. Tương lai | P | D4 (phân giai đoạn): C (hạng B, sau đó hạng A1, rồi cập nhật đề 2027). Thiếu luồng bán và mở khóa (G-19) |
| L. Quản trị | C/P | L1 (quy trình phê duyệt): C. L2 (kiểm soát thay đổi): P; có quy tắc khi luật đổi, chưa có quy tắc khi sponsor đổi yêu cầu. L3 (ưu tiên): C, có danh sách bắt buộc. L4 (thuật ngữ): C |
| J. Chuyển giao (mức cao) | P/M | **J1 P (mới):** chuyển nội dung từ bản thử `streamline_elearning` sang hệ thống chạy thật, phụ thuộc X-02. **J2 M:** hướng dẫn thầy Phúc dùng bảng duyệt, hướng dẫn chị Hà xác nhận chuyển khoản trên Odoo. J3 P: có bước làm thử (S4 §6 bước 6) và ngày ra mắt. J4 P: chị Hà trả lời học viên; có quy tắc cập nhật nội dung |

**Kiểm tra artifact RUP Inception:**

| Artifact | Tình trạng |
|---|---|
| Vision | Có (S1 + S4 §2–§4) |
| Stakeholder Requests | Có phần lớn (S4, S5 §8). Còn thiếu bán hàng và học viên trực tiếp |
| Business Case | Có (S4 §7) |
| Glossary | Có (S4 §11) |
| Risk List | Có (S4 §10), nên bổ sung 3 rủi ro ở mục 5.2 |
| Use-case model survey | Chưa có (để cho giai đoạn URD) |

→ **Gần cuối giai đoạn Inception.** Đủ để viết BRD. Chưa đủ để ký duyệt khi X-01 và X-02 còn mở.

## 5. Vấn đề chất lượng của đầu vào

### 5.1 Mâu thuẫn

| ID | Mâu thuẫn | Nguồn A | Nguồn B | Ảnh hưởng | Người giải quyết |
|---|---|---|---|---|---|
| X-01 | Hạn cập nhật theo đề mới | S4 §7: "Bản cập nhật theo đề mới sẵn sàng trước 1/3/2027" | S5 §3: chưa rõ ngày ban hành bộ câu hỏi mới và dạng câu hỏi mới. S5 §7: cập nhật trong 10 ngày làm việc kể từ khi có văn bản. S6 §4: chưa kiểm chứng câu dạng video và câu nối | Nếu văn bản ra muộn, hạn 1/3/2027 không thể bảo đảm. Nếu Odoo không làm được dạng câu mới, có thể phải thêm module ngoài ngân sách | Anh Nam, sau khi thầy Phúc gửi TT 108 (S5 A-01) |
| X-02 | Hiện trạng hệ thống | S1 §1: "đang vận hành shop bán hàng online trên nền tảng Odoo". S4 §2: bán khoảng 120 cuốn mỗi tháng | S6 §1: Odoo chạy trên máy cá nhân của anh Khôi, "chưa có máy chủ chạy thật", chỉ có COD, chưa có email | Chưa rõ khóa học sẽ đưa lên hệ thống nào. Ảnh hưởng tới phụ thuộc máy chủ (S4 A-04), tới việc chuyển dữ liệu (J1) và tới hạn 31/1/2027 | Anh Khôi, anh Nam |

**Không phải mâu thuẫn:** S4 D-01 điều chỉnh S1 về việc bán khóa học. S4 là nguồn mới hơn và có thẩm quyền, nên S4 thay thế S1 ở điểm này. Điểm dễ hiểu nhầm ở mục 5.1 của lần 1 đã được giải quyết.

### 5.2 Mơ hồ và các điểm cần kiểm tra lại

- **Mục tiêu 10 ngày có thể không đạt.** Theo D-05, lời giải thích đem bán phải được soạn mới, nên phải duyệt cả 600 câu.
  - Thời gian duyệt: 600 câu, khoảng 50 câu mỗi giờ, tức khoảng 12 giờ cho lượt đầu, chưa kể các vòng sửa.
  - Thầy Phúc dành tối đa 10 giờ mỗi tuần, nên riêng việc duyệt đã mất khoảng 6–7 ngày làm việc.
  - Cộng thêm bước 4, 6 và 7, mục tiêu ≤ 10 ngày rất sát. Cần sponsor xác nhận 10 ngày có tính cả thời gian duyệt không (G-03).
- **Baseline "khoảng 25 ngày" (S4 §3):** S4 §2 tính được khoảng 12,5 ngày cho việc gõ câu hỏi, nhưng không nói 12,5 ngày còn lại gồm việc gì (G-03, Low).
- **Sau 1/3/2027:** S5 §7 nói khóa phải có cả đề cũ và mới đến hết 28/2/2027. Không nói sau ngày này có bỏ đề cũ hay không (G-10).
- **Tỉ lệ hoàn tiền** được dùng trong quy tắc quyết định (S4 §3), nhưng chưa có chính sách hoàn tiền (G-19).

### 5.3 Giả định cần xác minh

Các giả định của S1 đã được kiểm chứng trong S6 §4:
- **Đúng một phần:** "Odoo chỉ chấm theo %". Câu điểm liệt vẫn làm được bằng cách cho câu đó nhiều điểm hơn, nhưng chỉ khi mỗi đề có đúng 1 câu điểm liệt.
- **Không có sẵn trong Odoo:** giải thích đáp án và ôn câu sai. Đã viết thêm một module nhỏ, nằm trong ràng buộc của S4 §4.

Còn phải xác minh (G-14):
- Học trên điện thoại. Đây là mục bắt buộc số 5.
- Tự nộp bài khi hết giờ.
- Bán khóa học bằng chuyển khoản, với `website_sale_slides`.
- Tắt được chứng nhận, theo D-04. Bản thử hiện vẫn cấp chứng nhận khi đậu.
- Máy chủ sẵn sàng trước 20/1/2027.

### 5.4 Nhảy sang giải pháp (solution-jumping)

- Ràng buộc nền tảng eLearning + Survey đã được sponsor xác nhận là ràng buộc cứng (S4 §4). Không còn là solution-jumping.
- S5 §8 nêu cách làm của người kiểm duyệt (bảng tính, có các cột cụ thể). Đây là nhu cầu có thẩm quyền của người dùng. BRD nên ghi ở mức nhu cầu: "duyệt theo lô, mỗi câu một dòng, ghi được lý do". Chi tiết các cột để cho URD.
- S6 mô tả module `survey_answer_review` và các cách làm thay. Đây là bằng chứng về tính khả thi, không phải yêu cầu. BRD không nên ghi tên module.

### 5.5 Thiếu tiếng nói của các bên

- **Bán hàng (chị Hà):** chưa được hỏi. Chị là người xác nhận chuyển khoản và trả lời học viên (G-09, G-19).
- **Học viên:** chỉ có qua lời giáo viên và số lượt khách hỏi. Nên khảo sát nhanh khách đã hỏi hoặc đã mua sách (G-09).
- **Pháp lý:** chưa có kết luận (G-12).
- **Người duyệt thay (thầy Long):** chưa tham gia.

### 5.6 Nguồn cũ hoặc thiếu thẩm quyền

- **Q-01:** ngày trên S4, S5 và S6 (21–24/12/2026) sau ngày đánh giá (20/12/2026). Trong dự án thật, phải coi các xác nhận qua email này là chưa có.
- Số liệu thi sau 1/3/2027 (S5 §3) lấy từ bản tổng hợp dự thảo và báo chí, chưa phải toàn văn Thông tư. BRD chỉ được ghi là "dự kiến".
- S5 §2: số câu phải đúng và thời gian của các hạng ngoài A1, A, B chưa đối chiếu được với văn bản. Không ảnh hưởng đến đợt này, vì đợt này chỉ làm hạng B.
- Dữ liệu `sathachlaixe` không có giấy phép (S6 §2). Chỉ dùng thử nội bộ, đúng theo D-05.

## 6. Danh sách khoảng trống và kế hoạch khơi gợi

**Tình trạng 18 khoảng trống của lần 1:**

| Tình trạng | Gap ID |
|---|---|
| Đã đóng hẳn | G-01, G-02, G-04, G-08, G-11, G-15, G-16 |
| Còn rất ít, mức Low, không chặn | G-03, G-06, G-13 |
| Còn một phần | G-05, G-07, G-09, G-10, G-12, G-14, G-17, G-18 |

**Các khoảng trống còn mở:**

| Gap ID | Tình trạng | Nội dung còn thiếu | Mục checklist | Chặn sản phẩm | Câu hỏi | Hỏi ai (vai trò) | Kỹ thuật | Ưu tiên |
|---|---|---|---|---|---|---|---|---|
| X-02 | Mới | Hệ thống đang chạy ở đâu, khóa học đưa lên hệ thống nào | BRD-09, BP-13, J1 | BRD (ký duyệt), BPMN | 1) Shop đang bán 120 cuốn mỗi tháng trên hệ thống nào: Odoo đặt ở đâu, ai quản lý? 2) `streamline_vn` trên máy anh Khôi là hệ thống thật hay là bản sao? 3) Khóa học sẽ được đưa lên hệ thống nào, và nội dung chuyển từ bản thử sang đó như thế nào? | Anh Khôi, anh Nam | Phỏng vấn, kiểm tra hệ thống | **Critical** |
| X-01 | Mới | Hạn cập nhật theo đề mới khi chưa biết ngày ban hành văn bản | BRD-17 | BRD (ký duyệt) | 1) Anh có đồng ý đổi hạn thành "trong 10 ngày làm việc kể từ khi có bộ câu hỏi mới chính thức, và có thông báo cho học viên" không? 2) Nếu Odoo không làm được câu dạng video hoặc câu nối, anh chọn hướng nào: bỏ qua dạng câu đó, làm thêm module (ngoài ngân sách), hay hướng dẫn học viên ôn bằng tài liệu khác? | Anh Nam (sau S5 A-01) | Phỏng vấn sponsor | **Critical** |
| G-19 | Mới | Chính sách bán khóa học và luồng mở khóa | BRD-10, BRD-13, BP-11, BP-13 | BRD, BPMN | 1) Chính sách hoàn tiền thế nào? 2) Học viên được học trong bao lâu? 3) Sau khi chuyển khoản, bao lâu thì phải mở khóa, kể cả ngoài giờ làm việc? 4) Học viên chuyển sai số tiền hoặc sai nội dung thì xử lý thế nào? 5) Có xuất hóa đơn cho khóa học không? | Anh Nam, chị Hà | Phỏng vấn, workshop quy trình | High |
| G-18 | Còn một phần | Nguồn ảnh hợp lệ cho bản bán thật | BP-08 | BPMN, BRD (quyền sử dụng) | 1) Ảnh của bản bán sẽ cắt từ PDF chính thức hay lấy từ nguồn khác? 2) Ai làm, mất bao lâu? 3) Ảnh cắt từ PDF có đủ rõ trên điện thoại không? | Chị Trang, anh Khôi; anh Nam quyết định | Phân tích tài liệu, làm thử | High |
| G-10 | Còn một phần | Toàn văn TT 108/2026; câu điểm liệt và dạng câu hỏi sau 1/3/2027; số phận đề cũ sau 28/2/2027; cách theo dõi văn bản mới | BRD-13, BP-10 | BRD | 1) TT 108 quy định gì về bài thi mới? 2) Đề mới còn câu điểm liệt không? 3) Sau 1/3/2027 có giữ đề theo cấu trúc cũ không? 4) Ai theo dõi văn bản mới, xem ở đâu, bao lâu một lần? | Thầy Phúc | Phân tích tài liệu | High |
| G-07 | Còn một phần | Xác nhận quy trình 7 bước. Thêm luồng bán hàng | BRD-10, BP-04 | BPMN | Dùng bản nháp BPMN to-be để xác nhận lại trong workshop: thứ tự bước, người thực hiện, các điểm bàn giao | Anh Nam, chị Trang, anh Khôi, thầy Phúc, chị Hà | Workshop quy trình | High |
| G-17 | Còn một phần | Các ngoại lệ còn thiếu và kết quả hủy hoặc tạm dừng | BP-06, BP-07 | BPMN | 1) Lỗi phát hiện ở bước làm thử quay về bước nào? 2) Anh Nam không duyệt ra mắt thì sao? 3) 43 câu có đáp án không rõ trong PDF thì ai quyết định đáp án? 4) Khi nào thì tạm dừng hoặc hủy một khóa? | Thầy Phúc, anh Nam | Workshop kịch bản "chuyện gì xảy ra nếu…" | Medium |
| G-05 | Còn một phần | Người duyệt thay; ma trận RACI được xác nhận | BRD-08, BP-03 | BRD | 1) Thầy Long có nhận lời không, theo điều kiện nào? 2) Xác nhận bản nháp RACI do BA lập | Thầy Phúc, chị Trang (S5 A-02); anh Nam | Workshop RACI | Medium |
| G-14 | Còn một phần | Danh sách giả định có người xác minh | BRD-16 | BRD | Ai thử, và thử trước ngày nào: học trên điện thoại, tự nộp bài khi hết giờ, bán bằng chuyển khoản, tắt chứng nhận? | Anh Khôi | Kiểm tra hệ thống | Medium |
| G-09 | Còn một phần | Nhu cầu của bán hàng và của học viên, hỏi trực tiếp | BRD-12 | BRD | 1) Chị Hà cần gì để xác nhận chuyển khoản và trả lời học viên nhanh? 2) Khảo sát nhanh khách đã hỏi khóa học: dùng thiết bị gì, sẵn sàng trả bao nhiêu, cần gì nhất | Chị Hà; học viên tiềm năng | Phỏng vấn; khảo sát ngắn | Medium |
| G-12 | Còn một phần | Kết luận pháp lý về dữ liệu học viên | BRD-15 | BRD | Phải làm gì khi thu thập họ tên, email, số điện thoại của học viên: xin đồng ý, lưu bao lâu, xóa theo yêu cầu thế nào | Người tư vấn pháp lý (S4 A-03) | Tư vấn | Medium |
| G-03 | Còn rất ít | Cách tính baseline 25 ngày; mục tiêu 10 ngày có tính thời gian duyệt không; người chịu trách nhiệm từng KPI; người lập báo cáo | BRD-04, BRD-21 | — | (xem mục 5.2) | Anh Nam, chị Trang | Phỏng vấn ngắn | Low |
| G-13 | Còn rất ít | Hoàn vốn sau bao lâu | BRD-20 | — | Doanh thu 3 tháng thấp hơn ngân sách. Anh kỳ vọng hoàn vốn sau bao lâu? | Anh Nam | Phỏng vấn ngắn | Low |
| G-06 | Còn rất ít | Có vẽ sơ đồ as-is không | BP-12 | — | BA đề xuất không vẽ sơ đồ as-is, chỉ mô tả lần thử làm tay. Anh có đồng ý không? | Anh Nam | Xác nhận qua email | Low |

**Thang ưu tiên:** Critical: chặn ký duyệt. High: chặn một sản phẩm đích. Medium: cần có trước khi ký duyệt. Low: có thì tốt.

### Câu hỏi theo từng bên liên quan

**Anh Nam (sponsor):** một buổi khoảng 30 phút, sau khi có TT 108.
1. X-01: đổi hạn cập nhật theo đề mới; chọn hướng xử lý nếu Odoo thiếu dạng câu hỏi.
2. X-02 (cùng anh Khôi): khóa học đưa lên hệ thống nào.
3. G-19: chính sách hoàn tiền, thời hạn truy cập, hóa đơn.
4. G-18: nguồn ảnh.
5. G-03, G-13, G-06: ba xác nhận nhỏ.

**Anh Khôi (quản trị Odoo):** X-02, G-14 và cách chuyển nội dung từ bản thử sang hệ thống chạy thật (J1).

**Thầy Phúc:** G-10 (TT 108 và đề mới), G-17 (43 câu có đáp án không rõ, các ngoại lệ), G-05 (người duyệt thay).

**Chị Hà (bán hàng):** G-19, G-09. Đây là buổi đầu tiên với chị.

**Học viên tiềm năng:** khảo sát 5 câu hỏi gửi cho khách đã hỏi khóa học (G-09).

### Tài liệu cần xin

| Tài liệu | Xin từ ai | Đóng khoảng trống |
|---|---|---|
| Toàn văn Thông tư 108/2026 và văn bản hướng dẫn bài thi mới | Thầy Phúc (S5 A-01, hạn 30/12/2026) | G-10, X-01 |
| Sơ đồ hệ thống hiện tại: Odoo của shop đặt ở đâu, bản nào là bản thật | Anh Khôi | X-02 |
| Chính sách bán hàng hiện có của shop: đổi trả, hoàn tiền, hóa đơn | Anh Nam, chị Hà | G-19 |
| Kết luận tư vấn pháp lý về dữ liệu học viên | Anh Nam (S4 A-03, hạn 15/1/2027) | G-12 |
| Kết quả duyệt thử 100 câu đầu tiên (tốc độ thật) | Thầy Phúc (S5 A-04, hạn 5/1/2027) | G-03 |

## 7. Thuật ngữ (cập nhật)

| Thuật ngữ | Nghĩa theo nguồn | Tình trạng |
|---|---|---|
| Ra mắt | "Khóa học đã công khai và mua được trên website" (S4 §11) | Đã định nghĩa |
| Thời gian ra mắt | Từ ngày có đủ tài liệu gốc đến ngày ra mắt (S4 §3) | Đã định nghĩa |
| Đạt kiểm duyệt | Câu được thầy Phúc đánh dấu "Đạt" trên bảng duyệt (S4 §11), theo 5 tiêu chí (S5 §5) | Đã định nghĩa |
| Câu điểm liệt | Sai là trượt; mỗi đề có đúng 1 câu; danh sách theo Công văn 2262 (S5 §2, Phụ lục) | Đã định nghĩa; chưa rõ sau 1/3/2027 |
| Chương | Nhóm câu hỏi dùng để rút đề (S5 §2) | Đã định nghĩa |
| Đợt duyệt | Một lần gửi tối đa 100 câu cho người kiểm duyệt (S5 §8) | Đã định nghĩa |
| Khóa kỹ năng ngắn hạn | Ngoài phạm vi đợt này (S4 §11) | N/A cho đợt này |
| Mở khóa (cho học viên) | Dùng ngầm ở S4 §4 ("xác nhận tiền về rồi mới mở khóa") | **Chưa định nghĩa** (G-19) |

## 8. Bước tiếp theo đề xuất

1. **Bắt đầu viết BRD v0.3 ngay** từ S1 và S4–S6. Ghi X-01, X-02 và các khoảng trống High vào mục "Vấn đề còn mở" của BRD, kèm người phụ trách và hạn.
2. **Trước khi gửi BRD cho anh Nam ký (hạn 31/12/2026):** giải quyết X-02 với anh Khôi và anh Nam; giải quyết X-01 ngay khi có TT 108 (hạn 30/12/2026).
3. **Một buổi ngắn với chị Hà** về luồng bán và mở khóa (G-19). Sau đó vẽ BPMN to-be gồm cả luồng này, rồi đưa vào workshop xác nhận quy trình (G-07, G-17).
4. **Bổ sung 3 rủi ro** ở mục 5.2 vào danh sách rủi ro của BRD.
5. Sửa ngày trên các tài liệu đầu vào cho khớp với ngày đánh giá (Q-01).
