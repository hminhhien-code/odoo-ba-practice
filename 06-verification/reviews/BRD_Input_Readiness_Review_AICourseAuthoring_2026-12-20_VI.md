# Đánh giá mức sẵn sàng của đầu vào: Soạn khóa học có AI hỗ trợ trên Odoo

**Ngày:** 2026-12-20 · **Người đánh giá:** Claude, cho BA Team · **Số nguồn đã xem:** 3 · **Sản phẩm đích:** BRD, BPMN (as-is / to-be)

> *Bản tiếng Việt của `BRD_Input_Readiness_Review_AICourseAuthoring_2026-12-20.md`. Nếu hai bản có chỗ khác nhau, bản tiếng Anh là bản gốc.*

> Phạm vi của bài đánh giá này: chỉ các đầu vào thô trong `Input Documents/`. Các sản phẩm trước đó **không** được tính là nguồn, vì chúng được suy ra từ chính các đầu vào này:
> - `Output Documents/BRD-AI-Course-Authoring.md` (v0.1);
> - `Output Documents/BRD-AI-Course-Authoring-v0.2.md`;
> - `Document Review Reports/BRD-Readiness-Review.md` (đánh giá bản nháp v0.1).
>
> Mã khoảng trống (Gap ID) ở đây giữ theo bài đánh giá trước khi cùng một khoảng trống, để hai báo cáo đọc được cùng nhau.

## 1. Tóm tắt điều hành

- **Kết luận chung:** **Chưa sẵn sàng (Not ready)** để viết BRD.
- **Lý do:**
  - Đầu vào chỉ là một ghi chú ý tưởng ngắn (S1). Ghi chú nêu rõ bối cảnh, ý định, các loại khóa học, các vướng mắc chính và mong muốn của nhóm. Như vậy đủ để phác thảo vấn đề, phạm vi và một luồng to-be.
  - Nhưng S1 không có ngày, không có tác giả, và không ai có thẩm quyền xác nhận. S1 **không có mục tiêu đo được, không có sponsor, không có người ký duyệt, không có ngân sách, hạn chót hay chi phí/lợi ích**.
  - Mục Core **BRD-23 (phê duyệt và ký duyệt)** bị thiếu. Theo quy tắc của skill, thiếu mục về sponsor hoặc ký duyệt thì kết luận là Not ready.
  - Không áp dụng điều chỉnh mức kết luận.
- **5 khoảng trống chặn nhiều nhất:**
  - **G-01:** Chưa xác định sponsor, người duyệt và quy trình ký duyệt; S1 không có tác giả và chưa được xác nhận.
  - **G-03:** Không có KPI, baseline, target hay mốc thời gian cho "rút ngắn thời gian ra mắt khóa học". "Ra mắt" chưa được định nghĩa.
  - **G-04:** Phạm vi chưa được xác nhận: việc bán khóa học có thuộc dự án không, khóa thí điểm là khóa nào, các kỹ năng tiếng Anh làm khi nào.
  - **G-10:** Chưa có văn bản quy định chính thức, và chưa có luật chấm điểm đầy đủ cho các khóa thi.
  - **G-13:** Chưa có ngân sách, hạn chót, tình trạng vốn hay lợi ích kỳ vọng.
- **Có thể làm ngay, với giả định:**
  - Phát biểu vấn đề và phạm vi **dạng nháp** (BRD-03, BRD-05, BRD-06).
  - Phác thảo quy trình to-be **dạng giả thuyết** để dùng trong workshop (BP-01 đến BP-05).
  - Danh sách câu hỏi cho buổi phỏng vấn sponsor (§6).
  - Không nội dung nào ở đây được trình bày như đã quyết định.

### Mức sẵn sàng theo sản phẩm

| Sản phẩm | Số mục | Covered | Partial | Missing | Conflicting | N/A | Sẵn sàng % | Kết luận | Mục Core bị thiếu |
|---|---|---|---|---|---|---|---|---|---|
| BRD | 23 | 0 | 16 | 7 | 0 | 0 | **34.8%** (16/46) | **Not ready** | BRD-23 |
| BPMN (as-is / to-be) | 13 | 0 | 11 | 2 | 0 | 0 | **42.3%** (11/26) | **Conditionally ready** (to-be dạng giả thuyết) | BP-06, BP-11 |

## 2. Danh mục nguồn

| ID | Tên | Loại | Ngày / phiên bản | Tác giả / người nói (vai trò) | Nội dung | Trạng thái truy cập | Độ tin cậy / ghi chú |
|---|---|---|---|---|---|---|---|
| S1 | `context.md`: "Ý tưởng & yêu cầu ban đầu (chưa xử lý)" | Ghi chú ý tưởng (tiếng Việt) | **Không ghi ngày** (file sửa lần cuối 2026-12-17); không có phiên bản | **Không ghi tác giả.** Viết ở ngôi "chúng tôi / nhóm", nhiều khả năng là nhóm khách hàng. | §1 bối cảnh; §2 ý định; §3 loại khóa học và vướng mắc; §4 mong muốn cuối cùng và tài liệu được yêu cầu | Đã đọc | **Nguồn nghiệp vụ duy nhất.** Tự ghi là "chưa xử lý". Gồm phát biểu và mong muốn, **không có quyết định**. |
| S2 | `system-overview.md`: tổng quan Odoo Community 20.0 | Mô tả nền tảng | 2026-12-11 | BA Team | Odoo là gì, dành cho ai, Community và Enterprise | Đã đọc | **Chỉ là nền.** Không chứa yêu cầu nghiệp vụ của dự án này. |
| S3 | `use-cases.md`: danh mục use case Odoo CE 20.0 | Danh mục nền tảng | 2026-12-11 | BA Team | Dòng eLearning (đăng khóa học; ghi danh, quiz, chứng chỉ) và Surveys (khảo sát/quiz; kết quả, chứng chỉ) | Đã đọc | **Chỉ là nền.** Mức danh mục, "chưa truy vết vào code". Xác nhận eLearning và Survey tồn tại. Không xác nhận các giới hạn mà S1 §3 nêu. |

