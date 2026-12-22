# Đánh giá mức độ sẵn sàng: BRD "AI-Assisted Course Authoring on Odoo" (bản nháp v0.1)

**Ngày:** 2026-12-20 · **Người đánh giá:** Claude, cho BA Team · **Số nguồn đã xem:** 4 (1 đối tượng đánh giá, 1 nguồn bằng chứng, 2 nguồn nền) · **Sản phẩm đích:** BRD, BPMN (as-is / to-be)

> **Phạm vi đánh giá.** Báo cáo này đánh giá **chính bản nháp BRD v0.1** (`BRD-AI-Course-Authoring.md`), không chỉ đầu vào thô. Với mỗi mục của BRD và BPMN, báo cáo hỏi hai câu:
> 1. Bản nháp đã có nội dung đó chưa?
> 2. Nội dung đó có **bằng chứng** trong đầu vào (`context.md`) và đã được người có thẩm quyền xác nhận chưa?
>
> Bản nháp BRD **không bị sửa**. Mọi chỉnh sửa đề xuất nằm ở mục 5 và mục 8.

## 1. Tóm tắt điều hành

- **Kết luận chung:** **Chưa sẵn sàng (Not ready)** để trình sponsor ký duyệt. Bản nháp **dùng được làm tài liệu thảo luận** trong buổi phỏng vấn sponsor.
- **Lý do:**
  - Bản nháp có đủ khung, và mọi yêu cầu đều truy được về `context.md`.
  - Nhưng nguồn duy nhất là một ghi chú ý tưởng **chưa xử lý, không ghi ngày, không ghi tác giả, không ai xác nhận**. Vì vậy hầu hết các mục chỉ đạt *Partial*.
  - Mục Core **BRD-23 (phê duyệt và ký duyệt) bị thiếu hoàn toàn**: chưa ai được xác định là người ký duyệt. Theo quy tắc của skill, thiếu mục Core về sponsor hoặc sign-off thì kết luận là **Not ready**.
  - Điểm 39% thấp chủ yếu vì không có quyết định nào được xác nhận, chứ không phải vì bản nháp thiếu cấu trúc.
- **5 khoảng trống chặn nhiều nhất:**
  - **G-01:** Chưa xác định sponsor, người duyệt và quy trình ký duyệt.
  - **G-03:** Không có baseline, target và mốc thời gian cho KPI. Ví dụ: hiện mất bao lâu để làm một khóa học, và "ra mắt" được tính từ lúc nào đến lúc nào.
  - **G-04:** Phạm vi chưa được chốt: việc bán khóa học có nằm trong dự án không, khóa thí điểm là khóa nào, và các kỹ năng Nghe/Nói/Viết làm ở giai đoạn nào.
  - **G-10:** Chưa có văn bản quy định chính thức và luật chấm điểm đầy đủ cho các khóa thi (điểm liệt, điểm đạt, số câu, thời gian), và chưa rõ ai theo dõi khi luật thay đổi.
  - **G-13:** Chưa có ngân sách, hạn chót, tình trạng cấp vốn và chi phí/lợi ích.
- **Có thể làm ngay, với giả định:**
  - Dùng v0.1 làm khung cho buổi phỏng vấn sponsor.
  - Vẽ **BPMN to-be dạng giả thuyết** cho luồng "Người làm nội dung → AI → Người kiểm duyệt → Odoo", để xác nhận trong workshop.
  - Bổ sung các mục còn thiếu dưới dạng mẫu trống: RACI, Stakeholder requirements, Approval.

### Mức sẵn sàng theo sản phẩm

| Sản phẩm | Số mục | Covered | Partial | Missing | Conflicting | N/A | Sẵn sàng % | Kết luận | Mục Core bị thiếu |
|---|---|---|---|---|---|---|---|---|---|
| BRD | 23 | 1 | 16 | 6 | 0 | 0 | **39%** (18/46) | **Not ready** | BRD-23 |
| BPMN (as-is / to-be) | 13 | 0 | 11 | 2 | 0 | 0 | **42%** (11/26) | **Conditionally ready** (to-be dạng giả thuyết) | BP-06, BP-11 |

Công thức: (2 × Covered + Partial) ÷ (2 × số mục áp dụng).

## 2. Danh mục nguồn

| ID | Tên | Loại | Ngày / phiên bản | Tác giả (vai trò) | Nội dung | Trạng thái truy cập | Độ tin cậy / ghi chú |
|---|---|---|---|---|---|---|---|
| S0 | `BRD-AI-Course-Authoring.md` | Bản nháp BRD (**đối tượng đánh giá**) | v0.1, 2026-12-20, Draft | BA Team (Claude soạn) | Đủ 12 mục theo template brd-writer | Đã đọc | Do BA suy ra từ S1. Không thêm sự thật nghiệp vụ mới. Có vài chi tiết vượt quá S1 (xem 5.6). |
| S1 | `context.md`: "Ý tưởng & yêu cầu ban đầu (chưa xử lý)" | Ghi chú ý tưởng | **Không ghi ngày**. File sửa lần cuối 2026-12-17. | **Không ghi tác giả.** Viết ở ngôi "chúng tôi / nhóm", nhiều khả năng là đội của khách hàng. | Bối cảnh, mục tiêu, các loại khóa học, vướng mắc, mong muốn | Đã đọc | **Nguồn bằng chứng duy nhất.** Là *statement* của nhóm khách hàng, **không phải quyết định của sponsor**. Tự ghi là "chưa xử lý". |
| S2 | `system-overview.md` | Mô tả nền về Odoo CE 20.0 | 2026-12-11 | BA Team | Odoo là gì, dành cho ai | Đã đọc | **Chỉ là nền**, không phải nguồn dự án. Không chứa yêu cầu nghiệp vụ. |
| S3 | `use-cases.md` | Danh mục use case của Odoo CE 20.0 | 2026-12-11 | BA Team | Dòng eLearning (đăng khóa học, ghi danh, quiz, chứng chỉ) và Surveys (tạo khảo sát/quiz, cấp chứng chỉ) | Đã đọc | **Chỉ là nền.** Tự ghi là ở mức danh mục, "chưa truy vết vào code". |

