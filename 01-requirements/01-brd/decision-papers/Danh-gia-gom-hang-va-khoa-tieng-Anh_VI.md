# Đánh giá: gom các hạng lái xe vào một khóa, và khả năng mở khóa tiếng Anh

| | |
|---|---|
| **Gửi** | Anh Lê Hoàng Nam (sponsor) |
| **Đồng gửi** | Chị Phạm Thu Trang, anh Võ Minh Khôi |
| **Người viết** | BA Team |
| **Ngày** | 20/12/2026 |
| **Liên quan** | BRD v0.3; tài liệu bàn giao thứ 3 ở mục 4.4 của BRD ("Odoo làm được tới đâu khi mở rộng sang môn khác") |

## 1. Anh cần quyết định gì

Có một đề xuất: thay vì mỗi hạng bằng một khóa, gom tất cả vào **một khóa ôn thi lý thuyết lái xe**. Học viên vào khóa sẽ chọn hạng mình thi, mặc định là hạng B, và đổi hạng được bất cứ lúc nào.

Đề xuất này **làm được**. Nhưng nó thay đổi phạm vi và cách bán đã ghi trong BRD v0.3, nên cần anh quyết định 4 việc:

| # | Quyết định | Phương án BA đề xuất |
|---|---|---|
| Q1 | Có gom mọi hạng vào một khóa không? | Có, nếu anh muốn bán mọi hạng ngay từ đầu (xem Q2) |
| Q2 | Đợt 1 chỉ bán hạng B như BRD, hay bán mọi hạng? | Xem phân tích ở mục 4 |
| Q3 | Một khóa mọi hạng thì bán **một giá** hay **mỗi hạng một giá**? | Một giá. Odoo bán theo khóa, nên một khóa chỉ có một giá |
| Q4 | Có làm sẵn để sau này dùng được cho khóa tiếng Anh không? | Có. Chỉ tốn thêm khoảng nửa ngày (mục 5) |

## 2. Hiện trạng

Trên **bản thử** (bản sao Odoo trên máy anh Khôi, chưa phải shop thật) hiện có 7 khóa riêng:
- Hạng B (dựng ngày 17/12/2026).
- Hạng A1, A, B1, C1, C, và một khóa chung cho D1, D2, D (dựng ngày 20/12/2026).

Mỗi khóa có bài hướng dẫn cấu trúc đề, luyện tập, ôn câu sai và thi thử. Thi thử chấm đúng luật câu điểm liệt của từng hạng; cả 7 hạng đã được kiểm tra.

Nội dung này vẫn dùng ảnh và lời giải thích của nguồn `sathachlaixe`, chưa có giấy phép. Vì vậy **chưa được bán**, theo quyết định D-05 của anh.

## 3. Ba cách gom

| | A. Một khóa, xếp các hạng thành từng phần | B. Một khóa, có trang chọn hạng | C. Một khóa, có chức năng chọn hạng (**đề xuất**) |
|---|---|---|---|
| Học viên thấy gì | Một danh sách dài, khoảng 30 bài của 7 hạng; tự tìm phần của mình | Trang đầu có 7 nút hạng; bấm vào để học hạng đó | Chỉ thấy bài của hạng đang chọn (mặc định B); có nút "Đổi hạng" |
| Hệ thống có nhớ hạng đã chọn không | Không | Không | Có, nhớ riêng cho từng học viên |
| Tiến độ học | **Sai.** Học xong hạng B chỉ hiện khoảng 15%, vì tính trên mọi bài của 7 hạng | Sai, như cách A | Đúng, tính riêng theo hạng đang học |
| Cần viết thêm chức năng | Không | Không | Có, một module nhỏ, không sửa phần lõi của Odoo (đúng ràng buộc C-01) |
| Thời gian | Khoảng nửa ngày | Khoảng 1 ngày | Khoảng 2,5–4,5 ngày, gồm kiểm thử, và dùng lại được cho tiếng Anh |
| Phù hợp khi | Chỉ cần gom tạm | Chỉ cần cho anh xem thử trải nghiệm | Bán thật cho học viên |

Đổi qua lại giữa các hạng không làm mất kết quả đã học: tiến độ và các câu làm sai được giữ riêng cho từng hạng.

## 4. Ảnh hưởng tới BRD v0.3