Không có link, hình ảnh hay biên bản họp nào được cung cấp.

**Phân tích phát biểu (S1):**

| Loại | Số lượng | Nội dung |
|---|---|---|
| Quyết định | 0 | — |
| Phát biểu | 7 | S1 §1 (bối cảnh, đội nhỏ); §2 (không xây lại website và bán hàng, AI hỗ trợ soạn nháp, đưa lên Odoo); §3 (luật điểm liệt, Odoo chấm theo %, luật thay đổi theo năm, giới hạn kỹ năng tiếng Anh) |
| Mong muốn | 2 | S1 §4 (có người kiểm duyệt trước khi học viên học; một bộ tài liệu gồm 3 phần) |
| Điểm còn mở | 1 | S1 §3 ("nội dung luật lệ… cần kiểm tra kỹ", chưa có người phụ trách) |
| Việc cần làm | 0 | — |
| Bất đồng | 0 | — |

## 3. Checklist nội dung đầu ra

### 3.1 BRD

| Ref | Mục / thành phần | Cấp | Trạng thái | Bằng chứng (nguồn + vị trí) | Nội dung đã có trong đầu vào | **Nội dung còn thiếu cho mục này** | Gap ID |
|---|---|---|---|---|---|---|---|
| BRD-01 | Kiểm soát tài liệu (tác giả, người review, người duyệt) | Detail | Missing | không có | n/a | Tác giả và ngày của S1. Tên và vai trò của người review và người duyệt BRD. | G-01 |
| BRD-02 | Tóm tắt điều hành | Derived | Partial | từ S1 §1–§2 | Đủ để tóm tắt vấn đề và hướng đi | Chưa có lợi ích đo được để nêu (bị chặn bởi BRD-04). Phát biểu vấn đề chưa được xác nhận (BRD-03). | G-02 |
| BRD-03 | Bối cảnh và phát biểu vấn đề | Core | Partial | S1 §1, §3 | Startup có shop Odoo, mở rộng sang giáo dục. Đội mỏng, chưa có kinh nghiệm đào tạo. Làm tay chậm và dễ sai. Vướng mắc về luật thi, thay đổi quy định và kỹ năng tiếng Anh. | **Bằng chứng hay số liệu** về điểm đau (đã thử làm khóa nào chưa, mất bao lâu, sai bao nhiêu). **Vì sao làm bây giờ** (nhu cầu, mục tiêu doanh thu). Xác nhận của sponsor. | G-02 |
| BRD-04 | Mục tiêu nghiệp vụ và thước đo thành công | Core | Partial | S1 §2 ("rút ngắn thời gian ra mắt một khóa học mới") | Một mục tiêu có hướng (rút ngắn thời gian ra mắt). Các mục tiêu ngầm định: giảm lỗi (S1 §1), nhiều loại khóa học (S1 §3), có người kiểm duyệt (S1 §4). | **Định nghĩa KPI** thời gian ra mắt (điểm bắt đầu và kết thúc). **Baseline** (thời gian làm tay hiện tại hoặc ước tính cho mỗi khóa). **Target và hạn.** Target về tỉ lệ lỗi. Số loại khóa học mong muốn. **Người chịu trách nhiệm** của từng mục tiêu. | G-03 |
| BRD-05 | Phạm vi: trong phạm vi | Core | Partial | S1 §2, §3, §4 | AI tóm tắt, sắp xếp bài, soạn câu hỏi và đáp án. Đưa lên Odoo eLearning/Survey. Người kiểm duyệt. Luật thi đặc thù. Loại khóa học: lái xe, tiếng Anh, kỹ năng ngắn hạn. | Xác nhận của sponsor. **Bán khóa học** (giá, thanh toán, ghi danh) trong hay ngoài phạm vi: S1 §1 "bán khóa học" và §2 "không xây dựng lại hệ thống bán hàng". **Khóa thí điểm.** **Phân giai đoạn.** | G-04 |
| BRD-06 | Phạm vi: ngoài phạm vi | Core | Partial | S1 §2 | Nêu rõ: không xây lại website và hệ thống bán hàng | Các kỹ năng tiếng Anh **Nói/Viết/Nghe** bị loại hay hoãn. S1 §3 nêu chúng là khoảng trống, còn §4 chỉ yêu cầu đánh giá. Xác nhận của sponsor. | G-04 |
| BRD-07 | Các bên liên quan | Core | Partial | S1 §1, §2, §4 | Các vai trò được nêu: startup (khách hàng), người làm nội dung, người/giáo viên kiểm duyệt, học viên, thành viên nhóm | **Sponsor / người ra quyết định** chưa được nêu tên. Người kiểm duyệt là nội bộ hay bên ngoài. Bộ phận bán hàng/shop và người quản trị Odoo không được nhắc đến. Mối quan tâm và mức ảnh hưởng chưa được nêu. | G-05 |
| BRD-08 | RACI / trách nhiệm | Detail | Missing | không có | n/a | Ai thực hiện và ai chịu trách nhiệm cuối cùng cho việc soạn nháp, kiểm duyệt, kiểm tra quy định, đưa lên Odoo và publish. Product owner của mảng khóa học. | G-05 |
| BRD-09 | Tóm tắt hiện trạng (as-is) | Core (thay đổi cách làm việc) | Partial | S1 §1 | Chưa có quy trình làm khóa học. S1 mô tả cách làm tay theo giả định (đọc → soạn bài → gõ câu hỏi lên Odoo). Shop Odoo đang chạy. | Đã có ai thực sự làm tay một khóa học chưa. Khối lượng (số khóa, số bài, số câu hỏi). Công cụ soạn nội dung hiện tại. | G-06 |
| BRD-10 | Tóm tắt tương lai (to-be) | Core | Partial | S1 §2, §4 | Luồng mức cao: đưa tài liệu vào → AI tóm tắt, sắp xếp và soạn câu hỏi → người kiểm duyệt → đưa lên Odoo qua file import hoặc công cụ | Thứ tự các bước và người thực hiện từng bước. Bước kiểm tra quy định nằm ở đâu. Điểm kết thúc quy trình (publish hay mở bán). | G-07 |
| BRD-11 | Yêu cầu nghiệp vụ | Core | Partial | S1 §2–§4 | Suy ra được các nhu cầu ở mức năng lực: soạn nháp, kiểm duyệt, đưa lên, chấm điểm đặc thù, kiểm tra quy định, nhiều loại khóa học, kỹ năng tiếng Anh | **Không có mức ưu tiên. Không có người chịu trách nhiệm** nào đã xác nhận các nhu cầu này. | G-08 |
| BRD-12 | Yêu cầu theo từng bên liên quan | Detail | Partial | S1 §3, §4 | Người kiểm duyệt: được xem nội dung AI trước học viên (§4). Học viên (tiếng Anh): thu âm để chấm phát âm, được chấm bài viết, nghe âm thanh (§3). Người làm nội dung: không phải gõ lại (§2). | Nhu cầu của học viên ngoài tiếng Anh (thiết bị, chứng chỉ, giải thích đáp án). Nhu cầu của bộ phận bán hàng/shop và người quản trị Odoo. Chưa nhóm nào tự xác nhận. | G-09 |
| BRD-13 | Quy tắc và chính sách nghiệp vụ | Detail | Partial | S1 §3, §4 | Luật điểm liệt (qua ví dụ thi lái xe). Luật thay đổi theo năm. Có người kiểm duyệt trước học viên. | **Văn bản quy định chính thức** (quy định sát hạch lái xe đang có hiệu lực). Giá trị chấm điểm đầy đủ (điểm đạt, số câu và số câu điểm liệt, thời gian). Tiêu chí đạt kiểm duyệt. | G-10 |
| BRD-14 | Nhu cầu dữ liệu và báo cáo | Detail | Missing | không có | n/a | Các báo cáo doanh nghiệp cần (tiến độ sản xuất, nội dung chờ duyệt, tỉ lệ đạt của học viên, doanh thu khóa học). Người sở hữu ngân hàng câu hỏi. | G-11 |
| BRD-15 | Kỳ vọng phi chức năng (mức nghiệp vụ) | Detail | Missing | không có | n/a | Quyền dùng tài liệu gốc. Bảo mật tài liệu đưa vào AI. Nghĩa vụ về dữ liệu cá nhân của học viên. Lưu vết phê duyệt. Ngôn ngữ khóa học. | G-12 |
| BRD-16 | Giả định | Detail | Partial | S1 §1, §2 (ngầm định) | Chỉ ngầm định: dùng được eLearning và Survey trên Odoo hiện có; có tài liệu gốc; bản nháp AI đủ tốt để kiểm duyệt | Các giả định được nêu rõ, mỗi giả định có người xác minh | G-14 |
| BRD-17 | Ràng buộc | Core | Partial | S1 §1–§3 | Đội nhỏ, chưa có kinh nghiệm đào tạo. Không xây lại website hay bán hàng. Odoo hiện có với eLearning + Survey. Odoo mặc định chấm theo %. Không thu âm, không chấm tự luận. Luật thay đổi theo năm. | **Ngân sách. Hạn chót.** Năng lực nhân sự. Edition và phiên bản Odoo. Kiểm chứng các giới hạn Odoo mà S1 nêu (S3 không xác nhận ở mức code). | G-13, G-14 |
| BRD-18 | Phụ thuộc | Detail | Partial | S1 §2, §4 | Nền tảng Odoo hiện có; một công cụ AI (Claude Code là một lựa chọn); người kiểm duyệt | Đã chọn công cụ AI nào, chi phí và giấy phép. eLearning/Survey đã cài chưa. Nguồn quy định cập nhật. | G-14 |
| BRD-19 | Rủi ro và giảm thiểu | Detail | Partial | S1 §3, §4 | Rủi ro ngầm định: AI làm sai ("tránh AI làm nhầm", §4), quy định lỗi thời, chấm điểm sai, khoảng trống tiếng Anh (§3). Có biện pháp ngầm định cho lỗi AI (người kiểm duyệt). | Khả năng xảy ra, mức ảnh hưởng và người phụ trách từng rủi ro. Quan điểm của sponsor về các rủi ro lớn nhất. | G-15 |
| BRD-20 | Chi phí / lợi ích hoặc business case | Detail (Core nếu chưa duyệt vốn; tình trạng chưa rõ) | Missing | không có | n/a | Ngân sách, ước tính chi phí (AI, thời gian kiểm duyệt, cấu hình Odoo), doanh thu hoặc thời gian tiết kiệm kỳ vọng. Tình trạng vốn. | G-13 |
| BRD-21 | Tiêu chí thành công / hiện thực hóa lợi ích | Detail | Missing | không có | n/a | Sponsor đánh giá thành công khi nào và bằng cách nào (ví dụ sau khóa thí điểm), và ai báo cáo | G-03 |
| BRD-22 | Thuật ngữ | Detail | Partial | S1 §2–§4 | Thuật ngữ được dùng nhất quán. "Điểm liệt" được giải thích qua ví dụ (§3). | Định nghĩa thống nhất cho "ra mắt khóa học", "kiểm duyệt" và tiêu chí đạt, và "khóa kỹ năng ngắn hạn" | G-16 |
| BRD-23 | Phê duyệt và ký duyệt | Core | **Missing** | không có | n/a | **Ai ký duyệt** BRD và quy trình ký duyệt | G-01 |