**Phân tích lời nói:** Không có biên bản họp hay phỏng vấn nào. Trong S1 có:

| Loại | Số lượng / nội dung |
|---|---|
| Quyết định có thẩm quyền | 0 |
| Statement | Bối cảnh startup, dùng eLearning + Survey, không làm lại website/bán hàng, các vướng mắc ở §3 |
| Mong muốn | Có người kiểm duyệt, và 3 tài liệu ở §4 |
| Open point | "luật lệ có thể thay đổi theo từng năm nên cần kiểm tra kỹ" (§3) |
| Action item / bất đồng | Không có |

## 3. Checklist nội dung đầu ra

### 3.1 BRD

| Ref | Mục / thành phần | Cấp | Trạng thái | Bằng chứng | Nội dung đã có | **Nội dung còn thiếu** | Gap ID |
|---|---|---|---|---|---|---|---|
| BRD-01 | Kiểm soát tài liệu (tác giả, người review, người duyệt) | Detail | Partial | S0 Document Control | Phiên bản 0.1, ngày, tác giả "BA Team", trạng thái Draft | Tên và vai trò của **người review** và **người duyệt** | G-01 |
| BRD-02 | Tóm tắt điều hành | Derived | Partial | S0 §1 | 4 câu: vấn đề, thay đổi, giá trị kỳ vọng | Phụ thuộc BRD-03/04/05 (đều Partial). Chưa có con số giá trị nào để tóm tắt. | G-02 |
| BRD-03 | Bối cảnh và phát biểu vấn đề | Core | Partial | S1 §1, §3; S0 §2 | Startup đã có shop Odoo, muốn mở mảng đào tạo. Đội mỏng, chưa có kinh nghiệm. Làm tay tốn thời gian và dễ sai. 6 pain point P1–P6. | **Bằng chứng định lượng** cho nỗi đau (đã thử làm khóa nào chưa, mất bao lâu, sai bao nhiêu). **Vì sao làm bây giờ** (thị trường, cơ hội, doanh thu). Sponsor chưa xác nhận phát biểu vấn đề. | G-02 |
| BRD-04 | Mục tiêu và chỉ số thành công | Core | Partial | S1 §2 ("rút ngắn thời gian ra mắt"), §4; S0 §3 | 5 mục tiêu BO-01..BO-05, mỗi mục có measure. BO-04 có target 100%. | **Baseline** cho mọi KPI. **Target** cho BO-01, BO-02, BO-03, BO-05. **Mốc thời gian**. **Định nghĩa đo** cho "thời gian ra mắt" (bắt đầu khi nhận tài liệu? kết thúc khi publish hay khi có học viên đầu tiên?). Người chịu trách nhiệm đo (cột Owner đều TBD). | G-03 |
| BRD-05 | Phạm vi: trong phạm vi | Core | Partial | S1 §2, §3; S0 §4.1 | AI tóm tắt, sắp xếp bài, tạo câu hỏi. Kiểm duyệt. Đưa lên eLearning/Survey. Luật thi đặc thù. 3 loại khóa học. 3 tài liệu ở §4. | Sponsor **chưa xác nhận**. **Khóa thí điểm** là khóa nào. **Phân giai đoạn**. Việc **bán khóa học** (giá, thanh toán) có nằm trong phạm vi không: S1 §1 nói "bán khóa học", S1 §2 nói "không xây dựng lại hệ thống bán hàng". Số lượng người làm nội dung và người kiểm duyệt. | G-04 |
| BRD-06 | Phạm vi: ngoài phạm vi | Core | Partial | S1 §2; S0 §4.2 | Không xây lại website và hệ thống bán hàng (có trong S1). Nói/Viết tiếng Anh để giai đoạn sau. | Việc loại Nói/Viết là **đề xuất của BA**, không có trong S1. Nghe tiếng Anh nằm trong hay ngoài phạm vi? Cần sponsor chốt. | G-04 |
| BRD-07 | Các bên liên quan | Core | Partial | S1 §1, §2, §4; S0 §5 | 6 nhóm: chủ startup, người làm nội dung, giáo viên/người kiểm duyệt, học viên, thành viên nhóm, BA Team | **Tên sponsor / người ra quyết định.** Người kiểm duyệt là nội bộ hay chuyên gia thuê ngoài. Mức Influence H/M/L do BA tự gán. Thiếu tiếng nói của bộ phận bán hàng/shop hiện tại và người phụ trách Odoo. | G-05 |
| BRD-08 | RACI / trách nhiệm | Detail | Missing | không có | n/a | Ai **Responsible / Accountable** cho: soạn nội dung, chạy AI, kiểm duyệt, đưa lên Odoo, kiểm tra quy định, phê duyệt publish. Product owner của dòng khóa học. | G-05 |
| BRD-09 | Hiện trạng (as-is) | Core (dự án thay đổi cách làm việc) | Partial | S1 §1; S0 §2.2 | Chưa có quy trình làm khóa học. S1 mô tả cách làm tay *giả định* (đọc tài liệu → soạn bài → gõ câu hỏi lên Odoo). Shop Odoo đang chạy. | Đã ai **thử** làm một khóa học thật chưa (để có as-is thật). Khối lượng: số khóa học và số câu hỏi mỗi khóa dự kiến. Công cụ đang dùng để soạn nội dung (Word, Excel…). | G-06 |
| BRD-10 | Tương lai (to-be) | Core | Partial | S1 §2, §4; S0 §4.1, BR-016 | Luồng ở mức cao trong S1 §2: đưa tài liệu → AI tóm tắt/sắp xếp/tạo câu hỏi → người duyệt → đưa lên Odoo | **S0 không có mục to-be riêng**; to-be chỉ suy ra từ Scope và BR-016. Chưa rõ thứ tự bước, ai làm bước nào, và điểm kiểm tra quy định nằm ở đâu. Chưa có bảng gap as-is → to-be. | G-07 |
| BRD-11 | Yêu cầu nghiệp vụ | Core | Partial | S1 §2–§4; S0 §6 | 16 BR, đúng mẫu "The business needs to… so that…", có ID, MoSCoW, liên kết BO, nguồn | **MoSCoW do BA đề xuất**, chưa được xác nhận. Không BR nào có **owner** xác nhận. BR-014/015/016 là **sản phẩm bàn giao của dự án** (tài liệu, đánh giá), không phải năng lực nghiệp vụ (xem 5.2). | G-08 |
| BRD-12 | Yêu cầu theo từng bên liên quan | Detail | Missing | không có | S1 chỉ ngầm cho thấy người kiểm duyệt cần được xem trước nội dung | Nhu cầu riêng của **học viên** (thiết bị, ngôn ngữ, chứng chỉ, xem lại đáp án), **người làm nội dung**, **người kiểm duyệt**, **chủ shop / bán hàng**. S0 không có mục này. | G-09 |
| BRD-13 | Quy tắc và chính sách nghiệp vụ | Detail | Partial | S1 §3, §4; S0 §7 | RULE-01..04 có nguồn. Quy tắc điểm liệt mô tả bằng ví dụ lái xe. | **Văn bản quy định chính thức** (luật/thông tư sát hạch lái xe đang có hiệu lực). Luật chấm điểm đầy đủ: điểm đạt, số câu, số câu điểm liệt, thời gian. Luật cho các loại khóa khác. Tiêu chí "đạt kiểm duyệt". | G-10 |
| BRD-14 | Nhu cầu dữ liệu và báo cáo | Detail | Missing | không có | n/a | Các báo cáo nghiệp vụ cần: tiến độ sản xuất khóa học, nội dung chờ duyệt, kết quả và tỉ lệ đạt của học viên, doanh thu khóa học. Ai sở hữu dữ liệu khóa học và câu hỏi. | G-11 |
| BRD-15 | Kỳ vọng phi chức năng (mức nghiệp vụ) | Detail | Missing | không có | n/a | **Quyền sử dụng tài liệu nguồn** và bản quyền nội dung AI tạo ra. **Bảo mật** tài liệu khi đưa vào công cụ AI. **Bảo vệ dữ liệu cá nhân học viên** theo quy định đang áp dụng. Yêu cầu lưu vết kiểm duyệt (ai duyệt, khi nào). | G-12 |
| BRD-16 | Giả định | Detail | **Covered** | S0 §8.1, mỗi giả định trỏ về Q-09/Q-13; S1 §1, §4 | 4 giả định, nêu rõ và liên kết câu hỏi mở | (Giả định vốn chưa được kiểm chứng; đã được nêu rõ để xác minh.) | n/a |
| BRD-17 | Ràng buộc | Core | Partial | S1 §1–§3; S0 §8.2 | Đội mỏng, chưa có kinh nghiệm. Không xây lại website/bán hàng. Odoo mặc định chấm theo %. Không thu âm, không chấm tự luận. Luật thay đổi theo năm. | **Ngân sách. Hạn chót.** Ràng buộc nhân sự cụ thể (bao nhiêu người, bao nhiêu giờ). Phiên bản/edition Odoo đang chạy. Nhận định "Odoo mặc định chỉ chấm theo %" là statement trong S1, **chưa được kiểm chứng** (S3 chưa truy vết vào code). | G-13 |
| BRD-18 | Phụ thuộc | Detail | Partial | S1 §2; S0 §8.3 | Shop Odoo hiện có, công cụ AI (Claude Code là một lựa chọn), người kiểm duyệt, nguồn quy định cập nhật | Công cụ AI đã được chọn chưa, **chi phí/giấy phép**. eLearning/Survey đã cài chưa. Ai quản trị Odoo. | G-14 |
| BRD-19 | Rủi ro và giảm thiểu | Detail | Partial | S0 §9 (BA suy ra từ S1 §1, §3, §4) | 6 rủi ro, có mức ảnh hưởng và biện pháp | **Khả năng xảy ra**, **người chịu trách nhiệm** từng rủi ro. Quan điểm của sponsor về rủi ro hàng đầu. | G-15 |
| BRD-20 | Chi phí / lợi ích, business case | Detail (Core nếu chưa có vốn; chưa rõ) | Missing | không có | n/a | Ngân sách, ước tính chi phí (AI, công người kiểm duyệt, Odoo), lợi ích kỳ vọng (doanh thu khóa học, giờ công tiết kiệm). Tình trạng cấp vốn. | G-13 |
| BRD-21 | Tiêu chí thành công / hiện thực hóa lợi ích | Detail | Partial | S0 §10 | Bảng KPI | Chỉ nhắc lại KPI. Chưa có **khi nào và bằng cách nào** sponsor đánh giá thành công sau khi ra mắt (ví dụ sau khóa thí điểm). KPI "All test cases match" vượt quá S1. | G-03 |
| BRD-22 | Thuật ngữ | Detail | Partial | S0 §12; S1 | 11 thuật ngữ | Định nghĩa do BA viết, **chưa được thống nhất**. Thiếu định nghĩa **"ra mắt khóa học"**, **"kiểm duyệt đạt"**, **"khóa kỹ năng ngắn hạn"**. | G-16 |
| BRD-23 | Phê duyệt và ký duyệt | Core | **Missing** | không có | n/a | **Ai ký duyệt** BRD. **Quy trình duyệt** (vòng góp ý, ai được thay đổi phạm vi). S0 không có mục Approval. | G-01 |

