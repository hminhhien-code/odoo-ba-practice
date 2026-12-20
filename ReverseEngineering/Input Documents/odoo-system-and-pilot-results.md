# Thông tin hệ thống Odoo và kết quả bản thử khóa hạng B

> **Tài liệu giả lập để thực hành BA.** Tên người, vai trò và hệ thống chạy thật (máy chủ thuê) là giả định. Thông tin về bản sao trên máy cá nhân, số liệu nguồn dữ liệu và kết quả bản thử là **kết quả thật**, lấy từ bản thử làm trên Odoo ngày 17/12/2026.

| | |
|---|---|
| **Ngày** | 20/12/2026 |
| **Người cung cấp** | Võ Minh Khôi (quản trị Odoo); BA Team (tổng hợp kết quả bản thử) |
| **Mục đích** | Trả lời các câu hỏi về hệ thống và dữ liệu trong bài đánh giá đầu vào ngày 20/12/2026 (G-06, G-14, G-18), và kiểm chứng các nhận định ở mục 3 của `context.md` |
| **Xác nhận** | Anh Khôi đã kiểm tra lại các mục 1, 4 và 6 |

## 1. Hệ thống hiện tại (G-14)

Shop có hai môi trường Odoo:

| Hạng mục | Hệ thống chạy thật (shop đang bán) | Bản sao để thử |
|---|---|---|
| Nơi chạy | Một máy chủ ảo (VPS) thuê theo tháng, 2 nhân CPU, 4 GB RAM. Tên miền của shop trỏ vào máy này | Máy cá nhân của anh Khôi |
| Phiên bản | Odoo Community 20.0 | Odoo Community 20.0 |
| Cơ sở dữ liệu | Cơ sở dữ liệu của shop, tiền tệ VND | `streamline_vn`: phục hồi từ bản sao lưu ngày 10/12/2026 của hệ thống thật. `streamline_elearning`: bản sao của `streamline_vn`, dùng cho bản thử khóa học |
| Ứng dụng đã cài | Website, eCommerce và các ứng dụng đi kèm (73 module) | Như hệ thống thật. Riêng `streamline_elearning` cài thêm eLearning, Survey và module bổ sung |
| Thanh toán | Chỉ có thanh toán khi nhận hàng (COD) | Như hệ thống thật |
| Email gửi đi | **Chưa gửi được.** Shop báo đơn hàng cho khách qua điện thoại và Zalo | Tắt hẳn |

| Hạng mục | Hiện trạng |
|---|---|
| Người quản trị | Anh Khôi, khoảng 8 giờ mỗi tuần |
| Công cụ AI | Claude Code, đã dùng trong bản thử. Chi phí tối đa 1 triệu đồng mỗi tháng, nằm trong ngân sách dự án (`sponsor-interview.md`, mục 7) |

**Phải làm trước khi ra mắt** (`sponsor-interview.md`, A-04):
- Nâng cấp máy chủ, vì cài thêm eLearning và Survey sẽ cần nhiều tài nguyên hơn.
- Cài dịch vụ gửi email. Học viên cần email để tạo tài khoản và lấy lại mật khẩu.

**Đưa khóa học lên hệ thống thật:** anh Khôi quyết định không chép cơ sở dữ liệu của bản thử. Cách làm:
1. Sao lưu hệ thống thật.
2. Cài eLearning, Survey và module bổ sung.
3. Chạy lại công cụ nhập dữ liệu với nội dung đã duyệt.

Làm theo cách này thì các đơn hàng phát sinh trên shop từ ngày 10/12/2026 vẫn được giữ nguyên.

Bản sao `streamline_elearning` đã được tách khỏi bên ngoài: không gửi email, không chạy tác vụ tự động ra ngoài. Mọi thử nghiệm đều làm trên bản sao này. Hệ thống thật không bị đụng tới.

## 2. Nguồn dữ liệu và khối lượng (G-06, G-18)