**Tổng kết:** 23 mục · 0 Covered · 16 Partial · 7 Missing · 0 Conflicting · 0 N/A · Sẵn sàng **34.8%** · Mục Core bị thiếu: **BRD-23**

### 3.2 BPMN (as-is / to-be)

Quy trình là "sản xuất và phát hành một khóa học mới":
- **As-is** chỉ là cách làm tay theo giả định (chưa có quy trình thật).
- **To-be** là luồng người làm nội dung + AI + người kiểm duyệt + Odoo.

| Ref | Thành phần | Cấp | Trạng thái | Bằng chứng | Nội dung đã có trong đầu vào | **Nội dung còn thiếu** | Gap ID |
|---|---|---|---|---|---|---|---|
| BP-01 | Tên, mục đích và ranh giới quy trình | Core | Partial | S1 §2 | Bắt đầu từ "đưa tài liệu vào", kết thúc khi nội dung có trên Odoo | Điểm kết thúc: publish, mở bán, hay có học viên đầu tiên? Việc bán hay ghi danh có thuộc quy trình không? | G-07 |
| BP-02 | Sự kiện khởi đầu / trigger | Core | Partial | S1 §2 (ngầm định) | Người làm nội dung có tài liệu gốc | Ai quyết định mở khóa mới. Trigger cập nhật khóa học khi quy định thay đổi. | G-07 |
| BP-03 | Người tham gia: pool và lane | Core | Partial | S1 §2, §4 | Người làm nội dung, AI, người/giáo viên kiểm duyệt, Odoo (eLearning/Survey), học viên | Ai đưa lên Odoo. Người kiểm duyệt nội bộ hay bên ngoài. Người phê duyệt publish cuối cùng. | G-05 |
| BP-04 | Các bước theo thứ tự, kèm người thực hiện | Core | Partial | S1 §2–§4 | Đưa tài liệu → tóm tắt → sắp xếp bài → soạn câu hỏi và đáp án → kiểm duyệt → đưa lên (file import hoặc công cụ) | Vị trí và người thực hiện bước kiểm tra quy định. Bước cấu hình luật chấm điểm. Người thực hiện chưa được xác nhận. | G-07 |
| BP-05 | Gateway: điểm quyết định và điều kiện | Core | Partial | S1 §3, §4 | Kiểm duyệt đạt hay không đạt (ngầm định). Rẽ nhánh theo loại khóa (thi chuẩn hóa / ngoại ngữ / kỹ năng). | Tiêu chí đạt. Duyệt từng mục hay cả khóa. Điều kiện rẽ nhánh cụ thể. | G-17 |
| BP-06 | Ngoại lệ, vòng lặp, leo thang | Core (to-be) | **Missing** | không có | n/a | Vòng lặp từ chối (AI soạn lại hay người sửa tay; tối đa mấy vòng). Quy định thay đổi sau khi publish. Người kiểm duyệt vắng hoặc quá tải. Bản nháp AI không dùng được. | G-17 |
| BP-07 | Sự kiện kết thúc / kết quả | Core | Partial | S1 §2, §4 | Thành công: khóa học có cho học viên | Các kết quả bị hủy, bị từ chối, và bị gỡ do quy định thay đổi | G-17 |
| BP-08 | Dữ liệu và tài liệu | Detail | Partial | S1 §2 | Tài liệu gốc, bản tóm tắt, dàn bài, danh sách câu hỏi và đáp án, file import | Định dạng tài liệu gốc. Bộ tài liệu mẫu. | G-18 |
| BP-09 | Hệ thống ở từng bước | Detail | Partial | S1 §2; S3 dòng eLearning và Surveys | Odoo eLearning, Odoo Survey, một công cụ AI, "file import hoặc công cụ hỗ trợ như Claude Code" | Bước nào làm tay, bước nào có hệ thống. Công cụ AI được chọn. | G-18 |
| BP-10 | Luồng thông điệp với bên ngoài | Detail | Partial | S1 §3 | Bên ngoài: cơ quan ban hành quy định (ngầm định), học viên | Cách nhận thông tin thay đổi quy định. Có chuyên gia bên ngoài tham gia kiểm duyệt không. | G-10 |
| BP-11 | Thời gian, khối lượng, SLA | Core (mục tiêu là thời gian chu trình) | **Missing** | không có | n/a | Thời gian từng bước (ước tính làm tay và mục tiêu). Thời gian chờ kiểm duyệt. Số khóa mỗi tháng. Số câu hỏi mỗi khóa. | G-03 |
| BP-12 | As-is so với to-be và điểm đau theo bước | Core (cần cả hai sơ đồ) | Partial | S1 §1, §3 | Điểm đau: chậm, dễ sai, đội chưa có kinh nghiệm, chấm điểm, quy định và giới hạn tiếng Anh | As-is chỉ là giả định. Điểm đau chưa gắn với từng bước. Cần quyết định có cần sơ đồ as-is hay không. | G-06 |
| BP-13 | Quy trình con và mức chi tiết | Detail | Partial | S1 §3 | Các quy trình con tiềm năng: thiết lập bài thi có câu điểm liệt, kiểm tra quy định, nội dung bài nghe | Nội dung của chúng. "Cập nhật khóa học khi luật đổi" có tách thành quy trình riêng không. | G-10 |