**Tổng kết BRD:** 23 mục · 1 Covered · 16 Partial · 6 Missing · 0 Conflicting · 0 N/A · Sẵn sàng **39%** · Mục Core bị thiếu: **BRD-23**

### 3.2 BPMN (as-is / to-be)

Quy trình mô hình hóa: **"Sản xuất và phát hành một khóa học mới"**.

- **As-is** chỉ là cách làm tay giả định, vì chưa có quy trình thật.
- **To-be** là luồng Người làm nội dung + AI + Người kiểm duyệt + Odoo.

| Ref | Thành phần | Cấp | Trạng thái | Bằng chứng | Nội dung đã có | **Nội dung còn thiếu** | Gap ID |
|---|---|---|---|---|---|---|---|
| BP-01 | Tên, mục đích, ranh giới quy trình | Core | Partial | S1 §2 | Bắt đầu từ việc "đưa tài liệu vào", kết thúc khi nội dung được đưa lên Odoo | **Điểm kết thúc**: khi publish, khi mở bán, hay khi học viên học được? Việc bán/ghi danh có thuộc quy trình không? | G-07 |
| BP-02 | Sự kiện khởi đầu / trigger | Core | Partial | S1 §2 (ngầm định) | Người làm nội dung có tài liệu nguồn | **Ai quyết định mở một khóa mới** và dựa trên gì. Trigger cập nhật khi **luật thay đổi** (khóa đã phát hành phải sửa). | G-07 |
| BP-03 | Người tham gia: pool và lane | Core | Partial | S1 §2, §4 | Người làm nội dung, AI, người/giáo viên kiểm duyệt, Odoo (eLearning/Survey), học viên | **Ai đưa nội dung lên Odoo** (người làm nội dung hay quản trị viên). Người kiểm duyệt là nội bộ hay bên ngoài. Có lane cho người phê duyệt publish cuối cùng không. | G-05 |
| BP-04 | Các bước theo thứ tự, kèm người thực hiện | Core | Partial | S1 §2, §3, §4 | Đưa tài liệu → AI tóm tắt → AI sắp xếp bài → AI tạo câu hỏi + đáp án → kiểm duyệt → đưa lên Odoo (qua file import hoặc công cụ) | **Bước kiểm tra quy định** nằm ở đâu và ai làm. Bước **cấu hình luật chấm điểm** cho khóa thi. Người thực hiện từng bước chưa được xác nhận. | G-07 |
| BP-05 | Gateway: điểm quyết định và điều kiện | Core | Partial | S1 §3, §4 | Gateway kiểm duyệt (đạt / không đạt). Gateway theo loại khóa (thi chuẩn hóa / ngoại ngữ / kỹ năng). | **Tiêu chí kiểm duyệt đạt.** Duyệt từng câu hay cả khóa. Điều kiện phân nhánh theo loại khóa. | G-17 |
| BP-06 | Ngoại lệ, vòng lặp, leo thang | Core (to-be) | **Missing** | không có | n/a | Nội dung bị **từ chối** quay về bước nào (AI tạo lại hay người sửa tay), tối đa bao nhiêu lần. Luật thay đổi sau khi đã phát hành. Người kiểm duyệt vắng mặt hoặc quá tải. AI tạo sai định dạng. | G-17 |
| BP-07 | Sự kiện kết thúc / kết quả | Core | Partial | S1 §2, §4 | Kết quả thành công: khóa học có trên Odoo | Các kết quả khác: **bị hủy**, **bị từ chối hẳn**, **tạm gỡ** do luật thay đổi | G-17 |
| BP-08 | Dữ liệu và tài liệu | Detail | Partial | S1 §2 | Tài liệu nguồn, bản tóm tắt, dàn bài, danh sách câu hỏi và đáp án, file import | **Định dạng** tài liệu nguồn (PDF, Word, web). Mẫu tài liệu nguồn thật cho khóa thí điểm. | G-18 |
| BP-09 | Hệ thống ở từng bước | Detail | Partial | S1 §2; S3 (dòng eLearning, Surveys) | Odoo eLearning, Odoo Survey, công cụ AI, "file import hoặc công cụ hỗ trợ như Claude Code" | Bước nào làm tay, bước nào có hệ thống hỗ trợ. Công cụ AI cụ thể. | G-18 |
| BP-10 | Luồng thông điệp với bên ngoài | Detail | Partial | S1 §3 | Bên ngoài: cơ quan ban hành quy định (gián tiếp), học viên | Cách nhận **thông tin thay đổi quy định**. Có chuyên gia ngoài tham gia duyệt không. | G-10 |
| BP-11 | Thời gian, khối lượng, SLA | Core (vì mục tiêu BO-01 là thời gian chu trình) | **Missing** | không có | n/a | Thời gian từng bước hiện nay (giả định làm tay) và mong muốn. Thời gian chờ duyệt. Số khóa mỗi tháng. Số câu hỏi mỗi khóa. | G-03 |
| BP-12 | Phân biệt as-is / to-be và điểm đau theo bước | Core (cần cả hai sơ đồ) | Partial | S1 §1; S0 §2.2 | Pain point P1–P6 | As-is chỉ là **giả định** vì chưa có quy trình thật. Chưa gắn pain point vào từng bước. Cần quyết định có vẽ as-is không, hay chỉ vẽ to-be. | G-06 |
| BP-13 | Quy trình con và mức chi tiết | Detail | Partial | S1 §3 | Các quy trình con tiềm năng: cấu hình bài thi có điểm liệt, kiểm tra quy định, xử lý bài nghe | Nội dung các quy trình con. Có tách quy trình "cập nhật khóa học khi luật đổi" không. | G-10 |