| Nguồn | Nội dung | Dùng được không |
|---|---|---|
| Bộ 600 câu hỏi chính thức (PDF, 188 trang) | Câu hỏi, đáp án gạch chân, hình minh họa | Được. Đây là nguồn gốc để đối chiếu |
| Công văn 2262/CSGT-P5 ngày 07/5/2025 | Cấu trúc đề thi từng hạng, danh sách câu điểm liệt | Được |
| Dữ liệu ứng dụng ôn thi mã nguồn mở `sathachlaixe` (JSON) | 600 câu, 318 câu có ảnh (270 tệp ảnh), 597 câu có giải thích, 210 đề cố định, 15 hạng bằng | **Chỉ dùng thử nội bộ.** Kho mã không ghi giấy phép, nên chưa được phép bán nội dung lấy từ đây |

**Khối lượng cho khóa hạng B:** 600 câu trong ngân hàng câu hỏi. Mỗi đề thi rút 30 câu. Học viên luyện trên cả 600 câu.

**Hiện trạng (as-is):** công ty chưa từng làm khóa học. Chỉ có một lần chị Trang thử gõ tay 30 câu lên Odoo (xem `sponsor-interview.md`, mục 2).

## 3. Kiểm tra chất lượng nguồn dữ liệu

Kết quả đối chiếu dữ liệu `sathachlaixe` với bản PDF chính thức và Công văn 2262:

| Kiểm tra | Kết quả | Ý nghĩa |
|---|---|---|
| Đáp án | 557 câu có một gạch chân trong PDF: khớp 100%. 39 câu có nhiều gạch chân: đáp án nằm trong số đó. 4 câu không tìm thấy trong PDF (câu 93, 176, 283, 509) | Đáp án nhìn chung tin được, nhưng 43 câu cần giáo viên xác nhận |
| Câu điểm liệt hạng A1/A | Dữ liệu có 43 câu, văn bản chính thức có 20 | **Sai.** Phải dùng danh sách chính thức |
| Câu điểm liệt hạng B1 | Dữ liệu có 43 câu, văn bản chính thức có 30 (thừa 14, thiếu 89) | **Sai.** Phải dùng danh sách chính thức |
| Danh sách câu kỹ năng xử lý tình huống | Chỉ có 10 trên 47 câu | Thiếu |
| Đề cố định | 7 đề có câu bị lặp | Không dùng đề cố định, rút đề ngẫu nhiên thay thế |
| Ảnh | 59 tệp ảnh không thuộc câu nào | Bỏ qua được |
| Giải thích | 3 câu trống (466, 474, 475). 108 câu chứa mã HTML `<br>` | Cần viết bổ sung 3 câu. Mã `<br>` đã được tự động đổi thành xuống dòng |
| Câu trùng nội dung | 18 câu giống hệt chữ và đáp án, chỉ khác ảnh | Người kiểm duyệt phải xem ảnh, không chỉ xem chữ |

## 4. Kiểm chứng các nhận định ở mục 3 của `context.md` (G-14)