**Tổng kết:** 13 mục · 0 Covered · 11 Partial · 2 Missing · 0 Conflicting · 0 N/A · Sẵn sàng **42.3%** · Mục Core bị thiếu: **BP-06, BP-11**

## 4. Kiểm tra chéo theo miền thông tin (A, B, C, D, L, J (mức cao))

C = Covered · P = Partial · M = Missing · X = Conflicting · N/A = không áp dụng.

| Miền | C / P / M / X / N/A | Hạng mục chưa được nêu ở mục 3 |
|---|---|---|
| A. Bối cảnh và chiến lược | P | A1 P · A2 P · **A3 M** (không có KPI hay baseline) · **A4 M** · A5 P · A6 P · A7 P (ngầm định) · A8 P · A9 P |
| B. Các bên liên quan | P/M | **B2 M:** sponsor và người ký duyệt. **B3 M:** số người làm nội dung và người kiểm duyệt; chân dung học viên (tuổi, thiết bị, mục tiêu). **B5 M:** thời gian của chuyên gia nội dung (giáo viên lái xe, giáo viên tiếng Anh). |
| C. Hiện trạng | P | **C4 M:** khối lượng. **C5 M:** chưa có tài liệu gốc mẫu. C2 P: có shop Odoo, nhưng chưa biết edition, phiên bản và các ứng dụng đã cài. |
| D. Tương lai | P | **D4 M:** chưa có kỳ vọng về phân giai đoạn hay đợt phát hành. |
| L. Quản trị | M | **L1 M:** quy trình phê duyệt. **L2 M:** kiểm soát thay đổi (mức Medium theo trọng số giai đoạn). **L3 M:** chưa có phương pháp ưu tiên. L4 P: thuật ngữ được dùng nhưng chưa định nghĩa. |
| J. Chuyển giao (mức cao) | M (Medium) | J2: đào tạo người làm nội dung và người kiểm duyệt. J3: thí điểm và triển khai. J4: hỗ trợ học viên và cập nhật nội dung. J1: N/A (không có dữ liệu khóa học cũ cần chuyển). |