**Tổng kết BPMN:** 13 mục · 0 Covered · 11 Partial · 2 Missing · 0 Conflicting · 0 N/A · Sẵn sàng **42%** · Mục Core bị thiếu: **BP-06, BP-11**

**Kết luận BPMN:** *Conditionally ready*. Có thể vẽ to-be dạng giả thuyết, vì đã có lane và luồng chính. Hai mục Core bị thiếu (ngoại lệ, thời gian) có thể đóng nhanh trong một workshop.

## 4. Kiểm tra chéo theo miền thông tin

C = Covered · P = Partial · M = Missing · X = Conflicting · N/A = không áp dụng.

| Miền | Đánh giá | Hạng mục chưa được nêu ở mục 3 |
|---|---|---|
| A. Bối cảnh và chiến lược | P | A1 P · A2 P · A3 **M** (baseline) · A4 **M** · A5 P · A6 P · A7 C · A8 P · A9 P |
| B. Các bên liên quan | P/M | B2 **M** (sponsor, người ký). **B3 M:** số lượng người làm nội dung và người kiểm duyệt, chân dung học viên (độ tuổi, thiết bị, mục tiêu học). **B5 M:** chuyên gia nội dung (giáo viên lái xe, giáo viên tiếng Anh) có thời gian tham gia không. |
| C. Hiện trạng | P | **C4 M:** khối lượng. **C5 M:** chưa có mẫu tài liệu nguồn nào được cung cấp. C2 P: biết shop chạy Odoo nhưng chưa rõ phiên bản/edition và các app đã cài. |
| D. Tương lai | P | **D4 M:** chưa có kỳ vọng về phân giai đoạn hay mốc phát hành (khóa nào trước, khi nào). |
| L. Quản trị | M/P | L1 **M** (quy trình phê duyệt yêu cầu). L2 **M** (kiểm soát thay đổi, mức Medium). L3 P (MoSCoW do BA đề xuất). L4 P (thuật ngữ chưa thống nhất). |
| J. Chuyển giao (mức cao) | M (mức Medium) | J2: **đào tạo** người làm nội dung và người kiểm duyệt dùng AI và Odoo. J3: kế hoạch **thí điểm** rồi mở rộng. J4: ai hỗ trợ học viên sau khi ra mắt. J1: N/A (không có dữ liệu khóa học cũ cần chuyển). |