| Mục trong BRD | Hiện ghi | Nếu gom mọi hạng và bán ngay |
|---|---|---|
| Phạm vi (IS-01, mục 4.3) | Đợt 1 chỉ hạng B. Hạng A1 ở đợt 2, chỉ làm nếu đạt 100 học viên trước 30/4/2027 | Bán mọi hạng từ đợt 1. Bỏ điều kiện về đợt 2 |
| Giá (POL-11) | 199.000 đồng cho hạng B | Một giá cho mọi hạng. Cần anh chọn mức giá |
| KPI OBJ-05 | Số khóa đang bán: 2 (B, A1) trước 30/6/2027 | Không còn ý nghĩa. Đề xuất đổi thành "số học viên theo từng hạng" |
| Kiểm duyệt (thầy Phúc) | Duyệt bộ 600 câu cho hạng B | **Không thêm câu mới**, vì bộ 250 câu của A1, A và bộ 300 câu của B1 đều nằm trong bộ 600 câu. Thầy chỉ cần kiểm tra thêm danh sách câu điểm liệt và cấu trúc đề của từng hạng, khoảng 1–2 giờ |
| Báo cáo tuần (BR-14) | Tỉ lệ đạt thi thử, chung một khóa | Nên tách theo hạng |

**Nhận xét của BA:**
- Chi phí nội dung gần như không tăng, vì mọi hạng dùng chung bộ 600 câu.
- Thứ tăng là phạm vi kiểm thử trước khi ra mắt: 7 bài thi thay vì 1. Việc này có thể ảnh hưởng tới hạn ra mắt 31/1/2027.

Nếu anh đồng ý, BA sẽ ghi thay đổi này vào BRD theo mục 20 (kiểm soát thay đổi).

## 5. Khả năng mở khóa tiếng Anh sau này

### 5.1 Chức năng chọn hạng dùng lại được cho tiếng Anh

Nếu chọn cách C, BA đề xuất làm chức năng theo kiểu chung: **"khóa có nhiều lộ trình"**, không viết cứng cho hạng lái xe.

| | Khóa lái xe | Khóa tiếng Anh sau này |
|---|---|---|
| Lộ trình | Các hạng A1 … D | Theo trình độ (A1, A2, B1, B2) hoặc theo kỳ thi |
| Mặc định | Hạng B | Do người làm khóa chọn |
| Nút đổi | "Đổi hạng" | "Đổi trình độ" |

Làm theo cách này chỉ tốn thêm khoảng nửa ngày so với chỉ làm cho lái xe.

### 5.2 Odoo làm được tới đâu với từng kỹ năng

BA đã kiểm tra trực tiếp trên Odoo đang dùng:

| Kỹ năng | Mức độ | Ghi chú |
|---|---|---|
| Ngữ pháp, từ vựng, đọc hiểu | **Làm được ngay** | Dạng trắc nghiệm, giống khóa lái xe; dùng lại công cụ nhập câu hỏi |
| Nối cặp | **Làm được ngay** | Dùng dạng câu hỏi bảng có sẵn. Cách này cũng dùng được cho câu nối trong đề lái xe mới từ 1/3/2027 |
| Nghe | **Làm được, có giới hạn** | File nghe đặt trong bài học thì phát được. Đặt ngay trong câu hỏi thì không hiện nút phát, phải thêm chức năng nhỏ |
| Điền từ | Cần thêm chức năng nhỏ | Odoo nhận câu trả lời nhưng không tự chấm |
| Viết (tự luận) | Cần thêm chức năng | Không có chỗ cho giáo viên chấm bài |
| Nói (thu âm, chấm phát âm) | Cần thêm chức năng lớn nhất | Không có thu âm. Ước tính 3–5 ngày, chưa kể chấm |

### 5.3 Vướng mắc không thuộc kỹ thuật

