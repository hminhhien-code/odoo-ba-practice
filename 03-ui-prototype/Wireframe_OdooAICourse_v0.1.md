# Wireframe: các màn hình còn thiếu của đợt 1

**Phiên bản:** 0.1 | **Trạng thái:** Bản nháp, chờ góp ý | **Tác giả:** BA Team | **Ngày:** 22/12/2026

Tài liệu này bổ sung cho SRS v0.1. Wireframe chỉ cho biết **màn hình có gì và nằm ở đâu**, không quyết định màu sắc hay kiểu dáng. Số trong vòng tròn trên hình khớp với cột "#" trong bảng.

Chữ trong dấu `[…]` là chỗ hiện dữ liệu thật. Các số như giờ còn lại, 28/30 câu chỉ để minh họa. Bố cục là đề xuất của BA, cần nhóm xác nhận.

| ID | Màn hình | Người dùng | Truy vết |
|---|---|---|---|
| WF-01 | Bảng duyệt câu hỏi | Thầy Phúc, chị Trang | UC-11; UR-32 đến UR-35; FR-CNT-04, 05 |
| WF-02 | Bài thi thử, lưới số câu | Học viên | UC-06; UR-11 đến UR-13; FR-EXM-03 đến 06 |
| WF-03 | Kết quả thi thử, xem lại từng câu | Học viên | UC-07; UR-14 đến UR-16; FR-RES-01 đến 03 |
| WF-04 | Báo cáo tuần | Anh Nam, chị Trang | UC-14; UR-39; FR-RPT-01 đến 05 |

Các màn hình chọn hạng, luyện tập và ôn câu sai đã chạy trên bản thử, nên không vẽ lại.

## WF-01. Bảng duyệt câu hỏi

![WF-01](WF-01-BangDuyet_OdooAICourse_v0.1.png)

| # | Thành phần | Mô tả, quy tắc | Căn cứ |
|---|---|---|---|
| 1 | Thông tin lô | Số lô, ngày gửi, người duyệt. Mỗi lô tối đa 100 câu | SR-01 |
| 2 | Bộ đếm | Tổng, Đạt, Sửa, chưa duyệt; tự tính `[Đề xuất của BA]` | UR-34 |
| 3 | Bộ lọc | Lọc nhanh câu "Cần xem" và câu chưa duyệt `[Đề xuất của BA]` | SR-02 |
| 4 | Mã câu, chương | Mã dạng `GPLX-NNN` | SRS 5.2 |
| 5 | Điểm liệt theo hạng | Ba cột A1/A, B1, ô tô, vì danh sách mỗi nhóm khác nhau | POL-03 |
| 6 | Câu hỏi, phương án, đáp án đúng, hình | Lấy từ bản PDF; ô khóa | POL-01, BRL-05 |
| 7 | Đối chiếu | "Khớp" hoặc "Cần xem" | FR-CNT-02 |
| 8 | Lời giải thích | Bản nháp do AI soạn, chị Trang đã xem | FR-CNT-03 |
| 9 | Kết quả, lý do | Chọn "Đạt" hoặc "Sửa". "Sửa" thì bắt buộc ghi lý do | FR-CNT-05 |
| 10 | Người duyệt, ngày duyệt, vòng | Lưu vết từng câu | BR-09 |
| 11 | Trang "Hướng dẫn" | 5 tiêu chí của POL-05 `[Đề xuất của BA]` | POL-05 |

## WF-02. Bài thi thử và lưới số câu

![WF-02](WF-02-ThiThu-LuoiSoCau_OdooAICourse_v0.1.png)

| # | Thành phần | Mô tả, quy tắc | Căn cứ |
|---|---|---|---|
| 1 | Hạng | Hạng đang thi | BR-19 |
| 2 | Đồng hồ | Đếm ngược theo thời gian của hạng. Hết giờ thì tự nộp | FR-EXM-03, 04 |
| 3 | Vị trí câu | Câu hiện tại trên tổng số câu | FR-EXM-03 |
| 4 | Nút mở lưới | Mở màn hình B | FR-EXM-06 |
| 5 | Câu trước, câu sau | Quay lại và sửa câu đã trả lời được | FR-EXM-05 |
| 6 | Nộp bài | Mở màn hình C | UC-06 |
| 7 | Lưới số câu | Bấm số để tới câu đó; phân biệt câu đã và chưa trả lời. **Odoo không có sẵn, có thể phải viết thêm** | FR-EXM-06, OI-SRS-04 |
| 8 | Xác nhận nộp | Báo số câu chưa trả lời `[Đề xuất của BA]` | BRL-04 |

