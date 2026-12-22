# Đánh giá: dựng khóa "Streamline English Departures" trên Odoo, theo cách đã làm với khóa lái xe

| | |
|---|---|
| **Gửi** | Anh Lê Hoàng Nam (sponsor) |
| **Đồng gửi** | Anh Võ Minh Khôi |
| **Người viết** | BA Team |
| **Ngày** | 21/12/2026 (v0.2: thêm mục 6, so sánh với nguồn dữ liệu website `STREAMLINE-ENGLISH`) |
| **Liên quan** | Mục 5 của "Đánh giá: gom các hạng lái xe vào một khóa, và khả năng mở khóa tiếng Anh" (20/12/2026); tài liệu bàn giao, mục 9 |

## 1. Kết luận và việc anh cần quyết định

**Làm được, nhưng chỉ làm bản thử nội bộ.** Giáo trình là của Oxford University Press (bản quyền 1978/1994, "All rights reserved"), file nghe cũng vậy. Vì thế khóa này chỉ dựng trên bản thử `streamline_elearning` và không đưa lên website.

Về kỹ thuật, phần lớn dùng lại được những gì đã làm cho khóa lái xe. Khác biệt nằm ở chỗ tốn công: khóa lái xe có sẵn bộ câu hỏi trắc nghiệm nên chỉ cần viết script nhập. Với giáo trình này, **phần lớn công sức là soạn lại nội dung**: chép sạch bài, viết câu hỏi, chuyển bài tập sang dạng Odoo chấm được.

| # | Quyết định | Phương án BA đề xuất |
|---|---|---|
| Q1 | Có dựng bản thử không? Nếu có, bắt đầu từ unit 1–10 hay cả 80 unit? | Bắt đầu với unit 1–10, khoảng 2–3 ngày |
| Q2 | Bài tập luyện câu (biến đổi, điền từ): chuyển hết sang trắc nghiệm, hay viết thêm chức năng chấm câu trả lời gõ tay? | Đợt thử: chuyển sang trắc nghiệm. Chức năng chấm gõ tay (1–2 ngày) chỉ làm nếu thấy cần sau khi xem bản thử |
| Q3 | Ai kiểm tra nội dung tiếng Anh? | Cần một giáo viên tiếng Anh; hiện chưa có người |
| Q4 | Lấy nội dung từ đâu: chỉ đọc sách PDF, hay dùng dữ liệu của website `STREAMLINE-ENGLISH` rồi bổ sung từ sách? | Dùng dữ liệu website làm nguồn chính, sách PDF bù phần còn thiếu (mục 6). Giảm khoảng một nửa công chép bài |

## 2. Tài liệu đang có

Thư mục `1st_Steamline english Departures/`:

- **Sách (PDF, 98 trang):** 80 unit ở trang 6–90 (unit 1–5 mỗi unit hai trang, từ unit 6 mỗi unit một trang). Cuối sách có bảng từ vựng ghi rõ từ nào xuất hiện lần đầu ở unit nào (trang 92–95), và bảng động từ bất quy tắc (trang 96).
- **Chất lượng chữ:** sách là bản scan. Lớp chữ nhận dạng tự động sai nhiều (dính chữ, sai ký tự), 11 trang không có chữ. Không nhập thẳng được, phải chép sạch hoặc gõ lại.
- **File nghe:** 70 file MP3, đặt tên theo số unit. **Thiếu 10 unit: 3, 20, 40, 53, 60, 68, 70, 76, 78, 80.** Chưa rõ các unit này vốn không có bài nghe hay file bị thất lạc.
- **Dạng bài trong sách:**
  - hội thoại kèm câu hỏi đọc hiểu;
  - bài luyện câu (ví dụ "He/sometimes/football → He sometimes plays football");
  - bài tập dựa vào tranh;
  - bài "viết câu đúng về bản thân".

  Phần lớn là trả lời tự do, không phải chọn đáp án. Cứ khoảng 4 unit có một unit "Everyday Conversation" (hội thoại tình huống).

## 3. So sánh với khóa lái xe

| | Khóa lái xe | Streamline Departures |
|---|---|---|
| Nguồn | Bộ câu hỏi có cấu trúc sẵn, kèm ảnh | Sách scan chữ kém, kèm MP3 |
| Dạng câu hỏi | Trắc nghiệm một đáp án, Odoo chấm sẵn | Chủ yếu trả lời tự do, Odoo không tự chấm |
| Phương tiện | Ảnh | Âm thanh và ảnh trang sách |
| Luật | Luật thi chính thức (điểm liệt, mức đạt) | Không có kỳ thi; học lần lượt từng unit |
| Bản quyền | Chưa có giấy phép | Của Oxford University Press, chỉ dùng nội bộ |
| Phần tốn công nhất | Viết script nhập | **Soạn lại nội dung** |

