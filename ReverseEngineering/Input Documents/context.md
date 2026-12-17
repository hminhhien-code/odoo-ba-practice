# Ý TƯỞNG & YÊU CẦU BAN ĐẦU (CHƯA XỬ LÝ)

## 1. Bối cảnh câu chuyện
Khách hàng là một **startup nhỏ đang vận hành shop bán hàng online trên nền tảng Odoo** (đã có sẵn website, khách hàng và hệ thống bán hàng). 

Hiện tại, công ty muốn **mở rộng sang lĩnh vực giáo dục** (mở thêm mảng đào tạo và bán khóa học trực tuyến ngay trên nền tảng Odoo sẵn có, tận dụng 2 tính năng là `eLearning` và `Survey`).

Vì là startup nhỏ, đội ngũ còn mỏng và chưa có kinh nghiệm làm đào tạo, nếu phải ngồi làm tay từng khóa học (đọc tài liệu gốc, soạn bài giảng, gõ lại từng câu hỏi và đáp án lên Odoo) thì sẽ tốn rất nhiều thời gian và dễ sai sót.

## 2. Tôi muốn làm cái gì?
Trong phạm vi dự án này, chúng tôi **không xây dựng lại website hay hệ thống bán hàng**, mà chỉ tập trung giải quyết bài toán: **dùng AI hỗ trợ soạn bài, tạo câu hỏi nhanh và đưa lên hệ thống Odoo có sẵn** (dùng `eLearning` và `Survey`).

Mục tiêu là rút ngắn thời gian ra mắt một khóa học mới: thay vì phải ngồi gõ tay từ đầu đến cuối, người làm nội dung chỉ cần đưa tài liệu vào, AI sẽ giúp tóm tắt, sắp xếp bài học, tạo sẵn danh sách câu hỏi và đáp án để đưa lên Odoo (qua file import hoặc công cụ hỗ trợ như Claude Code).

## 3. Định hướng các loại khóa học & Vấn đề đang gặp
Công ty muốn hệ thống này có thể tạo được **nhiều loại khóa học khác nhau** (ví dụ: khóa ôn thi sát hạch lái xe, khóa học tiếng Anh, hoặc các khóa kỹ năng ngắn hạn...). Tuy nhiên, có vài vướng mắc thực tế cần lưu ý:
* **Với các khóa học trắc nghiệm / ôn thi chuẩn hóa (ví dụ: thi sát hạch lái xe):** Có những quy định chấm điểm đặc thù (như sai 1 câu điểm liệt là rớt luôn dù các câu khác đúng hết), trong khi Odoo mặc định chỉ biết tính điểm trung bình theo %. Ngoài ra, nội dung luật lệ có thể thay đổi theo từng năm nên cần kiểm tra kỹ.
* **Với các khóa học ngoại ngữ (ví dụ: tiếng Anh):** Phần đọc hiểu, ngữ pháp, làm trắc nghiệm thì đưa lên Odoo được ngay. Nhưng tiếng Anh còn có **Nghe, Nói, Viết** — Odoo mặc định không có chỗ cho học viên thu âm giọng nói để chấm phát âm, không tự chấm được bài viết tự luận, và phần nghe cũng hơi bất tiện khi chèn file âm thanh.

## 4. Mong muốn cuối cùng của nhóm
- Vẫn có người/giáo viên vào xem lại nội dung AI tạo ra trước khi cho học viên học (tránh AI làm nhầm).
- Xây dựng một bộ tài liệu rõ ràng để ai trong nhóm cũng hiểu bài toán:
  1. Bức tranh tổng thể dự án đang giải quyết chuyện gì cho startup này.
  2. Quy trình phối hợp giữa **Người làm nội dung + AI + Odoo** cần những bước và chức năng nào (bao gồm cả việc xử lý các luật thi đặc thù và bước kiểm duyệt nội dung).
  3. Đánh giá xem Odoo làm được tới đâu khi mở rộng sang nhiều môn khác nhau (như tiếng Anh) và gợi ý hướng phát triển thêm trong tương lai.