| Nhận định trong `context.md` | Kết quả kiểm chứng trên Odoo |
|---|---|
| Survey chấm theo tỷ lệ phần trăm, không làm được "câu điểm liệt" | **Đúng một phần.** Odoo chấm theo phần trăm, nhưng có cách làm thay: cho câu điểm liệt 4 điểm, câu thường 1 điểm, điểm đạt 90,86%. Đã thử: chỉ sai câu điểm liệt thì được 87,88%, **trượt**. Sai một câu thường thì được 96,97%, **đậu**. Cách này chỉ đúng khi mỗi đề có đúng một câu điểm liệt |
| Rút đề ngẫu nhiên theo từng chương | **Làm được** bằng tính năng có sẵn. Mỗi chương là một trang, mỗi trang rút một số câu ngẫu nhiên |
| Bấm giờ, câu hỏi có ảnh | **Làm được** bằng tính năng có sẵn |
| Giải thích đáp án, ôn lại câu sai | **Odoo không có sẵn.** Đã viết một module nhỏ (`survey_answer_review`): hiện giải thích sau khi trả lời (bài luyện) hoặc sau khi nộp bài (bài thi), và tạo bài ôn chỉ gồm các câu làm sai. 8/8 kiểm thử tự động đạt |
| Học viên thi lại nhiều lần | **Có hạn chế.** Khi đã đậu bài thi có chứng nhận, Odoo ẩn nút thi lại. Cách làm thay: thêm một bài luyện tập riêng, không có chứng nhận, làm bao nhiêu lần cũng được |
| Sửa câu hỏi một lần dùng cho mọi bài | **Không.** Mỗi bài khảo sát giữ một bản sao câu hỏi riêng. Bài thi và bài luyện là 2 bản, sửa một câu phải sửa ở cả hai |
| Câu hỏi nói hoặc ghi âm (tiếng Anh) | Chưa thử. Ngoài phạm vi khóa hạng B |
| Câu hỏi ghép cặp, câu hỏi dạng video | Chưa kiểm chứng. Có thể cần cho đề thi từ 1/3/2027 (xem `content-expert-interview.md`, mục 3) |

## 5. Bản thử đã dựng được gì

Trên bản sao `streamline_elearning`:

- **Khóa học** "Ôn thi lý thuyết lái xe hạng B", gồm 3 phần:
  - **Bắt đầu:** bài giới thiệu cấu trúc đề thi.
  - **Luyện tập:** "Luyện tập 600 câu hỏi" và "Ôn lại câu sai".
  - **Thi thử:** "Thi thử hạng B".
- **Bài thi thử:** 30 câu rút ngẫu nhiên theo chương, 20 phút, có chứng nhận khi đậu.
- **Bài luyện tập:** 600 câu, hiện đáp án và giải thích ngay sau mỗi câu.
- **Dữ liệu:** 1.200 câu (2 bản × 600) đều có mã `GPLX-NNN` để tra theo số câu trong PDF. 1.194 câu có giải thích. 0 câu lệch so với nguồn.
- **Tài khoản học viên thử:** đã đăng nhập, làm bài, xem giải thích và ôn câu sai trên trình duyệt. Số câu sai giảm qua các lần ôn: 9 → 2 → 0.

**Công sức:** khoảng 1 ngày làm việc, có AI (Claude Code) hỗ trợ viết công cụ nhập dữ liệu và module. Con người kiểm tra kết quả. Con số này **chưa gồm** thời gian giáo viên kiểm duyệt nội dung.

## 6. Giới hạn còn lại

| Giới hạn | Mức ảnh hưởng | Ghi chú |
|---|---|---|
| Một vài nhãn trên màn hình vẫn là tiếng Anh | Thấp | Có thể dịch bổ sung |
| Chưa thử trên điện thoại | Trung bình | Phần lớn học viên dùng điện thoại |
| Chưa thử việc tự nộp bài khi hết giờ | Trung bình | Cần thử trước khi ra mắt |
| Chứng nhận PDF của Odoo có thể khiến học viên hiểu nhầm là giấy tờ chính thức | Trung bình | Sponsor đã quyết định không cấp chứng nhận (`sponsor-interview.md`, mục 4). Cần tắt hoặc đổi mẫu |
| Máy chủ đang chạy shop chưa được nâng cấp, chưa gửi được email | **Cao** | Không xong thì không ra mắt được. Nằm ngoài ngân sách dự án |
| Bán khóa học cần module `website_sale_slides` và cách thanh toán chuyển khoản | Trung bình | Chưa thử trong bản thử |
| Nội dung từ `sathachlaixe` chưa có giấy phép | **Cao** | Trước khi bán, phải tự soạn giải thích hoặc xin phép tác giả |