**Kiểm tra artifact RUP Inception:**

| Artifact | Tình trạng |
|---|---|
| Vision | Có một phần (S0 §1, §4) |
| Stakeholder Requests | Có một phần (S1, chưa xác nhận) |
| Business Case | **Chưa có** |
| Glossary | Có một phần (S0 §12) |
| Risk List | Có một phần (S0 §9) |
| Use-case model survey | Chưa có (chưa đến giai đoạn này) |

→ Độ trưởng thành: **đầu giai đoạn Inception**.

## 5. Vấn đề chất lượng của đầu vào và bản nháp

### 5.1 Mâu thuẫn
Không có mâu thuẫn trực tiếp giữa các nguồn. Có một điểm *dễ bị hiểu thành mâu thuẫn*:
- S1 §1: "mở thêm mảng đào tạo và **bán khóa học trực tuyến**".
- S1 §2: "**không xây dựng lại** website hay hệ thống bán hàng".

Cách hiểu hợp lý nhất là dùng lại hệ thống bán hàng hiện có. Nhưng việc *cấu hình* bán khóa học (giá, thanh toán, ghi danh) có thuộc dự án hay không thì chưa rõ. Người giải quyết: sponsor (G-04, Q-08 trong S0).

### 5.2 Mơ hồ và thuật ngữ chưa định nghĩa
- **"Ra mắt khóa học"** (S1 §2) là nền của KPI BO-01 nhưng chưa có định nghĩa (G-03, G-16).
- **"Người/giáo viên"** (S1 §4): chưa rõ một người hay một nhóm, nội bộ hay thuê ngoài (G-05).
- **"Kiểm tra kỹ"** luật lệ (S1 §3): ai kiểm tra, dựa trên văn bản nào, bao lâu một lần (G-10).
- **"Nhiều loại khóa học"**: không có danh sách hay số lượng mục tiêu (G-04).
- **Trong S0:** BR-014, BR-015, BR-016 là **sản phẩm bàn giao của dự án** (bộ tài liệu và bản đánh giá ở S1 §4), không phải năng lực nghiệp vụ lâu dài. Nên chuyển sang một mục "Project deliverables", hoặc ghi rõ là yêu cầu cho dự án phân tích (G-08).

### 5.3 Giả định cần xác minh
- eLearning và Survey cài được trên hệ thống hiện có (Q-13).
- Có tài liệu nguồn dạng số và có quyền sử dụng chúng (Q-09).
- "Odoo mặc định chỉ chấm điểm trung bình theo %" và "không thu âm / không chấm tự luận / chèn âm thanh bất tiện" là **statement trong S1**. Hai nguồn S2/S3 không xác minh chúng ở mức code. Cần kiểm chứng trên Odoo trước khi BRD dùng chúng làm ràng buộc (G-14).

### 5.4 Nhảy sang giải pháp (solution-jumping)
- S1 §2 nêu công cụ trước nhu cầu: "qua file import hoặc công cụ hỗ trợ như Claude Code". S0 đã đặt nó đúng chỗ, chỉ là một *lựa chọn* trong Dependencies. Nên giữ như vậy.
- S1 chọn sẵn **eLearning + Survey**. Đây là ràng buộc hợp lý (tận dụng nền tảng có sẵn), nhưng cần **sponsor xác nhận đó là ràng buộc**, không chỉ là ý tưởng.

### 5.5 Thiếu tiếng nói của các bên
- **Sponsor / chủ startup:** chưa có quyết định nào.
- **Chuyên gia nội dung** (giáo viên lái xe, giáo viên tiếng Anh): là người sẽ kiểm duyệt nhưng chưa được hỏi.
- **Học viên:** không có nhu cầu nào được ghi nhận.
- **Bộ phận bán hàng / vận hành shop:** tác động đến khâu bán khóa học.
- **Người quản trị Odoo.**
- **Tài chính:** ngân sách.
- **Pháp lý:** bản quyền tài liệu nguồn.

### 5.6 Nguồn cũ hoặc thiếu thẩm quyền, và nội dung trong S0 vượt quá đầu vào
- S1 không có ngày, không có tác giả, tự ghi "chưa xử lý". Mọi nội dung chỉ là *statement*.
- **Nội dung S0 không có trong S1:** BA đã gắn nhãn đúng cách, nhưng cần nhận diện rõ:
  - **Q-05** nhắc đến mốc thay đổi luật 2027-03-01, lấy từ phân tích trước đó trong workspace, **không có trong S1**. Cần xác nhận bằng văn bản quy định chính thức.
  - **KPI "All test cases match"** (S0 §10) do BA đặt ra.
  - **Mức Influence H/M/L** (S0 §5) và **Impact** của rủi ro (S0 §9) do BA đánh giá.
  - **MoSCoW** (S0 §6) do BA đề xuất. S0 đã ghi chú điều này.
  - **BO-04 target 100%** được suy ra hợp lý từ S1 §4 ("vẫn có người vào xem lại… trước khi cho học viên học").

