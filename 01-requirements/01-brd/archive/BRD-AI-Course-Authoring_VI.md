# Tài liệu Yêu cầu Nghiệp vụ – Soạn khóa học có AI hỗ trợ trên Odoo

> *Bản tiếng Việt của `BRD-AI-Course-Authoring.md` (v0.1). Nếu hai bản có chỗ khác nhau, bản tiếng Anh là bản gốc. Phiên bản này đã được thay thế bởi v0.2 (`BRD-AI-Course-Authoring-v0.2_VI.md`).*

## Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Trạng thái | Tóm tắt thay đổi |
| ------- | ---- | ------ | ------ | -------------- |
| 0.1 | 2026-12-20 | BA Team | Bản nháp | Bản nháp đầu tiên, viết từ ghi chú ý tưởng ban đầu (`context.md`). |

## 1. Tóm tắt điều hành

Một startup nhỏ đang vận hành shop online trên Odoo. Công ty muốn bán khóa học trực tuyến trên cùng nền tảng, dùng hai ứng dụng eLearning và Survey của Odoo. Đội ngũ còn mỏng và chưa có kinh nghiệm đào tạo. Làm tay từng khóa học (đọc tài liệu gốc, soạn bài giảng, gõ lại từng câu hỏi và đáp án) thì chậm và dễ sai. Dự án này dùng AI để soạn nháp bài học và ngân hàng câu hỏi từ tài liệu gốc. Giáo viên kiểm duyệt bản nháp trước khi đưa lên Odoo. Giá trị kỳ vọng là rút ngắn thời gian ra mắt mỗi khóa học mới, giảm lỗi nội dung, và hiểu rõ Odoo làm được gì và chưa làm được gì với từng loại khóa học.

## 2. Bối cảnh nghiệp vụ và phát biểu vấn đề

### 2.1 Bối cảnh

- Công ty là một startup nhỏ. Công ty đang vận hành shop online trên Odoo, đã có website, khách hàng và quy trình bán hàng.
- Công ty muốn mở rộng sang giáo dục: đào tạo và bán khóa học trực tuyến trên nền tảng Odoo sẵn có.
- Công ty dự định dùng hai ứng dụng của Odoo: **eLearning** (khóa học và bài học) và **Survey** (quiz và bài kiểm tra).
- Công ty muốn có nhiều loại khóa học, ví dụ ôn thi sát hạch lái xe, tiếng Anh và các khóa kỹ năng ngắn hạn.

### 2.2 Quy trình hiện tại (As-Is) và điểm đau

Hiện chưa có quy trình làm khóa học. Nếu không có dự án này, mỗi khóa học sẽ được làm tay:

1. Đọc tài liệu gốc.
2. Soạn bài học.
3. Gõ từng câu hỏi và đáp án lên Odoo.

Điểm đau:

| # | Điểm đau | Nguồn |
| - | ---------- | ------ |
| P1 | Làm tay khóa học tốn rất nhiều thời gian. | context.md §1 |
| P2 | Gõ lại nội dung bằng tay dễ sinh lỗi. | context.md §1 |
| P3 | Đội ngũ nhỏ và chưa có kinh nghiệm đào tạo. | context.md §1 |
| P4 | Các kỳ thi chuẩn hóa (như thi sát hạch lái xe) có luật chấm điểm đặc thù. Ví dụ: sai 1 câu điểm liệt là trượt, dù các câu khác đúng hết. Odoo mặc định chỉ chấm theo %. | context.md §3 |
| P5 | Quy định của các môn theo luật (như luật giao thông) có thể thay đổi theo năm, nên nội dung có thể lỗi thời. | context.md §3 |
| P6 | Tiếng Anh cần cả Nghe, Nói, Viết. Odoo mặc định không thu âm giọng nói của học viên để chấm phát âm, không tự chấm bài tự luận, và chèn âm thanh còn bất tiện. | context.md §3 |

### 2.3 Phát biểu vấn đề

Startup không thể ra mắt khóa học mới nhanh và đáng tin cậy, vì làm tay trên Odoo tốn nhiều thời gian, dễ sai và cần kinh nghiệm đào tạo mà đội chưa có. Công ty cũng chưa biết Odoo hỗ trợ được tới đâu với các loại khóa học khác nhau, như bài thi có luật chấm điểm đặc thù hay đủ bốn kỹ năng tiếng Anh.

## 3. Mục tiêu nghiệp vụ