## 4. Odoo làm được tới đâu với từng phần

BA đã kiểm tra trên mã nguồn Odoo 20 đang dùng:

| Phần | Mức độ | Cách làm |
|---|---|---|
| Bài hội thoại (đọc) | **Làm được ngay** | Bài học dạng bài viết, kèm ảnh trang sách |
| Bài nghe | **Làm được ngay, trong bài học** | Đặt trình phát MP3 vào bài học dạng bài viết. Odoo không có loại bài học "âm thanh" riêng, và trình phát không hiện được bên trong câu hỏi khảo sát |
| Câu hỏi đọc hiểu, nghe hiểu | **Làm được ngay** | Viết lại thành trắc nghiệm, giống khóa lái xe |
| Từ vựng theo unit | **Làm được ngay** | Lấy từ bảng từ vựng cuối sách, làm trắc nghiệm nghĩa của từ |
| Nối cặp | **Làm được, phải đổi dạng** | Dạng bảng của Odoo nhận câu trả lời nhưng **không chấm điểm** (xem phụ lục). Cách làm: tách mỗi cặp thành một câu trắc nghiệm |
| Bài luyện câu, điền từ | Cần đổi dạng hoặc thêm chức năng | Chuyển thành trắc nghiệm, hoặc viết chức năng chấm câu gõ tay theo danh sách đáp án chấp nhận (1–2 ngày) |
| Bài dựa vào tranh | Làm được, tốn công | Phải cắt tranh từ trang scan đặt vào câu hỏi |
| Viết câu về bản thân, nói | Không làm trong bản thử | Cần giáo viên chấm; như mục 5.4 của tài liệu ngày 20/12 |
| Thi ôn tập | **Làm được ngay** | Bài thi có chứng nhận, rút ngẫu nhiên câu hỏi, như thi thử lái xe |
| Giải thích đáp án, ôn câu sai | **Làm được ngay** | Dùng lại module `survey_answer_review` |

**Đính chính tài liệu ngày 20/12/2026:** mục 5.2 và phụ lục của tài liệu đó ghi dạng câu hỏi bảng "làm được ngay" cho nối cặp và được chấm điểm. Kiểm tra lại mã nguồn cho thấy Odoo **không chấm** dạng bảng. Nối cặp vẫn làm được bằng cách tách thành nhiều câu trắc nghiệm. Ghi chú này cũng áp dụng cho câu nối trong đề lái xe mới từ 1/3/2027.

## 5. Cách dựng đề xuất và thời gian

**Cấu trúc khóa** (trên bản thử, không đưa lên website):
- 8 phần, mỗi phần 10 unit.
- Mỗi unit có 2 bài:
  1. **Bài học:** hội thoại đã chép sạch, trình phát MP3, ảnh trang sách.
  2. **Bài luyện tập:** câu hỏi đọc hiểu, nghe hiểu, từ vựng, nối cặp và bài luyện câu, tất cả ở dạng trắc nghiệm. Làm xong có giải thích đáp án và ôn câu sai.
- Cuối mỗi phần có một **bài ôn tập**, rút ngẫu nhiên câu hỏi từ 10 unit của phần đó.
- Chức năng chọn lộ trình (`website_slides_track`) chưa cần, vì chỉ có một cuốn. Khi thêm các cuốn tiếp theo của bộ Streamline (Connections, Destinations), mỗi cuốn là một trình độ.

**Cách làm:**
1. Soạn nội dung vào một file dữ liệu: bài hội thoại, câu hỏi, đáp án, giải thích. AI soạn nháp từ trang sách, giáo viên duyệt.
2. Viết script nhập theo đúng cách của `scripts/dung_khoa_lai_xe.py`:
   - chỉ chạy trên đúng cơ sở dữ liệu cho phép;
   - chạy lại thì chỉ bổ sung phần thiếu, không mất kết quả học.

**Thời gian ước tính:**

| Bước | Nội dung | Thời gian |
|---|---|---|
| 1 | Bản thử unit 1–10: script nhập, bài học, bài luyện tập, một bài ôn tập | 2–3 ngày (phần lớn là soạn nội dung) |
| 2 | Toàn bộ 80 unit | Thêm 8–12 ngày soạn nội dung, chưa kể thời gian giáo viên duyệt |
| Tùy chọn | Chức năng chấm câu gõ tay (Q2) | 1–2 ngày, kèm kiểm thử |

