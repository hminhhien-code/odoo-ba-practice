# Sơ đồ trạng thái: Vòng đời một câu hỏi

**Phiên bản:** 0.2 | **Trạng thái:** Bản nháp, chờ góp ý | **Tác giả:** BA Team | **Ngày:** 26/12/2026

Tài liệu này bổ sung cho SRS v0.4 mục 4.5, để đáp ứng UR-34 (xem được trạng thái từng câu và số vòng sửa). Mã BR-, SR-, POL-, OI- là của BRD v0.9; UR-, UC- là của URD v0.3; FR-, BRL- là của SRS v0.4. Sơ đồ khớp với quy trình BPMN `../business-workflows/Workflow-LamKhoaHoc_OdooAICourse_v0.2.bpmn`.

Tài liệu nguồn chỉ quy định hai kết quả duyệt là "Đạt" và "Sửa". Tên các trạng thái còn lại là đề xuất của BA, cần thầy Phúc và chị Trang xác nhận. Các mục ghi "Phương án BA" là lựa chọn của BA để tiếp tục công việc, chưa được anh Nam, thầy Phúc hay chị Trang xác nhận.

Mã nguồn sơ đồ: `StateDiagram-CauHoi_OdooAICourse_v0.2.puml`. Mở và sửa bằng PlantUML.

![Vòng đời một câu hỏi](StateDiagram-CauHoi_OdooAICourse_v0.2.png)

## 1. Các trạng thái

| Trạng thái | Nghĩa | Người đang giữ việc | Học viên thấy? |
|---|---|---|---|
| Nháp | AI đã tạo dữ liệu câu hỏi và nháp lời giải thích; chị Trang đang xem | Chị Trang | Không |
| Chờ duyệt | Câu nằm trong một lô đã gửi cho người duyệt | Thầy Phúc | Không |
| Cần sửa | Câu có lỗi đã được nêu lý do (khi duyệt, khi làm thử hoặc khi anh Nam không duyệt ra mắt) | Chị Trang | Không |
| Đạt | Đủ 5 tiêu chí của POL-05, hoặc thầy Phúc đã tự viết lại lời giải thích; có người duyệt và ngày duyệt | Anh Khôi | Không |
| Trên bản thử | Đã nhập lên bản thử để làm thử như học viên | Anh Khôi, thầy Phúc, chị Trang | Không |
| Công khai | Đã ra mắt trên website | Chị Trang (vận hành) | Có |

**Vòng duyệt:** mỗi lần thầy Phúc duyệt một câu (T03, T04 hoặc T06) là một vòng [Phương án BA, Q-03]. Số vòng được ghi trong bảng duyệt (FR-CNT-05).

## 2. Các chuyển đổi

Nhãn trên sơ đồ theo dạng `sự kiện [điều kiện] / hành động`.

| ID | Từ | Đến | Sự kiện [điều kiện] / hành động | Ai làm | Căn cứ |
|---|---|---|---|---|---|
| T01 | Bắt đầu | Nháp | AI tạo dữ liệu câu và nháp lời giải thích [luật chấm đã được xác nhận] | Chị Trang, AI | BR-10, BR-11; UC-10 |
| T02 | Nháp | Chờ duyệt | Gửi lô [lô tối đa 100 câu] | Chị Trang | SR-01; FR-CNT-04 |
| T03 | Chờ duyệt | Đạt | Duyệt [đủ 5 tiêu chí] / lưu người duyệt, ngày duyệt | Thầy Phúc | POL-05; BR-09 |
| T04 | Chờ duyệt | Cần sửa | Duyệt, ghi "Sửa" kèm lý do bắt buộc [chưa đạt; vòng 1, hoặc có lỗi ở câu hỏi, đáp án, hình] | Thầy Phúc | POL-06; FR-CNT-05 |
| T05 | Cần sửa | Chờ duyệt | Gửi duyệt lại. Câu hỏi, đáp án, hình chỉ được sửa cho khớp bản PDF | Chị Trang | POL-06; BRL-05 |
| T06 | Chờ duyệt | Đạt | Duyệt [chưa đạt; vòng ≥ 2, chỉ lỗi ở lời giải thích] / thầy Phúc viết lại lời giải thích, lưu người duyệt, ngày duyệt [Phương án BA, Q-02, Q-03] | Thầy Phúc | POL-06; BRL-07 |
| T08 | Đạt | Trên bản thử | Nhập lên bản thử [lô không còn câu chưa Đạt] | Anh Khôi | BR-08; FR-IMP-01 |
| T09 | Trên bản thử | Công khai | Anh Nam duyệt ra mắt / nhập lên hệ thống thật | Anh Nam, anh Khôi | UC-13; BRD mục 18 |
| T10 | Công khai | Kết thúc | Được thay bằng bản mới khi quy định đổi hoặc khi sửa lỗi [Đề xuất của BA] | Anh Khôi | POL-07; UC-16 |
| T11 | Trên bản thử | Cần sửa | Làm thử [câu có lỗi]. Các câu khác giữ nguyên; khóa chưa công khai [Phương án BA, Q-05] | Thầy Phúc, chị Trang | OI-06 (còn mở); BRD mục 7.1 |
| T12 | Đạt | Chờ duyệt | Nội dung bị sửa sau khi đã "Đạt" [Phương án BA, Q-06] | Chị Trang | BR-08; BRL-06 |
| T13 | Trên bản thử | Cần sửa | Anh Nam không duyệt ra mắt [câu bị nêu lỗi]. Các câu khác giữ nguyên; khóa chưa công khai [Phương án BA, Q-05, Q-08] | Anh Nam, chị Trang | OI-06 (còn mở); BRD mục 7.1 |