**Kiểm tra artifact RUP Inception:**

| Artifact | Tình trạng |
|---|---|
| Vision | Có một phần (S1 §1–§2) |
| Stakeholder Requests | Có một phần (S1 §3–§4, chưa xác nhận) |
| Business Case | Chưa có |
| Glossary | Chưa có |
| Risk List | Chưa có (rủi ro chỉ ngầm định) |
| Use-case model survey | Chưa có (chưa đến giai đoạn này) |

→ **Rất sớm trong giai đoạn Inception.**

## 5. Vấn đề chất lượng của đầu vào

### 5.1 Mâu thuẫn
Không có mâu thuẫn trực tiếp. Có một **điểm dễ hiểu nhầm** cần quyết định:
- S1 §1 muốn "bán khóa học trực tuyến".
- S1 §2 loại trừ việc "xây dựng lại… hệ thống bán hàng".

Cách hiểu hợp lý là dùng lại hệ thống bán hàng hiện có. Việc *cấu hình* bán khóa học có thuộc phạm vi hay không thì chưa quyết định. Người giải quyết: sponsor (G-04).

### 5.2 Mơ hồ và thuật ngữ chưa định nghĩa
- **"Ra mắt khóa học"** (S1 §2) là nền của mục tiêu duy nhất, nhưng không có điểm bắt đầu và kết thúc (G-03).
- **"Người/giáo viên"** (S1 §4): một người hay một nhóm, nội bộ hay bên ngoài (G-05).
- **"Kiểm tra kỹ"** (S1 §3): ai kiểm tra, dựa trên văn bản nào, bao lâu một lần (G-10).
- **"Nhiều loại khóa học"** (S1 §3): không có danh sách hay số lượng mục tiêu (G-03, G-04).
- **"Khóa kỹ năng ngắn hạn"**: chưa được mô tả (G-16).

### 5.3 Giả định cần xác minh
- eLearning và Survey dùng được trên Odoo hiện có (G-14).
- Các giới hạn Odoo trong S1 §3 là phát biểu cần kiểm chứng trên hệ thống thật: chỉ chấm theo %, không thu âm, không chấm tự luận, chèn âm thanh bất tiện. S3 ở mức danh mục và không xác nhận chúng (G-14).
- Tài liệu gốc có ở dạng số, và công ty được phép dùng chúng (G-12, G-18).

### 5.4 Nhảy sang giải pháp (solution-jumping)
- S1 §2 nêu cách đưa lên hệ thống trước khi thống nhất nhu cầu: "qua file import hoặc công cụ hỗ trợ như Claude Code". Ghi nhận đây là một lựa chọn, không phải yêu cầu.
- S1 chọn sẵn nền tảng **eLearning + Survey** trên Odoo hiện có. Đây là ràng buộc hợp lý, nhưng phải được **sponsor xác nhận là ràng buộc** (G-08).
- Lưu ý S1 §4 yêu cầu một bộ tài liệu 3 phần (bức tranh tổng thể, quy trình, đánh giá mức phù hợp). Đây là **sản phẩm của công việc phân tích**, không phải yêu cầu nghiệp vụ. BRD nên tách riêng chúng (G-08).

### 5.5 Thiếu tiếng nói của các bên
- **Sponsor:** chưa có quyết định nào được ghi nhận.
- **Chuyên gia nội dung / người kiểm duyệt:** lái xe, tiếng Anh.
- **Học viên.**
- **Bộ phận bán hàng / vận hành shop.**
- **Người quản trị Odoo.**
- **Tài chính:** ngân sách.
- **Pháp lý:** bản quyền tài liệu gốc.