## 6. Nguồn thứ hai: dữ liệu của website `STREAMLINE-ENGLISH`

Thư mục `STREAMLINE-ENGLISH/` chứa mã nguồn của một website học bộ Streamline. Website gồm các trang HTML, dùng Firebase để đăng nhập và lưu kết quả. Dữ liệu đi kèm có:
- `data.json`: danh sách bài của 8 cuốn, trong đó cuốn 1 (Departures) có đủ 80 unit;
- các thư mục bài nghe, lời bài (`.lrc`), ảnh và câu hỏi.

### 6.1 Cuốn 1 thực sự có gì

`data.json` ghi đường dẫn cho cả 80 unit, nhưng nhiều file không có thật. BA đã kiểm tra từng file:

| Dữ liệu | Có thật | Chất lượng |
|---|---|---|
| Bài nghe MP3 | 70/80 unit | **Giống hệt từng byte** với 70 file đã có trong `1st_Steamline english Departures/`. Vẫn thiếu đúng 10 unit 3, 20, 40, 53, 60, 68, 70, 76, 78, 80 |
| Lời bài, có mốc thời gian (`.lrc`) | 38/80 unit, 683 dòng | **Rất tốt:** chữ sạch, có tên người nói, có mốc thời gian theo bài nghe, có cả câu của phần bài tập. Dùng được ngay |
| Ảnh minh họa | 32/80 unit, 58 ảnh | Tranh trong sách được làm lại rõ nét, có màu, cắt riêng từng tranh. Tốt hơn nhiều so với ảnh trang scan |
| Câu hỏi | 1 unit dùng được (unit 13) | Khoảng 150 câu hỏi mở để luyện nói, **không có đáp án**. File unit 16 rỗng |
| Đề trắc nghiệm A/B/C/D | **Không có** trong thư mục, cũng không có file Excel nào | Website chỉ có chức năng cho giáo viên tải đề từ Excel lên Firebase, kèm file mẫu 2 câu không liên quan (thủ đô Pháp, 2 + 2). Chưa biết trên Firebase đã có đề nào cho Streamline chưa; phải hỏi chủ website |

Các unit đủ cả lời bài lẫn ảnh là những unit có dấu "+" trong tên bài, 32 unit: 1, 13, 16, 17, 22, 27, 28, 29, 32, 33, 35, 37, 38, 41, 42, 44, 45, 46, 47, 48, 49, 52, 55, 56, 61, 62, 64, 69, 71, 72, 75, 77. Ngoài các unit này, chỉ có lời bài cho thêm 6 unit: 2, 4, 6, 7, 10, 25.

**Lỗi dữ liệu nhỏ cần sửa khi nhập:**
- File lời bài unit 10 bị đặt tên sai (`1_10 thiếu br.lrc`), nên không khớp với `data.json`.
- File lời bài unit 55 có một dòng sai định dạng.
- Một số tên bài viết sai chính tả ("Flona", "Surviors", "A portcard").
- Thư mục lời bài còn sót một file tạm của Word.

**Cách tạo câu hỏi của website:** trang bài học tự tạo câu điền từ trắc nghiệm từ lời bài. Website chọn ngẫu nhiên một dòng, che một từ, rồi lấy thêm 3 từ khác trong bài làm đáp án nhiễu. Script nhập vào Odoo làm được việc tương tự, nhưng phải tạo sẵn một lần để giáo viên duyệt, không tạo ngẫu nhiên mỗi lần học. Odoo chấm loại câu này được vì là trắc nghiệm.

### 6.2 So sánh hai cách