## 6. Danh sách khoảng trống và kế hoạch khơi gợi

Cột "Q trong S0" nối với câu hỏi mở đã có trong bản nháp BRD. "Mới" nghĩa là bản nháp chưa có câu hỏi này.

| Gap ID | Nội dung còn thiếu | Mục checklist | Chặn sản phẩm | Câu hỏi | Hỏi ai | Kỹ thuật | Ưu tiên | Q trong S0 |
|---|---|---|---|---|---|---|---|---|
| G-01 | Sponsor, người review, người duyệt, quy trình ký duyệt BRD | BRD-01, BRD-23 | BRD | 1) Ai là người ra quyết định cuối cùng về dự án này? 2) Ai cần review BRD, và ai ký? 3) Góp ý mấy vòng, và ai được thay đổi phạm vi? | Chủ startup | Phỏng vấn sponsor | **Critical** | Mới |
| G-02 | Bằng chứng định lượng về vấn đề, và lý do làm bây giờ | BRD-02, BRD-03 | BRD | 1) Công ty đã thử làm khóa học nào bằng tay chưa? Mất bao lâu, gặp lỗi gì? 2) Vì sao mở mảng đào tạo lúc này (nhu cầu khách hàng hiện có, đối thủ, doanh thu mục tiêu)? | Chủ startup | Phỏng vấn sponsor | High | Mới |
| G-03 | Baseline, target, mốc thời gian, định nghĩa đo cho KPI; thời gian từng bước; tiêu chí đánh giá thành công sau ra mắt | BRD-04, BRD-21, BP-11 | BRD, BPMN | 1) "Ra mắt" tính từ lúc nhận tài liệu đến lúc publish, hay đến lúc có học viên đầu tiên? 2) Làm tay một khóa ước mất bao nhiêu ngày? Mục tiêu là bao nhiêu, đến khi nào? 3) Mức lỗi nội dung chấp nhận được? 4) Muốn có bao nhiêu khóa / loại khóa, đến khi nào? 5) Sau khóa thí điểm, dựa vào đâu để quyết định mở rộng? | Chủ startup | Phỏng vấn sponsor | **Critical** | Q-01, Q-04, Q-11 |
| G-04 | Xác nhận phạm vi: bán khóa học, khóa thí điểm, phân giai đoạn, kỹ năng Nghe/Nói/Viết | BRD-05, BRD-06 | BRD, BPMN | 1) Cấu hình bán khóa học (giá, thanh toán, ghi danh) trên shop hiện có thuộc dự án này hay việc khác? 2) Khóa đầu tiên là khóa nào: lái xe hạng nào, hay tiếng Anh? 3) Nghe/Nói/Viết làm ở giai đoạn 1, hay chỉ đánh giá hướng phát triển? | Chủ startup | Phỏng vấn sponsor | **Critical** | Q-02, Q-07, Q-08 |
| G-05 | Danh tính các bên, người kiểm duyệt, RACI, người đưa nội dung lên Odoo | BRD-07, BRD-08, BP-03 | BRD, BPMN | 1) Ai làm nội dung, ai kiểm duyệt (nội bộ hay chuyên gia thuê), mỗi người có bao nhiêu giờ mỗi tuần? 2) Ai đưa nội dung lên Odoo? 3) Ai chịu trách nhiệm cuối cùng cho chất lượng một khóa? | Chủ startup | Phỏng vấn sponsor, rồi workshop RACI | High | Q-03 |
| G-06 | As-is thật (nếu có) và khối lượng | BRD-09, BP-12 | BRD, BPMN | 1) Hiện nay có ai soạn nội dung đào tạo không, bằng công cụ gì? 2) Mỗi khóa dự kiến có bao nhiêu bài, bao nhiêu câu hỏi? 3) Có cần vẽ sơ đồ as-is không, hay chỉ cần to-be? | Người làm nội dung, chủ startup | Phỏng vấn, phân tích tài liệu | Medium | Mới |
| G-07 | To-be: trigger, ranh giới, các bước và người thực hiện | BRD-10, BP-01, BP-02, BP-04 | BRD, BPMN | 1) Ai quyết định mở khóa mới? 2) Quy trình kết thúc ở bước publish hay mở bán? 3) Kiểm tra quy định trước hay sau khi AI tạo câu hỏi, và ai làm? | Chủ startup, người làm nội dung, người kiểm duyệt | Workshop vẽ quy trình to-be (dùng BPMN giả thuyết) | High | Mới |
| G-08 | Xác nhận BR, mức ưu tiên và owner; tách sản phẩm bàn giao của dự án khỏi BR | BRD-11 | BRD | 1) Sponsor có đồng ý với MoSCoW đề xuất không, nhất là "Won't" cho Nói/Viết? 2) Ai là owner xác nhận từng BR? 3) Ba tài liệu ở S1 §4 là sản phẩm của dự án phân tích, có đồng ý tách khỏi danh sách BR không? | Chủ startup | Phỏng vấn sponsor (duyệt từng BR) | High | Q-12 |
| G-09 | Yêu cầu theo từng nhóm bên liên quan | BRD-12 | BRD | 1) Học viên cần gì (học trên điện thoại, chứng chỉ, xem giải thích đáp án)? 2) Người kiểm duyệt cần gì để duyệt nhanh? 3) Bộ phận bán hàng cần gì? | Học viên tiềm năng (khách hàng shop), người kiểm duyệt, bộ phận bán hàng | Khảo sát khách hàng hiện có, phỏng vấn | Medium | Q-14 (một phần) |
| G-10 | Văn bản quy định chính thức, luật chấm điểm đầy đủ, cách theo dõi thay đổi, quy trình con cập nhật khóa học | BRD-13, BP-10, BP-13 | BRD, BPMN | 1) Văn bản nào đang có hiệu lực cho sát hạch lý thuyết từng hạng (A1, B…)? Có thay đổi sắp tới không (xác nhận mốc 2027-03-01)? 2) Mỗi bài thi có bao nhiêu câu, bao nhiêu câu điểm liệt, điểm đạt, thời gian? 3) Ai theo dõi thay đổi, và khóa đang bán được cập nhật thế nào? 4) Khóa tiếng Anh và khóa kỹ năng có luật chấm riêng không? | Người kiểm duyệt / chuyên gia nội dung lái xe, chủ startup | Phân tích tài liệu (văn bản quy định), rồi bảng quyết định chấm điểm | High | Q-05, Q-06 |
| G-11 | Nhu cầu báo cáo và quyền sở hữu dữ liệu | BRD-14 | BRD | 1) Quản lý cần theo dõi những gì: số khóa đang soạn, đang chờ duyệt, tỉ lệ đạt, doanh thu? 2) Ai sở hữu ngân hàng câu hỏi? | Chủ startup | Phỏng vấn | Medium | Mới |
| G-12 | Kỳ vọng phi chức năng mức nghiệp vụ: bản quyền, bảo mật tài liệu khi dùng AI, dữ liệu cá nhân học viên, lưu vết kiểm duyệt | BRD-15 | BRD | 1) Tài liệu nguồn lấy từ đâu, có quyền dùng cho khóa trả phí không? 2) Có tài liệu nào không được đưa vào công cụ AI? 3) Có cần lưu ai đã duyệt nội dung nào, khi nào không? 4) Quy định bảo vệ dữ liệu cá nhân nào áp dụng cho dữ liệu học viên? | Chủ startup (và tư vấn pháp lý nếu có) | Phỏng vấn, checklist NFR | Medium | Q-09 |
| G-13 | Ngân sách, hạn chót, tình trạng cấp vốn, chi phí / lợi ích | BRD-17, BRD-20 | BRD | 1) Ngân sách cho dự án và cho chi phí AI hằng tháng? 2) Hạn chót cho bộ tài liệu và cho khóa thí điểm? 3) Đã có vốn chưa, hay BRD dùng để xin vốn? 4) Doanh thu hoặc lợi ích kỳ vọng? | Chủ startup | Phỏng vấn sponsor | High | Q-10 |
| G-14 | Xác nhận phụ thuộc và ràng buộc kỹ thuật ở mức nghiệp vụ: công cụ AI, phiên bản/edition Odoo, app đã cài, kiểm chứng giới hạn mặc định của Odoo | BRD-17, BRD-18 | BRD | 1) Shop chạy Odoo phiên bản/edition nào, ai quản trị? 2) eLearning/Survey đã cài chưa? 3) Đã chọn công cụ AI nào, chi phí bao nhiêu? | Người quản trị Odoo, chủ startup | Phỏng vấn, kiểm tra hệ thống | Medium | Q-13 |
| G-15 | Khả năng xảy ra và owner của rủi ro | BRD-19 | BRD | Sponsor thấy 3 rủi ro nào lớn nhất? Ai theo dõi từng rủi ro? | Chủ startup | Phỏng vấn (rà danh sách rủi ro trong S0) | Low | Mới |
| G-16 | Thống nhất thuật ngữ | BRD-22 | BRD | Thống nhất định nghĩa "ra mắt khóa học", "kiểm duyệt đạt", "khóa kỹ năng ngắn hạn" | Chủ startup, người kiểm duyệt | Rà glossary trong buổi review | Low | Mới |
| G-17 | Tiêu chí kiểm duyệt, vòng lặp từ chối, các kết quả kết thúc, xử lý khi luật đổi sau phát hành | BP-05, BP-06, BP-07 (và BRD-13) | BPMN, BRD | 1) Nội dung "đạt" khi nào: đúng nguồn, đúng quy định, không lỗi chính tả? 2) Bị từ chối thì quay lại AI tạo lại hay người sửa tay, tối đa mấy lần? 3) Khóa đã phát hành mà luật đổi thì tạm gỡ hay sửa ngay? 4) Người kiểm duyệt vắng thì ai thay? | Người kiểm duyệt, chủ startup | Workshop kịch bản "chuyện gì xảy ra nếu…" | High | Mới |
| G-18 | Định dạng tài liệu nguồn, dữ liệu và hệ thống ở từng bước | BP-08, BP-09 | BPMN (chi tiết hơn để cho SRS) | 1) Tài liệu nguồn ở dạng gì? 2) Có thể gửi mẫu tài liệu cho khóa thí điểm không? | Người làm nội dung | Phân tích tài liệu | Medium | Q-09 (một phần) |