### 5.6 Nguồn cũ hoặc thiếu thẩm quyền
- S1 không có ngày, không có tác giả, và tự ghi "chưa xử lý". Mọi nội dung của S1 cao nhất chỉ là bằng chứng mức Partial.
- S2 và S3 là thông tin nền về nền tảng do BA viết. Chúng không phải nguồn của dự án.

## 6. Danh sách khoảng trống và kế hoạch khơi gợi

| Gap ID | Nội dung còn thiếu | Mục checklist | Chặn sản phẩm | Câu hỏi | Hỏi ai (vai trò) | Kỹ thuật | Ưu tiên |
|---|---|---|---|---|---|---|---|
| G-01 | Sponsor, người duyệt, quy trình ký duyệt. Tác giả và ngày của S1, và xác nhận nội dung của nó. | BRD-01, BRD-23 | BRD | 1) Ai viết ghi chú ý tưởng, và anh/chị có xác nhận đây là điểm xuất phát của dự án không? 2) Ai ra quyết định cuối cùng cho dự án? 3) Ai review và ai ký duyệt BRD, qua mấy vòng góp ý? | Chủ startup | Phỏng vấn sponsor | **Critical** |
| G-02 | Bằng chứng về vấn đề; vì sao làm bây giờ | BRD-02, BRD-03 | BRD | 1) Công ty đã thử làm tay khóa học nào chưa? Mất bao lâu, gặp lỗi gì? 2) Vì sao mở mảng giáo dục lúc này (nhu cầu khách hàng, đối thủ, mục tiêu doanh thu)? | Chủ startup | Phỏng vấn sponsor | High |
| G-03 | Định nghĩa KPI, baseline, target và hạn; thời gian từng bước; tiêu chí thành công | BRD-04, BRD-21, BP-11 | BRD, BPMN | 1) "Ra mắt" tính từ lúc nhận tài liệu đến lúc publish, hay đến lúc có học viên đầu tiên hoặc bán được khóa đầu tiên? 2) Làm tay một khóa mất bao nhiêu ngày làm việc? Mục tiêu là bao nhiêu, đến khi nào? 3) Mức lỗi nội dung chấp nhận được là bao nhiêu? 4) Bao nhiêu khóa hoặc loại khóa, đến khi nào? 5) Sau khóa đầu tiên, dựa vào đâu để quyết định mở rộng? | Chủ startup | Phỏng vấn sponsor | **Critical** |
| G-04 | Xác nhận phạm vi: bán khóa học, khóa thí điểm, phân giai đoạn, kỹ năng tiếng Anh | BRD-05, BRD-06 | BRD, BPMN | 1) Cấu hình bán khóa học (giá, thanh toán, ghi danh) trên shop hiện có có thuộc dự án này không? 2) Khóa nào làm trước (lái xe hạng nào, hay tiếng Anh)? 3) Nghe, Nói, Viết có trong đợt 1, hay chỉ đánh giá hướng phát triển? | Chủ startup | Phỏng vấn sponsor | **Critical** |
| G-05 | Tên các bên liên quan, người kiểm duyệt, RACI, người đưa lên Odoo | BRD-07, BRD-08, BP-03 | BRD, BPMN | 1) Ai làm nội dung và ai kiểm duyệt (nội bộ hay chuyên gia thuê ngoài), mỗi tuần dành được bao nhiêu giờ? 2) Ai đưa nội dung lên Odoo? 3) Ai chịu trách nhiệm cuối cùng về chất lượng một khóa học? | Chủ startup | Phỏng vấn sponsor, sau đó workshop RACI | High |
| G-06 | As-is thật (nếu có) và khối lượng | BRD-09, BP-12 | BRD, BPMN | 1) Hiện có ai soạn nội dung đào tạo không, bằng công cụ gì? 2) Mỗi khóa có bao nhiêu bài và bao nhiêu câu hỏi? 3) Có cần sơ đồ as-is không, hay chỉ cần to-be? | Người làm nội dung, Chủ startup | Phỏng vấn, phân tích tài liệu | Medium |
| G-07 | To-be: trigger, ranh giới, các bước và người thực hiện | BRD-10, BP-01, BP-02, BP-04 | BRD, BPMN | 1) Ai quyết định mở khóa mới? 2) Quy trình kết thúc ở publish hay ở mở bán? 3) Kiểm tra quy định trước hay sau khi AI soạn nháp, và ai làm? | Chủ startup, người làm nội dung, người kiểm duyệt | Workshop quy trình to-be | High |
| G-08 | Nhu cầu nghiệp vụ được xác nhận, mức ưu tiên và người chịu trách nhiệm; ràng buộc nền tảng; tách sản phẩm phân tích khỏi BR | BRD-11 | BRD | 1) Năng lực nào là bắt buộc cho khóa đầu tiên? 2) "Odoo hiện có với eLearning + Survey" có phải ràng buộc cứng không? 3) Ai chịu trách nhiệm từng nhu cầu? | Chủ startup | Phỏng vấn sponsor | High |
| G-09 | Nhu cầu của từng nhóm bên liên quan | BRD-12 | BRD | 1) Học viên cần gì (học trên điện thoại, chứng chỉ, giải thích đáp án)? 2) Người kiểm duyệt cần gì để duyệt nhanh? 3) Bộ phận bán hàng cần gì? | Học viên tiềm năng (khách hàng hiện có của shop), người kiểm duyệt, bán hàng | Khảo sát, phỏng vấn | Medium |
| G-10 | Quy định chính thức, luật chấm điểm đầy đủ, theo dõi thay đổi, quy trình con cập nhật khóa học | BRD-13, BP-10, BP-13 | BRD, BPMN | 1) Văn bản quy định nào đang có hiệu lực cho phần thi lý thuyết của từng hạng bằng, và có văn bản thay thế sắp áp dụng không? 2) Mỗi bài thi: số câu, số câu điểm liệt, điểm đạt, thời gian? 3) Ai theo dõi thay đổi, và khóa đang chạy được cập nhật thế nào? 4) Khóa tiếng Anh và khóa kỹ năng có luật đạt riêng không? | Người kiểm duyệt / chuyên gia lái xe, Chủ startup | Phân tích tài liệu, sau đó bảng quyết định chấm điểm | High |
| G-11 | Nhu cầu báo cáo và quyền sở hữu dữ liệu | BRD-14 | BRD | 1) Ban quản lý muốn theo dõi gì: số khóa đang soạn, nội dung chờ duyệt, tỉ lệ đạt, doanh thu? 2) Ai sở hữu ngân hàng câu hỏi? | Chủ startup | Phỏng vấn | Medium |
| G-12 | Kỳ vọng phi chức năng mức nghiệp vụ: quyền sử dụng, bảo mật, dữ liệu học viên, lưu vết phê duyệt, ngôn ngữ | BRD-15 | BRD | 1) Tài liệu gốc lấy từ đâu, có được dùng trong khóa thu phí không? 2) Có tài liệu nào không được đưa vào công cụ AI không? 3) Quy định dữ liệu cá nhân nào áp dụng cho dữ liệu học viên? 4) Có cần lưu ai đã duyệt nội dung nào không? 5) Khóa học dạy bằng ngôn ngữ nào? | Chủ startup (tư vấn pháp lý nếu có) | Phỏng vấn, checklist NFR | Medium |
| G-13 | Ngân sách, hạn chót, vốn, chi phí/lợi ích | BRD-17, BRD-20 | BRD | 1) Ngân sách cho dự án và cho chi phí AI hằng tháng là bao nhiêu? 2) Hạn chót cho bộ tài liệu và cho khóa đầu tiên? 3) Đã duyệt vốn chưa? 4) Doanh thu hoặc khoản tiết kiệm kỳ vọng? | Chủ startup | Phỏng vấn sponsor | High |
| G-14 | Giả định và phụ thuộc được nêu rõ: edition, phiên bản và ứng dụng Odoo; các giới hạn ở S1 §3; công cụ AI | BRD-16, BRD-17, BRD-18 | BRD | 1) Shop chạy Odoo edition và phiên bản nào, ai quản trị? 2) eLearning và Survey đã cài chưa? 3) Có thể xác nhận các giới hạn ở S1 §3 trên hệ thống thật không? 4) Dùng công cụ AI nào, chi phí bao nhiêu? | Người quản trị Odoo, Chủ startup | Phỏng vấn, kiểm tra hệ thống | Medium |
| G-15 | Khả năng xảy ra, mức ảnh hưởng và người phụ trách rủi ro | BRD-19 | BRD | Theo sponsor, ba rủi ro lớn nhất là gì, và ai theo dõi từng rủi ro? | Chủ startup | Phỏng vấn | Low |
| G-16 | Thuật ngữ được thống nhất | BRD-22 | BRD | Định nghĩa "ra mắt", "đạt kiểm duyệt" và "khóa kỹ năng ngắn hạn" (kèm ví dụ) | Chủ startup, người kiểm duyệt | Rà soát thuật ngữ | Low |
| G-17 | Tiêu chí kiểm duyệt, vòng lặp từ chối, sự kiện kết thúc, quy định thay đổi sau khi publish | BP-05, BP-06, BP-07 (và BRD-13) | BPMN, BRD | 1) Nội dung "đạt" khi nào: đúng tài liệu gốc, đúng quy định, không lỗi? 2) Bị từ chối thì AI soạn lại hay người sửa tay, và sau mấy vòng thì bỏ? 3) Khi quy định đổi sau khi publish, khóa học bị gỡ hay được sửa? 4) Ai thay khi người kiểm duyệt vắng? | Người kiểm duyệt, Chủ startup | Workshop kịch bản ("chuyện gì xảy ra nếu…") | High |
| G-18 | Định dạng và mẫu tài liệu gốc; hệ thống ở từng bước | BP-08, BP-09 | BPMN (chi tiết cho SRS) | 1) Tài liệu gốc ở định dạng nào? 2) Có thể gửi bộ tài liệu mẫu cho khóa đầu tiên không? | Người làm nội dung | Phân tích tài liệu | Medium |