Màn hình này không đánh dấu câu điểm liệt. UR-16 chỉ yêu cầu đánh dấu khi luyện tập và khi xem lại bài thi.

## WF-03. Kết quả thi thử và xem lại từng câu

![WF-03](WF-03-KetQuaThiThu_OdooAICourse_v0.1.png)

| # | Thành phần | Mô tả, quy tắc | Căn cứ |
|---|---|---|---|
| 1 | Đạt hoặc Trượt | Đạt khi đủ số câu đúng **và** không sai câu điểm liệt | POL-02, FR-EXM-07 |
| 2 | Số câu đúng | Số câu đúng trên tổng, kèm số câu cần đúng. Không hiện phần trăm của Odoo `[Đề xuất của BA, Q-01]` | FR-RES-01, UQ-03 |
| 3 | Câu điểm liệt | Nói rõ có sai câu điểm liệt không | UR-14 |
| 4 | Xem lại từng câu | Mở màn hình C | FR-RES-02 |
| 5 | Ôn lại câu sai | Tới bài ôn của hạng `[Đề xuất của BA]` | UC-08 |
| 6 | Thi lại | Luôn hiện, kể cả khi đã đạt. Odoo đang ẩn nút này sau khi đậu | FR-EXM-09, OI-SRS-02 |
| 7 | Dòng lưu ý | Không có nút tải chứng nhận `[câu chữ: đề xuất của BA]` | POL-12, FR-EXM-08 |
| 8 | Bộ lọc | Chỉ xem câu sai `[Đề xuất của BA]` | — |
| 9 | Nhãn "Câu điểm liệt" | Hiện khi xem lại bài | BR-15, UR-16 |
| 10 | Đáp án đúng | Hiện cạnh phương án học viên đã chọn | FR-RES-02 |
| 11 | Giải thích | Lời giải thích đã duyệt. Không có thì không hiện khung trống | FR-RES-03 |

## WF-04. Báo cáo tuần

![WF-04](WF-04-BaoCaoTuan_OdooAICourse_v0.1.png)

| # | Thành phần | Mô tả, quy tắc | Căn cứ |
|---|---|---|---|
| 1 | Chọn tuần | Thứ Hai đến Chủ nhật | FR-RPT-01 |
| 2 | Lọc hạng | Tất cả hoặc một hạng `[Đề xuất của BA]` | BR-14 |
| 3 | Câu đang chờ duyệt | Lấy từ bảng duyệt | FR-RPT-04 |
| 4 | Bảng theo hạng | Học viên mới; lượt thi đã nộp; lượt đạt; tỉ lệ đạt = lượt đạt ÷ lượt đã nộp | FR-RPT-01, 02 |
| 5 | 10 câu sai nhiều nhất | Theo hạng, tính trên luyện tập và thi thử trong tuần | FR-RPT-03 |
| 6 | Quyền riêng tư | Không hiện thông tin học viên; bỏ qua lượt làm thử của quản trị | FR-RPT-05 |

## Open Questions

| ID | Câu hỏi | Màn hình | Hỏi ai |
|---|---|---|---|
| Q-01 | Kết quả chỉ hiện "đạt/trượt + số câu đúng", hay hiện cả phần trăm? (trùng UQ-03) | WF-03 | Thầy Phúc |
| Q-02 | Lưới số câu có cần trong đợt 1 không, nếu phải viết thêm? (trùng OI-SRS-04) | WF-02 | Anh Nam |
| Q-03 | Báo cáo tuần xem trong Odoo hay là bảng tính gửi đi? (trùng OI-SRS-06) | WF-04 | Anh Nam, chị Trang |
| Q-04 | Bảng duyệt có đủ cột và đúng thứ tự thầy cần chưa? | WF-01 | Thầy Phúc |
| Q-05 | Thầy Phúc sửa thẳng lời giải thích trong bảng được không, hay chỉ ghi lý do? Hiện ô này đang khóa | WF-01 | Thầy Phúc, chị Trang |