| ID | Mục tiêu | Thước đo | Target | Người chịu trách nhiệm |
| -- | --------- | ------- | ------ | ----- |
| BO-01 | Rút ngắn thời gian ra mắt một khóa học mới. | Thời gian từ khi nhận tài liệu gốc đến khi publish khóa học. | TBD (chưa có baseline và target, xem Q-01) | TBD |
| BO-02 | Giảm lỗi trong nội dung khóa học. | Số lỗi nội dung phát hiện sau khi publish khóa học. | TBD (xem Q-04) | TBD |
| BO-03 | Hỗ trợ nhiều loại khóa học trên cùng nền tảng. | Số loại khóa học đã ra mắt (ví dụ lái xe, tiếng Anh, kỹ năng ngắn hạn). | TBD (xem Q-11) | TBD |
| BO-04 | Bảo đảm có người kiểm tra mọi nội dung AI tạo ra trước khi học viên dùng. | Tỉ lệ nội dung đã publish được người kiểm duyệt phê duyệt. | 100% (đầu vào yêu cầu kiểm duyệt trước khi học viên học) | TBD |
| BO-05 | Giúp mọi thành viên trong nhóm hiểu dự án như nhau. | Ba tài liệu ở context.md §4 được hoàn thành và được nhóm rà soát: bức tranh tổng thể, quy trình, và đánh giá mức phù hợp. | Ngày TBD (xem Q-10) | TBD |

## 4. Phạm vi

### 4.1 Trong phạm vi

- Dùng AI để tóm tắt tài liệu gốc, sắp xếp thành bài học, và soạn nháp câu hỏi kèm đáp án.
- Một bước kiểm duyệt và phê duyệt, do người hoặc giáo viên thực hiện, trước khi nội dung đến tay học viên.
- Đưa nội dung đã duyệt lên nền tảng Odoo hiện có qua eLearning và Survey.
- Xử lý luật thi đặc thù theo từng khóa, như câu điểm liệt trong thi lái xe.
- Kiểm tra nội dung theo quy định đang có hiệu lực.
- Nhiều loại khóa học: ôn thi chuẩn hóa (như thi lái xe), tiếng Anh và khóa kỹ năng ngắn hạn.
- Đánh giá Odoo hỗ trợ được tới đâu với từng loại khóa học, kèm gợi ý hướng phát triển.
- Một bộ tài liệu: bức tranh tổng thể, quy trình phối hợp (người làm nội dung, AI và Odoo), và bản đánh giá mức phù hợp.

### 4.2 Ngoài phạm vi

- Xây dựng lại website.
- Xây dựng lại hệ thống bán hàng.
- Đánh giá kỹ năng Nói tiếng Anh (thu âm, chấm phát âm) và tự động chấm bài viết tự luận trong giai đoạn này. Các phần này chỉ được phân tích như hướng phát triển tương lai (xem BR-012, BR-013 và Q-07).

## 5. Các bên liên quan

| Bên liên quan / vai trò | Mối quan tâm | Ảnh hưởng (H/M/L) | Mức tham gia |
| ------------------ | -------- | ----------------- | ----------- |
| Chủ startup / ban lãnh đạo | Doanh thu mới từ khóa học; ra mắt nhanh với đội nhỏ. | H | Sponsor; duyệt phạm vi và mức ưu tiên. |
| Người làm nội dung | Bớt việc tay; sản xuất khóa học nhanh. | M | Đưa tài liệu gốc cho AI, chuẩn bị bản nháp, đưa nội dung lên Odoo. |
| Giáo viên / người kiểm duyệt | Nội dung chính xác, đáng tin cậy. | M | Kiểm duyệt và phê duyệt nội dung AI trước khi publish. |
| Học viên | Khóa học chính xác; kết quả thi công bằng, đúng. | M | Học khóa học, làm quiz và bài thi. |
| Thành viên nhóm (tất cả) | Hiểu rõ bài toán và quy trình. | L | Đọc và dùng bộ tài liệu. |
| BA Team | Yêu cầu rõ ràng, được thống nhất. | M | Viết và duy trì BRD này cùng các tài liệu liên quan. |

## 6. Yêu cầu nghiệp vụ

Mức ưu tiên là đề xuất của BA dựa trên đầu vào. Sponsor cần xác nhận (xem Q-12).