**Thang ưu tiên:**

| Mức | Ý nghĩa |
|---|---|
| Critical | Chặn việc bắt đầu sản phẩm tiếp theo |
| High | Chặn một sản phẩm đích |
| Medium | Cần có trước khi ký duyệt |
| Low | Có thì tốt |

### Câu hỏi theo từng bên liên quan

**Chủ startup (sponsor dự kiến):** một buổi phỏng vấn 60–90 phút.
1. Xác nhận ghi chú ý tưởng. Ai quyết định, ai review, ai ký duyệt? (G-01)
2. Bằng chứng về vấn đề; vì sao làm bây giờ? (G-02)
3. Định nghĩa "ra mắt". Baseline, target và hạn; mức lỗi chấp nhận được; số loại khóa học; tiêu chí quyết định sau khóa thí điểm. (G-03)
4. Bán khóa học trong hay ngoài phạm vi? Khóa thí điểm? Kỹ năng tiếng Anh theo từng đợt? (G-04)
5. Ai làm nội dung, ai kiểm duyệt, ai đưa lên Odoo? (G-05)
6. Năng lực bắt buộc. eLearning + Survey có phải ràng buộc cứng không? Ai chịu trách nhiệm từng nhu cầu? (G-08)
7. Ngân sách, hạn chót, vốn, lợi ích kỳ vọng. (G-13)
8. Báo cáo cần có. Quyền sử dụng, bảo mật, dữ liệu học viên, ngôn ngữ. (G-11, G-12)
9. Các rủi ro lớn nhất. (G-15)