Không còn mã T07: chuyển đổi "viết xong lời giải thích" của v0.1 đã được gộp vào T06.

**Kiểm tra tính đầy đủ** ở trạng thái "Chờ duyệt": T03 nhận câu đạt. Câu chưa đạt đi T06 khi vòng ≥ 2 và chỉ lỗi ở lời giải thích, mọi trường hợp còn lại đi T04. Ba điều kiện loại trừ nhau và phủ hết mọi vòng, kể cả vòng 3 trở đi.

## 3. Open Questions

Mọi câu dưới đây vẫn mở. Cột "Phương án BA" là cách làm tạm dùng cho tới khi có xác nhận.

| ID | Câu hỏi | Phương án BA | Lý do | Cần ai xác nhận |
|---|---|---|---|---|
| Q-01 | Tên 6 trạng thái có dễ hiểu và đủ dùng không? | Giữ tên đang đề xuất | Đủ để theo dõi UR-34 | Thầy Phúc, chị Trang |
| Q-02 | Thầy Phúc tự viết lại thì câu thành "Đạt" ngay không? | Có (T06) | Thầy là người chịu trách nhiệm chuyên môn (BRD 5.1) | Thầy Phúc |
| Q-03 | "Sau 2 vòng" (BRL-07) đếm thế nào? | Mỗi lần thầy duyệt là một vòng. Từ vòng 2 trở đi, nếu chỉ lời giải thích chưa đạt thì thầy viết lại. Nếu BRL-07 được hiểu là "sau 2 lần Sửa" thì điều kiện của T06 đổi thành vòng ≥ 3 | Khớp BPMN v0.2 (cổng "Vòng ≥ 2 và lỗi ở lời giải thích?") | Thầy Phúc |
| Q-04 | Vòng 2 trở đi mà lỗi ở câu hỏi, đáp án hoặc hình thì sao? | Quay về "Cần sửa" (T04), sửa cho khớp bản PDF | POL-06 không cho viết lại các phần này | Thầy Phúc |
| Q-05 (OI-06) | Có lỗi khi làm thử, hoặc anh Nam không duyệt ra mắt, thì câu về đâu? | Chỉ câu có lỗi về "Cần sửa" rồi duyệt lại (T11, T13); khóa chưa công khai | Không phải duyệt lại câu đã tốt; mọi câu lên khóa đều "Đạt" (BR-08) | Thầy Phúc, anh Nam (28/12/2026) |
| Q-06 | Câu đã "Đạt" mà bị sửa nội dung thì có duyệt lại không? | Có, về "Chờ duyệt" (T12) | BR-08, BRL-06 | Thầy Phúc |
| Q-07 | Câu bị trả lại từ bản thử thì đếm vòng tiếp hay đếm lại từ 1? | TBD | Nguồn chưa nói | Thầy Phúc |
| Q-08 (OI-06) | Anh Nam không duyệt ra mắt mà không nêu câu nào lỗi (ví dụ tạm dừng hoặc hủy khóa) thì câu ở trạng thái nào? | TBD; tạm thời câu ở lại "Trên bản thử" | BRD mục 7.1 ghi "Khi nào tạm dừng hoặc hủy khóa: TBD" | Anh Nam (28/12/2026) |

## 4. Lịch sử sửa đổi

| Phiên bản | Ngày | Tác giả | Thay đổi |
|---|---|---|---|
| 0.1 | 22/12/2026 | BA Team | Bản đầu, theo SRS v0.2, BRD v0.7, URD v0.2 |
| 0.2 | 26/12/2026 | BA Team | - Sửa lỗ hổng điều kiện: v0.1 không có chuyển đổi cho câu chưa đạt ở vòng 3 trở đi vì lỗi lời giải thích. Nay T04 và T06 loại trừ nhau và phủ hết mọi vòng. <br>- Bỏ trạng thái "Người duyệt viết lại" vì đó là một việc, không phải trạng thái. Việc viết lại thành hành động của T06; T07 được gộp vào T06. <br>- Tách T13 (anh Nam không duyệt ra mắt) khỏi T11 (lỗi khi làm thử), vì v0.1 chỉ ghi trong chữ mà không vẽ. <br>- Thêm điều kiện cho T01 và T08 để khớp BR-11 và FR-IMP-01. <br>- Thêm Q-08 về trường hợp không duyệt mà không nêu câu lỗi. <br>- Cập nhật mã dẫn chiếu theo BRD v0.9, URD v0.3, SRS v0.4. <br>- Thêm mã nguồn PlantUML (`.puml`) để sửa được |
