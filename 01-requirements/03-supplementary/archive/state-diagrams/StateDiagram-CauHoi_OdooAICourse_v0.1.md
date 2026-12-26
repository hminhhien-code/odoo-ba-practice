# Sơ đồ trạng thái: Vòng đời một câu hỏi

**Phiên bản:** 0.1 | **Trạng thái:** Bản nháp, chờ góp ý | **Tác giả:** BA Team | **Ngày:** 22/12/2026

Tài liệu này bổ sung cho SRS v0.2, để đáp ứng UR-34 (xem được trạng thái từng câu và số vòng sửa). Mã BR-, POL-, OI- là của BRD v0.7; UR-, UC- là của URD v0.2; FR-, BRL- là của SRS v0.2.

Tài liệu nguồn chỉ quy định hai kết quả duyệt là "Đạt" và "Sửa". Tên các trạng thái còn lại là đề xuất của BA, cần thầy Phúc và chị Trang xác nhận. Các mục ghi "Phương án BA" là lựa chọn của BA để tiếp tục công việc ngày 22/12/2026, chưa được anh Nam, thầy Phúc hay chị Trang xác nhận.

![Vòng đời một câu hỏi](StateDiagram-CauHoi_OdooAICourse_v0.1.png)

## 1. Các trạng thái

| Trạng thái | Nghĩa | Người đang giữ việc | Học viên thấy? |
|---|---|---|---|
| Nháp | AI đã tạo dữ liệu câu hỏi và nháp lời giải thích; chị Trang đang xem | Chị Trang | Không |
| Chờ duyệt | Câu nằm trong một lô đã gửi cho người duyệt | Thầy Phúc | Không |
| Cần sửa | Người duyệt ghi "Sửa" kèm lý do | Chị Trang | Không |
| Người duyệt viết lại | Vòng 2 mà lời giải thích vẫn chưa đạt | Thầy Phúc | Không |
| Đạt | Đủ 5 tiêu chí của POL-05; có người duyệt và ngày duyệt | Anh Khôi | Không |
| Trên bản thử | Đã nhập lên bản thử để làm thử như học viên | Anh Khôi, thầy Phúc, chị Trang | Không |
| Công khai | Đã ra mắt trên website | Chị Trang (vận hành) | Có |

## 2. Các chuyển đổi

| ID | Từ | Đến | Sự kiện, điều kiện | Ai làm | Căn cứ |
|---|---|---|---|---|---|
| T01 | Bắt đầu | Nháp | Luật chấm đã được xác nhận; AI tạo dữ liệu câu và nháp lời giải thích | Chị Trang, AI | BR-10, BR-11; UC-10 |
| T02 | Nháp | Chờ duyệt | Gửi lô, tối đa 100 câu | Chị Trang | SR-01; FR-CNT-04 |
| T03 | Chờ duyệt | Đạt | Đủ 5 tiêu chí; lưu người duyệt, ngày duyệt | Thầy Phúc | POL-05; BR-09 |
| T04 | Chờ duyệt | Cần sửa | Ghi "Sửa", bắt buộc có lý do. Áp dụng ở vòng 1, và ở mọi vòng nếu lỗi nằm ở câu hỏi, đáp án hoặc hình [Phương án BA, Q-03, Q-04] | Thầy Phúc | POL-06; FR-CNT-05 |
| T05 | Cần sửa | Chờ duyệt | Đã sửa xong. Câu hỏi, đáp án, hình chỉ được sửa cho khớp bản PDF | Chị Trang | POL-06; BRL-05 |
| T06 | Chờ duyệt | Người duyệt viết lại | Vòng 2, lỗi ở lời giải thích [Phương án BA, Q-03] | Thầy Phúc | POL-06; BRL-07 |
| T07 | Người duyệt viết lại | Đạt | Viết xong lời giải thích [Phương án BA, Q-02] | Thầy Phúc | POL-06 |
| T08 | Đạt | Trên bản thử | Chỉ nhập câu "Đạt" | Anh Khôi | BR-08; FR-IMP-01 |
| T09 | Trên bản thử | Công khai | Làm thử xong; sponsor duyệt ra mắt; nhập lên hệ thống thật | Anh Nam, anh Khôi | UC-13; BRD mục 18 |
| T10 | Công khai | Kết thúc | Được thay bằng bản mới khi quy định đổi hoặc khi sửa lỗi [Đề xuất của BA] | Anh Khôi | POL-07; UC-16 |
| T11 | Trên bản thử | Cần sửa | Câu có lỗi khi làm thử, hoặc bị nêu lỗi khi anh Nam không duyệt ra mắt. Các câu khác giữ nguyên; khóa chưa công khai [Phương án BA, Q-05] | Thầy Phúc, chị Trang | OI-06 (còn mở) |
| T12 | Đạt | Chờ duyệt | Nội dung bị sửa sau khi đã "Đạt" [Phương án BA, Q-06] | Chị Trang | BR-08; BRL-06 |

## 3. Open Questions

Mọi câu dưới đây vẫn mở. Cột "Phương án BA" là cách làm tạm dùng cho tới khi có xác nhận.

| ID | Câu hỏi | Phương án BA | Lý do | Cần ai xác nhận |
|---|---|---|---|---|
| Q-01 | Tên 7 trạng thái có dễ hiểu và đủ dùng không? | Giữ tên đang đề xuất | Đủ để theo dõi UR-34 | Thầy Phúc, chị Trang |
| Q-02 | Thầy Phúc tự viết lại thì câu thành "Đạt" ngay không? | Có | Thầy là người chịu trách nhiệm chuyên môn (BRD 5.1) | Thầy Phúc |
| Q-03 | "Sau 2 vòng" đếm thế nào? | Mỗi lần thầy duyệt là một vòng. Vòng 2 chưa đạt thì thầy viết lại | Theo BRL-07 | Thầy Phúc |
| Q-04 | Vòng 2 mà lỗi ở câu hỏi, đáp án hoặc hình thì sao? | Quay về "Cần sửa", sửa cho khớp bản PDF | POL-06 không cho viết lại các phần này | Thầy Phúc |
| Q-05 (OI-06) | Có lỗi khi làm thử, hoặc anh Nam không duyệt ra mắt, thì câu về đâu? | Chỉ câu có lỗi về "Cần sửa" rồi duyệt lại; khóa chưa công khai | Không phải duyệt lại câu đã tốt; mọi câu lên khóa đều "Đạt" (BR-08) | Thầy Phúc, anh Nam (28/12/2026) |
| Q-06 | Câu đã "Đạt" mà bị sửa nội dung thì có duyệt lại không? | Có, về "Chờ duyệt" | BR-08, BRL-06 | Thầy Phúc |
| Q-07 | Câu bị trả lại từ bản thử thì đếm vòng tiếp hay đếm lại từ 1? | TBD | Nguồn chưa nói | Thầy Phúc |