**Người kiểm duyệt / chuyên gia nội dung (lái xe, tiếng Anh):**
1. Quy định đang có hiệu lực và các thay đổi sắp tới. (G-10)
2. Luật chấm điểm đầy đủ cho từng bài thi. (G-10)
3. Tiêu chí đạt, vòng lặp từ chối, xử lý khi quy định đổi sau khi publish. (G-17)
4. Cần gì để duyệt nhanh. (G-09)

**Người làm nội dung:**
1. Công việc soạn nội dung và công cụ hiện tại; khối lượng. (G-06)
2. Định dạng tài liệu gốc và bộ tài liệu mẫu. (G-18)

**Người quản trị Odoo:**
1. Edition, phiên bản, ứng dụng đã cài; kiểm chứng các giới hạn ở S1 §3. (G-14)

**Học viên tiềm năng (khách hàng hiện có của shop):**
1. Muốn học gì, học ở đâu, học bằng cách nào; có cần chứng chỉ không. (G-09)

### Tài liệu cần xin

| Tài liệu | Xin từ ai | Đóng khoảng trống |
|---|---|---|
| Bản ghi chú ý tưởng đã được xác nhận (có ngày, có tác giả), hoặc nhật ký quyết định của sponsor | Chủ startup | G-01, G-08 |
| Quy định thi lý thuyết lái xe đang có hiệu lực, và văn bản thay thế sắp áp dụng (nếu có) | Người kiểm duyệt / chuyên gia lái xe | G-10, G-17 |
| Tài liệu gốc mẫu cho khóa thí điểm, kèm thông tin quyền sử dụng | Người làm nội dung, Chủ startup | G-12, G-18 |
| Ngân sách và kế hoạch / lộ trình mảng giáo dục | Chủ startup | G-03, G-13 |
| Danh sách khóa học dự kiến (loại, thứ tự, thời điểm) | Chủ startup | G-03, G-04 |
| Thông tin hệ thống Odoo (edition, phiên bản, ứng dụng đã cài) | Người quản trị Odoo | G-14 |
| Dữ liệu khách hàng hoặc khảo sát nhu cầu học (nếu có) | Chủ startup, bán hàng | G-02, G-09 |

## 7. Thuật ngữ (nháp)

| Thuật ngữ | Nghĩa theo nguồn (trích dẫn) | Tình trạng: đã định nghĩa / chưa định nghĩa / mâu thuẫn |
|---|---|---|
| Điểm liệt | "sai 1 câu điểm liệt là rớt luôn dù các câu khác đúng hết" (S1 §3) | Định nghĩa qua ví dụ; cần văn bản quy định (G-10) |
| Khóa trắc nghiệm / ôn thi chuẩn hóa | Ví dụ: thi sát hạch lái xe (S1 §3) | Định nghĩa qua ví dụ |
| Khóa kỹ năng ngắn hạn | Chỉ được nhắc tên (S1 §3) | **Chưa định nghĩa** (G-16) |
| Ra mắt khóa học | "rút ngắn thời gian ra mắt một khóa học mới" (S1 §2) | **Chưa định nghĩa**; là nền của mục tiêu (G-03) |
| Người làm nội dung | Người đưa tài liệu vào cho AI (S1 §2) | Định nghĩa qua ngữ cảnh |
| Người/giáo viên (kiểm duyệt) | Người "xem lại nội dung AI tạo ra" trước khi học viên học (S1 §4) | Định nghĩa một phần (G-05) |
| eLearning / Survey | Hai tính năng Odoo sẽ tận dụng (S1 §1). Mô tả ở S3. | Đã định nghĩa |
| File import / Claude Code | Các cách có thể dùng để đưa nội dung lên (S1 §2) | Thuật ngữ giải pháp; để cho giai đoạn sau |
| Nghe / Nói / Viết | Các kỹ năng tiếng Anh Odoo mặc định chưa hỗ trợ tốt (S1 §3) | Đã định nghĩa |

## 8. Bước tiếp theo đề xuất

1. **Phỏng vấn sponsor** với các câu hỏi ở §6. Buổi này đóng G-01 đến G-05, G-08, G-11 đến G-13 và G-15. Ghi lại từng quyết định kèm tên người quyết định.
2. **Xin tài liệu** theo bảng trên, trước hết là quy định thi lái xe và bộ tài liệu gốc mẫu cho khóa thí điểm.
3. **Buổi làm việc với người kiểm duyệt / chuyên gia lái xe:** dựng bảng quyết định chấm điểm và tiêu chí kiểm duyệt (G-10, G-17).
4. **Song song:** phác thảo BPMN to-be dạng giả thuyết từ S1 §2, rồi dùng nó trong workshop quy trình để đóng G-07 và G-17, và thu thập thời gian từng bước (G-03 / BP-11).
5. **Đưa tài liệu mới vào `Input Documents/`** và chạy lại bài đánh giá này. Cổng BRD (≥ 70% và không thiếu mục Core nào) cần ít nhất:
   - có BRD-23;
   - mục tiêu có baseline, được sponsor xác nhận;
   - phạm vi đã được xác nhận;
   - ngân sách và hạn chót.

   Khi có xác nhận của sponsor, nhiều mục cũng sẽ chuyển từ Partial lên Covered.