| ID | Yêu cầu | Ưu tiên (MoSCoW) | Mục tiêu liên kết | Nguồn |
| -- | ----------- | ----------------- | ---------------- | ------ |
| BR-001 | Doanh nghiệp cần chuyển tài liệu gốc thành bản nháp dàn bài khóa học, với các bài học theo thứ tự hợp lý, để người làm nội dung không phải tự dựng cấu trúc từng khóa. | Must | BO-01 | context.md §2 |
| BR-002 | Doanh nghiệp cần tóm tắt tài liệu gốc thành bản nháp nội dung bài học để người làm nội dung tiết kiệm thời gian soạn bài. | Must | BO-01 | context.md §2 |
| BR-003 | Doanh nghiệp cần soạn nháp danh sách câu hỏi kèm đáp án đúng từ tài liệu gốc để không ai phải tự soạn và gõ từng câu. | Must | BO-01, BO-02 | context.md §2 |
| BR-004 | Doanh nghiệp cần đưa bài học và câu hỏi đã duyệt lên eLearning và Survey của Odoo hiện có mà không phải gõ lại, để khóa học ra mắt nhanh hơn và ít lỗi gõ hơn. | Must | BO-01, BO-02 | context.md §2 |
| BR-005 | Doanh nghiệp cần một người hoặc giáo viên kiểm duyệt và phê duyệt mọi nội dung AI trước khi học viên truy cập, để lỗi của AI không đến tay học viên. | Must | BO-02, BO-04 | context.md §4 |
| BR-006 | Doanh nghiệp cần người kiểm duyệt sửa hoặc loại được nội dung AI trong lúc kiểm duyệt, để chỉ nội dung chính xác được publish. | Must | BO-02, BO-04 | context.md §4 |
| BR-007 | Doanh nghiệp cần áp dụng luật chấm điểm riêng của từng khóa, kể cả luật "sai một câu điểm liệt là trượt", để kết quả thi khớp với luật chính thức chứ không chỉ là điểm phần trăm. | Must | BO-03 | context.md §3 |
| BR-008 | Doanh nghiệp cần kiểm tra nội dung theo quy định đang có hiệu lực, và cập nhật khi quy định thay đổi, để học viên không học tài liệu lỗi thời. | Must | BO-02, BO-03 | context.md §3 |
| BR-009 | Doanh nghiệp cần sản xuất nhiều loại khóa học (ôn thi chuẩn hóa, tiếng Anh, kỹ năng ngắn hạn) bằng cùng một quy trình, để mở rộng danh mục mà không cần quy trình mới cho mỗi loại. | Must | BO-03 | context.md §3 |
| BR-010 | Doanh nghiệp cần cung cấp bài tập đọc hiểu, ngữ pháp và trắc nghiệm tiếng Anh, để khóa tiếng Anh ra mắt được với các kỹ năng nền tảng đã hỗ trợ. | Should | BO-03 | context.md §3 |
| BR-011 | Doanh nghiệp cần cung cấp bài nghe tiếng Anh có âm thanh, để khóa tiếng Anh bao quát kỹ năng Nghe. | Could | BO-03 | context.md §3 |
| BR-012 | Doanh nghiệp cần đánh giá kỹ năng nói tiếng Anh của học viên, kể cả phát âm, để khóa tiếng Anh bao quát kỹ năng Nói. | Won't (giai đoạn này; hướng phát triển tương lai) | BO-03 | context.md §3 |
| BR-013 | Doanh nghiệp cần đánh giá bài viết tự luận tiếng Anh của học viên, để khóa tiếng Anh bao quát kỹ năng Viết. | Won't (giai đoạn này; hướng phát triển tương lai) | BO-03 | context.md §3 |
| BR-014 | Doanh nghiệp cần một bản đánh giá Odoo hỗ trợ từng loại khóa học tới đâu, kèm khoảng trống và gợi ý hướng phát triển, để ban lãnh đạo lên kế hoạch ra mắt khóa nào và phát triển gì tiếp theo. | Must | BO-03, BO-05 | context.md §4 |
| BR-015 | Doanh nghiệp cần một tài liệu giải thích bức tranh tổng thể dự án giải quyết chuyện gì cho startup, để mọi thành viên hiểu bài toán. | Must | BO-05 | context.md §4 |
| BR-016 | Doanh nghiệp cần một quy trình được mô tả rõ giữa người làm nội dung, AI và Odoo, gồm luật thi đặc thù và bước kiểm duyệt, để mọi người biết các bước và ai làm gì. | Must | BO-01, BO-04, BO-05 | context.md §4 |

## 7. Quy tắc nghiệp vụ