| | A. Chỉ đọc sách PDF | B. Dùng dữ liệu website, sách bù phần thiếu (**đề xuất**) |
|---|---|---|
| Lời bài | Chép lại từ bản scan cho cả 80 unit | Có sẵn 38 unit; còn 42 unit chép từ sách |
| Ảnh | Ảnh cả trang scan, phải tự cắt tranh | Có sẵn tranh đẹp cho 32 unit; 48 unit còn lại dùng ảnh trang scan |
| Bài nghe | 70 unit | Như A: cùng file, không thêm unit nào |
| Câu hỏi có đáp án | Tự soạn toàn bộ | Gần như vẫn tự soạn toàn bộ, nhưng câu điền từ tạo tự động được từ lời bài. Câu hỏi mở của unit 13 dùng làm gợi ý luyện nói |
| Đồng bộ lời bài với bài nghe | Không có | Có mốc thời gian, nên làm được chức năng tô sáng câu đang đọc. Odoo không có sẵn chức năng này: cần một module nhỏ, khoảng 1–2 ngày, tùy chọn |
| Mở rộng sang cuốn 2–4 | Phải có sách PDF của từng cuốn | Đã có bài nghe cuốn 2 (71 unit), cuốn 3 (61), cuốn 4 (37) và lời bài 16 unit cuốn 2. Hợp với chức năng chọn trình độ (`website_slides_track`) |
| Bản quyền | Của Oxford University Press | **Như A.** Lời bài và tranh vẫn lấy từ sách. Ngoài ra, mã nguồn website không ghi tác giả và giấy phép: chỉ dùng dữ liệu, không chép mã |
| Thời gian bản thử unit 1–10 | 2–3 ngày | 1,5–2 ngày (có sẵn lời bài 6/10 unit, ảnh 1/10 unit) |
| Thời gian đủ 80 unit | Thêm 8–12 ngày | Thêm 5–8 ngày |

**Nhận xét của BA:**
- Cách B rẻ hơn rõ rệt ở phần chép bài và ảnh.
- Cách B không giải quyết hai việc khó nhất: soạn câu hỏi có đáp án, và 10 unit thiếu bài nghe. Nếu trên Firebase đã có đề trắc nghiệm cho Streamline thì đó là phần đáng giá nhất, nhưng phải được chủ website đồng ý xuất ra. Ước tính thời gian ở trên giả định là không có đề nào.
- Nếu muốn bản thử đẹp nhất với ít công nhất, có thể chọn 10 unit có dấu "+" thay cho unit 1–10. Đổi lại, học viên không học theo đúng thứ tự sách.

**Không chuyển dữ liệu học viên:** cơ sở dữ liệu Firebase còn chứa tài khoản, tiến độ, kết quả thi của học viên và tài khoản phụ huynh. Đây là dữ liệu cá nhân, không thuộc phạm vi bản thử. BA không truy cập cơ sở dữ liệu này.

### 6.3 Bản thử đã dựng (22/12/2026)

Khóa **Streamline English Departures: unit 1–10 (bản thử)** đã dựng trên bản thử `streamline_elearning`. Khóa chỉ hiện với người được mời. Chi tiết và cách chạy lại nằm trong `scripts/README.md`.

Hai điểm khác với mục 5:
- **Trắc nghiệm của từng unit** dùng chức năng trắc nghiệm có sẵn trong bài học của eLearning, không dùng Khảo sát. Như vậy câu hỏi nằm ngay dưới bài nghe. Học viên phải trả lời đúng hết thì bài mới được tính là đã học, nên tiến độ khóa đúng. Câu sai hiện lời giải thích. Khảo sát chỉ dùng cho luyện tập tổng hợp, ôn câu sai và bài kiểm tra.
- **Đường dẫn file nghe và ảnh có mã truy cập riêng.** Học viên không mở được file chỉ nhờ quyền xem bài học. Các file vẫn không để public.

Đã kiểm tra bằng tài khoản `hocvien`:
- Học viên thấy khóa, khách chưa đăng nhập thì không thấy.
- Bài nghe phát được và tua được.
- Trả lời đúng hết thì bài được tính là đã học.
- Bài kiểm tra rút đúng 2 câu mỗi unit.

Câu hỏi do AI soạn nháp, vẫn cần giáo viên duyệt (R4).

## 7. Rủi ro và điểm chưa rõ

| # | Vấn đề | Ảnh hưởng | Đề xuất |
|---|---|---|---|
| R1 | Bản quyền Oxford University Press | Không được bán hay đưa lên mạng | Chỉ dùng nội bộ. Muốn bán thì phải mua giấy phép, hoặc tự soạn bài theo cùng chương trình ngữ pháp và tự thu âm |
| R2 | Thiếu bài nghe 10 unit | Các unit này chỉ có phần đọc | Tìm lại bộ băng gốc; nếu không có thì để các unit này không có bài nghe |
| R3 | Chữ scan kém | Tăng công chép, dễ sai | Giáo viên duyệt từng unit trước khi nhập |
| R4 | Chưa có giáo viên tiếng Anh | Không ai xác nhận nội dung và đáp án | Anh Nam tìm người (đã nêu trong tài liệu 20/12) |
| R5 | Chính sách POL-09 | Không dùng AI chấm câu trả lời của học viên | Bản thử chỉ dùng trắc nghiệm, chấm bằng Odoo. AI chỉ soạn nháp nội dung, không đụng dữ liệu học viên |
| R6 | Bài dựa vào tranh | Không có tranh thì bài mất nghĩa | Dùng tranh có sẵn của website (32 unit); unit khác cắt từ trang scan, hoặc bỏ bài đó |
| R7 | Mã nguồn và dữ liệu website không ghi tác giả, giấy phép | Không rõ có được dùng lại không | Hỏi người cung cấp website; chỉ dùng dữ liệu, không chép mã |