- **AI chấm bài Viết, Nói:** chính sách POL-09 của anh không cho đưa dữ liệu học viên vào AI. Bài viết và giọng nói là dữ liệu học viên, nên muốn dùng AI chấm thì phải sửa chính sách. Giọng nói còn là dữ liệu cá nhân nhạy cảm, cần chờ tư vấn pháp lý (OI-10).
- **Giáo viên tiếng Anh:** hiện chưa có người. Thầy Phúc chỉ duyệt nội dung lái xe.
- **Nguồn nội dung:** tiếng Anh không có bộ câu hỏi công khai như bộ 600 câu lái xe. Phải tự soạn (AI soạn nháp, giáo viên duyệt) hoặc mua bản quyền. Đề thi TOEIC, IELTS có bản quyền, không được dùng.
- **Điểm theo kỳ thi:** Odoo chấm theo phần trăm. Khóa theo trình độ thì đủ dùng. Khóa luyện TOEIC hay IELTS cần quy đổi sang thang điểm của kỳ thi, phải làm thêm.

### 5.4 Lộ trình đề xuất cho tiếng Anh

| Bước | Nội dung | Cần gì |
|---|---|---|
| 1 | Khóa theo trình độ: ngữ pháp, từ vựng, đọc, nghe, nối cặp | Giáo viên tiếng Anh duyệt nội dung. Không cần chức năng mới ngoài chức năng lộ trình |
| 2 | Thêm Viết, chấm tay | Chức năng chấm bài cho giáo viên; thời gian của giáo viên |
| 3 | Thêm Nói | Chức năng thu âm; kết luận pháp lý; quyết định về POL-09 |

## 6. Đề xuất của BA

1. **Nếu anh muốn bán mọi hạng ngay:** làm cách C, theo kiểu chung ở mục 5.1, sau khi BRD được cập nhật. Thời gian khoảng 2,5–4,5 ngày.
2. **Nếu anh vẫn giữ đợt 1 chỉ có hạng B:** chưa cần gom. Giữ khóa hạng B như BRD, và làm cách C khi mở thêm hạng.
3. **Nếu anh muốn xem trải nghiệm trước khi quyết:** làm cách B trên bản thử trong khoảng 1 ngày.
4. **Tiếng Anh:** chưa làm trong đợt này, đúng như BRD (OS-05). Khi làm, bắt đầu từ bước 1 ở mục 5.4.

## 7. Việc tiếp theo sau khi anh quyết định

| Việc | Người làm | Điều kiện |
|---|---|---|
| Cập nhật BRD lên v0.4 (phạm vi, giá, KPI) | BA Team | Anh trả lời Q1–Q3 |
| Viết chức năng chọn lộ trình, kiểm thử trên bản thử | Anh Khôi, BA Team | Anh chọn cách C |
| Kiểm tra danh sách câu điểm liệt và cấu trúc đề từng hạng | Thầy Phúc | Gom mọi hạng |
| Tìm giáo viên tiếng Anh | Anh Nam | Khi quyết định mở khóa tiếng Anh |

---

## Phụ lục: căn cứ kỹ thuật (cho anh Khôi)

- **Lọc bài theo lộ trình:** trang khóa học lấy danh sách bài qua một điểm móc sẵn có trong eLearning (`_get_channel_slides_base_domain`). Module chỉ cần thêm điều kiện lọc.
- **Tiến độ:** Odoo tính bằng số bài đã học chia cho tổng số bài của khóa (`slide.channel.partner._recompute_completion`). Phải sửa để chỉ đếm bài của lộ trình đang học. Phần này liên quan tới điểm thưởng khi hoàn thành khóa, cần kiểm thử kỹ.
- **Không thay đổi:** các bài khảo sát đã dựng, module giải thích đáp án và ôn câu sai, các lần làm bài cũ của học viên (gắn với bài khảo sát, không gắn với khóa).
- **Dạng câu hỏi Survey có sẵn:** chọn một, chọn nhiều, chữ ngắn, chữ dài, số, thang điểm, ngày, ngày giờ, bảng. Chỉ chọn một, chọn nhiều, bảng, số và ngày được chấm điểm. Chữ ngắn và chữ dài không được chấm.
- **Âm thanh:** trình làm sạch HTML của Odoo giữ thẻ `<audio>` nhưng xóa thuộc tính `controls` ở trường mô tả câu hỏi, nên không hiện nút phát. Trường nội dung bài học dạng bài viết không xóa thuộc tính này. Thẻ `iframe` bị xóa ở cả hai trường.
- **Ngân hàng câu hỏi:** mỗi bài khảo sát giữ bản câu hỏi riêng. Một ngân hàng chung rút đề cho mọi hạng thì phải viết lại phần rút đề. Không cần cho đề xuất này.