**Thang ưu tiên:**

| Mức | Ý nghĩa |
|---|---|
| Critical | Chặn việc bắt đầu sản phẩm tiếp theo |
| High | Chặn một sản phẩm đích |
| Medium | Cần có trước khi ký duyệt |
| Low | Có thì tốt |

### Câu hỏi theo từng bên liên quan

**Chủ startup (sponsor dự kiến)**, gom vào một buổi phỏng vấn khoảng 60–90 phút, dùng S0 làm khung:
1. Ai ra quyết định và ký duyệt, ai review? (G-01)
2. Đã thử làm khóa học nào chưa? Vì sao làm bây giờ? (G-02)
3. "Ra mắt" nghĩa là gì? Baseline, target, mốc thời gian, mức lỗi chấp nhận được, số khóa mục tiêu? (G-03)
4. Bán khóa học có thuộc dự án không? Khóa thí điểm là khóa nào? Nghe/Nói/Viết làm giai đoạn nào? (G-04)
5. Ai làm nội dung, ai kiểm duyệt, ai đưa lên Odoo? (G-05)
6. Duyệt MoSCoW và owner cho từng BR. Có đồng ý tách 3 tài liệu bàn giao khỏi danh sách BR không? (G-08)
7. Ngân sách, hạn chót, vốn, lợi ích kỳ vọng? (G-13)
8. Báo cáo cần theo dõi? Bản quyền và bảo mật tài liệu? (G-11, G-12)
9. Ba rủi ro lớn nhất? (G-15)