## 8. Việc tiếp theo

| Việc | Người làm | Điều kiện |
|---|---|---|
| Soạn nội dung unit 1–10 và script nhập, dựng trên bản thử | BA Team, anh Khôi | Anh đồng ý Q1 |
| Tìm lại file nghe còn thiếu | Anh Nam | — |
| Tìm giáo viên tiếng Anh duyệt nội dung | Anh Nam | Q3 |
| Viết chức năng chấm câu gõ tay | Anh Khôi | Anh chọn phương án này ở Q2 |
| Xin chủ website xuất đề trắc nghiệm trên Firebase (chỉ câu hỏi, không có dữ liệu học viên) và xác nhận quyền dùng dữ liệu | Anh Nam | Anh chọn cách B ở Q4 |

---

## Phụ lục: căn cứ kỹ thuật (cho anh Khôi)

- **Không có loại bài học âm thanh:** các loại bài học là ảnh, bài viết, tài liệu, video (chỉ YouTube, Google Drive, Vimeo) và quiz (`addons/website_slides/models/slide_slide.py:89`).
- **Phát MP3 trong bài viết:** trường `html_content` của bài học không làm sạch thuộc tính (`sanitize_attributes=False`, `slide_slide.py:109`), nên `<audio controls src="/web/content/...">` giữ được nút phát. Lưu MP3 thành `ir.attachment` gắn với bài học; học viên phải có quyền đọc file.
- **Không phát được trong câu hỏi khảo sát:** trường `description` của câu hỏi được làm sạch (`addons/survey/models/survey_question.py:63`), và danh sách thuộc tính được giữ trong `odoo/tools/mail.py:68-99` không có `controls`.
- **Dạng được chấm điểm:** chỉ chọn một, chọn nhiều, số, ngày, ngày giờ. Xem `_compute_is_scored_question` (`survey_question.py:385`) và phần tính điểm (`addons/survey/models/survey_user_input.py:808-822`). Dạng bảng, chữ ngắn và chữ dài không được chấm.
- **Chấm câu gõ tay (nếu làm):** module riêng trong `custom_addons/`. Thêm danh sách đáp án chấp nhận cho câu hỏi chữ ngắn, và mở rộng phần tính điểm cho dạng `char_box` (so khớp sau khi bỏ khoảng trắng thừa và không phân biệt hoa thường). Không sửa phần lõi của Odoo.
- **Dùng lại:**
  - `custom_addons/survey_answer_review`: giải thích đáp án, ôn câu sai;
  - `custom_addons/website_slides_track`: khi có nhiều cuốn;
  - cách viết script của `scripts/dung_khoa_lai_xe.py`.
- **Dữ liệu website (`STREAMLINE-ENGLISH/`):**
  - `data.json` là một danh sách. Mỗi phần tử có `id` (ví dụ `book1_unit35`), `book`, `unit` (tên bài, dấu "+" là unit đủ dữ liệu) và các đường dẫn `lyrics`, `images`, `audio`, `questions`. Phải kiểm tra file có thật trước khi nhập.
  - File `.lrc` có dạng `[mm:ss.xx]` + chữ. Tên người nói nằm trong thẻ `<b>`, và `<br>` ngăn cách đoạn.
  - Đề trắc nghiệm nằm trong Firestore, ở collection `quizzes/{id}/questions`, với trường `correct` là A/B/C/D (`quiz.html:385-420`).
- **Tô sáng câu theo bài nghe:** Odoo xóa thẻ `<script>` trong nội dung bài học (`odoo/tools/mail.py:96`). Muốn tô sáng câu đang đọc thì phải viết một thành phần giao diện trong module riêng, đọc mốc thời gian lưu kèm bài học.
- **Ảnh trang sách:** máy hiện chỉ có `pypdf`, chưa có công cụ xuất trang PDF thành ảnh. Cần cài PyMuPDF vào môi trường Python của Odoo.