| ID | Quy tắc | Nguồn |
| -- | ---- | ------ |
| RULE-01 | Không nội dung AI nào được cung cấp cho học viên trước khi một người hoặc giáo viên kiểm duyệt. | context.md §4 |
| RULE-02 | Trong các kỳ thi chuẩn hóa có câu điểm liệt (ví dụ thi lái xe), học viên sai bất kỳ câu điểm liệt nào là trượt, dù mọi câu khác đều đúng. | context.md §3 |
| RULE-03 | Nội dung dựa trên quy định (ví dụ luật giao thông) phải khớp với phiên bản quy định đang có hiệu lực. Các quy định này có thể thay đổi theo năm. | context.md §3 |
| RULE-04 | Khóa học được triển khai trên nền tảng Odoo hiện có, dùng eLearning và Survey. Website và hệ thống bán hàng được dùng lại nguyên trạng. | context.md §1, §2 |

## 8. Giả định, ràng buộc và phụ thuộc

### 8.1 Giả định

- eLearning và Survey cài và dùng được trên nền tảng Odoo hiện có (xem Q-13).
- Người làm nội dung cung cấp được tài liệu gốc ở dạng AI đọc được (xem Q-09).
- Công ty có quyền dùng tài liệu gốc cho khóa học thu phí (xem Q-09).
- Nội dung AI tạo ra có thể có lỗi, nên luôn cần người kiểm duyệt.

### 8.2 Ràng buộc

- Đội nhỏ và chưa có kinh nghiệm đào tạo.
- Không được xây lại website và hệ thống bán hàng.
- Odoo mặc định chỉ chấm bài theo trung bình phần trăm.
- Odoo mặc định không thu âm giọng nói học viên để chấm phát âm, không tự chấm bài tự luận, và chèn file âm thanh còn bất tiện.
- Nội dung theo quy định có thể thay đổi theo năm.

### 8.3 Phụ thuộc

- Nền tảng Odoo hiện có (website, khách hàng, bán hàng).
- Một công cụ AI để soạn nháp nội dung. Đầu vào nêu Claude Code là một lựa chọn.
- Người kiểm duyệt (giáo viên) có thời gian kiểm tra nội dung trước khi publish.
- Một nguồn quy định đáng tin cậy và cập nhật, như quy định thi sát hạch lái xe chính thức.

## 9. Rủi ro

| ID | Rủi ro | Ảnh hưởng (H/M/L) | Giảm thiểu |
| -- | ---- | -------------- | ---------- |
| R-01 | AI tạo sai bài học, câu hỏi hoặc đáp án. | H | Bắt buộc người kiểm duyệt trước khi publish (RULE-01, BR-005). |
| R-02 | Nội dung thi theo quy định đã lỗi thời. | H | Kiểm tra theo quy định hiện hành trước khi publish, và giao người theo dõi thay đổi (BR-008, Q-05). |
| R-03 | Cách chấm mặc định theo phần trăm cho kết quả đạt/trượt sai với bài thi có câu điểm liệt. | H | Xác định luật chấm điểm của từng khóa trước khi ra mắt (BR-007, Q-06), và kiểm thử kết quả theo luật chính thức. |
| R-04 | Đội nhỏ thiếu người kiểm duyệt, làm chậm việc publish và triệt tiêu thời gian tiết kiệm được. | M | Chỉ định người kiểm duyệt và lập kế hoạch năng lực (Q-03). |
| R-05 | Khoảng trống Nghe, Nói, Viết làm giảm giá trị khóa tiếng Anh. | M | Ra mắt với các kỹ năng đã hỗ trợ trước, và phân tích khoảng trống như hướng phát triển tương lai (BR-010 đến BR-014). |
| R-06 | Dùng tài liệu gốc khi không có quyền gây rủi ro pháp lý. | M | Xác nhận quyền sử dụng từng nguồn trước khi sản xuất (Q-09). |

## 10. Tiêu chí thành công / KPI

| KPI | Baseline | Target | Mục tiêu liên kết |
| --- | -------- | ------ | ---------------- |
| Thời gian ra mắt một khóa học mới | TBD (Q-01) | TBD (Q-01) | BO-01 |
| Số lỗi nội dung phát hiện sau khi publish | TBD | TBD (Q-04) | BO-02 |
| Số loại khóa học đã ra mắt | 0 | TBD (Q-11) | BO-03 |
| Tỉ lệ nội dung đã publish được người kiểm duyệt phê duyệt | N/A | 100% | BO-04 |
| Kết quả đạt/trượt khớp với luật chính thức (câu điểm liệt) | N/A | Mọi trường hợp kiểm thử đều khớp | BO-03 |
| Bộ tài liệu (bức tranh tổng thể, quy trình, đánh giá mức phù hợp) hoàn thành và được rà soát | Chưa bắt đầu | Xong trước ngày TBD (Q-10) | BO-05 |