**Người kiểm duyệt / chuyên gia nội dung (lái xe, tiếng Anh)**:
1. Văn bản quy định nào đang có hiệu lực, có thay đổi sắp tới không? (G-10)
2. Luật chấm điểm đầy đủ cho từng bài thi? (G-10)
3. Tiêu chí "đạt kiểm duyệt", vòng lặp khi từ chối, xử lý khi luật đổi? (G-17)
4. Cần gì để duyệt nhanh? (G-09)

**Người làm nội dung**:
1. Có đang soạn nội dung không, bằng công cụ gì, khối lượng bao nhiêu? (G-06)
2. Định dạng tài liệu nguồn, và gửi mẫu? (G-18)

**Người quản trị Odoo**:
1. Phiên bản/edition, app đã cài, ai quản trị? (G-14)

**Học viên tiềm năng (khách hàng shop hiện có)**:
1. Muốn học gì, trên thiết bị nào, có cần chứng chỉ không? (G-09)

### Tài liệu cần xin

| Tài liệu | Xin từ ai | Đóng gap |
|---|---|---|
| Văn bản quy định sát hạch lý thuyết lái xe đang có hiệu lực, và văn bản thay thế sắp áp dụng (nếu có) | Người kiểm duyệt / chuyên gia lái xe | G-10, G-17 |
| Bộ tài liệu nguồn mẫu cho khóa thí điểm, kèm thông tin quyền sử dụng | Người làm nội dung, chủ startup | G-12, G-18 |
| Ngân sách và kế hoạch / lộ trình mở mảng đào tạo | Chủ startup | G-03, G-13 |
| Danh sách khóa học dự kiến (loại, thứ tự, thời điểm) | Chủ startup | G-03, G-04 |
| Thông tin hệ thống Odoo hiện tại (phiên bản, edition, app đã cài) | Người quản trị Odoo | G-14 |
| Số liệu khách hàng hiện có của shop, hoặc khảo sát nhu cầu học (nếu có) | Chủ startup, bộ phận bán hàng | G-02, G-09 |

## 7. Thuật ngữ (nháp)

| Thuật ngữ | Nghĩa theo nguồn (trích dẫn) | Tình trạng |
|---|---|---|
| Điểm liệt (critical question) | "sai 1 câu điểm liệt là rớt luôn dù các câu khác đúng hết" (S1 §3) | Đã định nghĩa bằng ví dụ. Cần văn bản chính thức (G-10). |
| Khóa trắc nghiệm / ôn thi chuẩn hóa | Ví dụ: thi sát hạch lái xe (S1 §3) | Định nghĩa bằng ví dụ |
| Khóa kỹ năng ngắn hạn | Chỉ được nhắc tên (S1 §3) | **Chưa định nghĩa** (G-16) |
| Ra mắt khóa học | "rút ngắn thời gian ra mắt một khóa học mới" (S1 §2) | **Chưa định nghĩa.** Là nền của KPI (G-03). |
| Người làm nội dung | Người đưa tài liệu vào cho AI (S1 §2) | Đã định nghĩa (S0 §12) |
| Người/giáo viên kiểm duyệt | Người "xem lại nội dung AI tạo ra trước khi cho học viên học" (S1 §4) | Một phần: chưa rõ vai trò, số lượng, nội bộ hay ngoài (G-05) |
| Kiểm duyệt đạt | Không có trong nguồn | **Chưa định nghĩa** (G-17) |
| eLearning / Survey | Hai tính năng Odoo sẽ tận dụng (S1 §1). Mô tả ở S3. | Đã định nghĩa |
| File import | "qua file import hoặc công cụ hỗ trợ như Claude Code" (S1 §2) | Mức giải pháp. Để dành cho SRS. |
| Nghe / Nói / Viết | Các kỹ năng tiếng Anh Odoo chưa hỗ trợ tốt (S1 §3) | Đã định nghĩa |

## 8. Bước tiếp theo đề xuất

1. **Phỏng vấn sponsor** (đóng G-01, G-02, G-03, G-04, G-05, G-08, G-11, G-12, G-13, G-15). Dùng S0 v0.1 làm khung và danh sách câu hỏi ở mục 6. Ghi lại các quyết định kèm tên người quyết định.
2. **Xin tài liệu** theo bảng "Tài liệu cần xin", trước hết là văn bản quy định lái xe và tài liệu nguồn mẫu cho khóa thí điểm.
3. **Buổi làm việc với người kiểm duyệt / chuyên gia lái xe**: dựng bảng quyết định luật chấm điểm và tiêu chí kiểm duyệt (G-10, G-17).
4. **Song song:** vẽ **BPMN to-be dạng giả thuyết** từ S1 §2 và S0. Dùng nó trong **workshop quy trình** để đóng G-07 và G-17 (ngoại lệ, kết quả kết thúc) và đo thời gian từng bước (G-03 / BP-11).
5. **Cập nhật BRD lên v0.2:**
   - Thêm mục **Approval / Sign-off**, **RACI**, **Stakeholder requirements**, **Future state (to-be) summary**, **Data & reporting**, **Business-level NFR**, **Cost/benefit**.
   - Chuyển BR-014/015/016 sang mục "Project deliverables".
   - Thêm khả năng xảy ra và owner cho rủi ro.
   - Thay các TBD bằng giá trị đã xác nhận.
   - Đánh dấu nguồn và người xác nhận cho từng BR.
   - Thêm các câu hỏi "Mới" từ mục 6 vào phần Open Questions.
6. **Chạy lại bài đánh giá này** sau buổi phỏng vấn sponsor. Ngưỡng hợp lý để trình ký: mọi mục Core ít nhất Partial **có xác nhận của sponsor**, BRD-23 đã có, và mức sẵn sàng ≥ 70–80%.