## 11. Câu hỏi mở

| ID | Câu hỏi | Hỏi ai (bên liên quan) | Trạng thái |
| -- | -------- | ------------------------ | ------ |
| Q-01 | Hiện nay làm tay một khóa học mất bao lâu (baseline), và mục tiêu thời gian ra mắt là bao nhiêu? | Chủ startup | Mở |
| Q-02 | Khóa học nào sẽ là khóa đầu tiên (thí điểm)? | Chủ startup | Mở |
| Q-03 | Ai sẽ kiểm duyệt nội dung: nhân sự nội bộ hay chuyên gia bên ngoài? Cần trình độ gì, và họ dành được bao nhiêu thời gian? | Chủ startup | Mở |
| Q-04 | Mức lỗi nội dung chấp nhận được là bao nhiêu, và ai phê duyệt cuối cùng để publish khóa học? | Chủ startup, Giáo viên / người kiểm duyệt | Mở |
| Q-05 | Áp dụng phiên bản quy định thi lái xe nào, và ai theo dõi thay đổi? (Một phân tích trước đây trong workspace ghi nhận thay đổi có hiệu lực từ 2027-03-01; cần xác nhận.) | Chủ startup, Giáo viên / người kiểm duyệt | Mở |
| Q-06 | Luật chấm điểm đầy đủ của từng khóa thi là gì: điểm đạt, số câu điểm liệt, số câu hỏi và thời gian làm bài? | Giáo viên / người kiểm duyệt | Mở |
| Q-07 | Nghe, Nói, Viết tiếng Anh có cần trong giai đoạn đầu, hay chỉ là hướng phát triển tương lai? | Chủ startup | Mở |
| Q-08 | Việc cấu hình bán khóa học (giá, thanh toán) trên shop hiện có có thuộc dự án này không? Đầu vào nhắc đến việc bán khóa học nhưng loại trừ việc xây lại hệ thống bán hàng. | Chủ startup | Mở |
| Q-09 | Sẽ dùng tài liệu gốc nào (định dạng, ngôn ngữ, chủ sở hữu)? Công ty có quyền dùng chúng trong khóa học thu phí không? | Chủ startup, Người làm nội dung | Mở |
| Q-10 | Ngân sách và hạn chót của dự án và của bộ tài liệu là gì? | Chủ startup | Mở |
| Q-11 | Công ty muốn ra mắt bao nhiêu khóa học hoặc loại khóa học, và đến khi nào? | Chủ startup | Mở |
| Q-12 | Sponsor có đồng ý với mức ưu tiên MoSCoW đề xuất không, nhất là Won't cho Nói và Viết trong giai đoạn này? | Chủ startup | Mở |
| Q-13 | Shop đang chạy Odoo edition và phiên bản nào? eLearning và Survey đã được cài chưa? | Chủ startup | Mở |
| Q-14 | Học viên có cần chứng chỉ khi đạt khóa học hoặc bài thi không? | Chủ startup | Mở |

## 12. Thuật ngữ

| Thuật ngữ | Định nghĩa |
| ---- | ---------- |
| Odoo | Nền tảng phần mềm quản trị doanh nghiệp startup đang dùng cho website, khách hàng và bán hàng. |
| eLearning | Ứng dụng Odoo để đăng khóa học trực tuyến gồm nhiều bài học. |
| Survey | Ứng dụng Odoo để tạo quiz, bài kiểm tra và bảng hỏi, và chấm điểm chúng. |
| AI | Các công cụ trí tuệ nhân tạo dùng để tóm tắt tài liệu và soạn nháp bài học, câu hỏi. |
| Người làm nội dung | Thành viên chuẩn bị nội dung khóa học từ tài liệu gốc. |
| Người kiểm duyệt / giáo viên | Người kiểm tra và phê duyệt nội dung AI tạo ra trước khi học viên thấy. |
| Tài liệu gốc | Tài liệu ban đầu để xây dựng khóa học, như văn bản luật hay giáo trình. |
| Ngân hàng câu hỏi | Danh sách câu hỏi và đáp án đúng dùng cho quiz và bài thi của khóa học. |
| Câu điểm liệt (critical question) | Câu hỏi mà trả lời sai là trượt, bất kể tổng điểm. |
| Kỳ thi chuẩn hóa | Kỳ thi có luật chính thức cố định, như thi lý thuyết lái xe. |
| MoSCoW | Cách xếp mức ưu tiên: Must (bắt buộc), Should (nên có), Could (có thể có), Won't (chưa làm lần này). |
