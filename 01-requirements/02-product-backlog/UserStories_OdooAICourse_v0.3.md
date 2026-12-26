# User Stories: Khóa ôn thi lý thuyết lái xe trên Odoo, có AI hỗ trợ soạn nội dung

**Phiên bản:** 0.3 | **Trạng thái:** Bản nháp, chờ góp ý | **Tác giả:** BA Team | **Ngày:** 23/12/2026

> **Cách đọc.** Viết từ BRD v0.8, URD v0.3 và SRS v0.4 (bản v0.2 viết từ BRD v0.7, URD v0.2, SRS v0.2). Mã UR- là của URD; FR-, BRL-, NFR-, OI-SRS- là của SRS; OI-, DEP-, CR- là của BRD; WF- là của tài liệu Wireframe.
> - `[Phương án BA]`: cách làm tạm do BA chọn ngày 22/12/2026, chưa có người xác nhận.
> - Ưu tiên: M = Must, S = Should. Đợt: 1 = ra mắt 31/1/2027; 1b = cập nhật theo đề mới; CR-02 = bán khóa thu phí, chờ anh Nam duyệt, chỉ chạy trên bản thử cho tới khi giải quyết bản quyền (BRD R-13); Sau = chưa xếp đợt.
> - Bản này thay hoàn toàn bản v0.1. **Mã US- được đánh lại**, không dùng lẫn với bản v0.1.

## Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi |
|---|---|---|---|
| 0.1 | 2026-12-20 | BA Team | Bản đầu, viết từ BRD v0.1 cũ. Đã lưu trữ |
| 0.2 | 2026-12-22 | BA Team | Viết lại theo 11 Epic của buổi kick-off. Bỏ story tiếng Anh, bán khóa. Thêm story chọn hạng, ôn câu sai, bảng duyệt |
| 0.3 | 2026-12-23 | BA Team | Thêm Epic E12 "Bán khóa thu phí" theo CR-02 (BRD v0.8, URD v0.3, SRS v0.4): US-042 đến US-051, MSG-04, MSG-05, Q-05. Bản v0.2 đã bỏ story bán khóa vì khóa lái xe miễn phí; story bán khóa nay quay lại cho khóa tiếng Anh thu phí. Cùng ngày: sửa tiêu chí 1 và thêm tiêu chí 4 của US-043, thêm tiêu chí 4 của US-047 cho khách vãng lai mua không đăng nhập (SRS FR-PAY-13, OI-SRS-14) |

## 1. Tổng quan

**51 story:** 40 Must, 11 Should. Trên bản thử: 19 đã chạy, 13 làm được một phần, 19 chưa làm. Trong đó 10 story của E12 (CR-02): 5 đã chạy, 3 làm được một phần, 2 chưa làm. Ước lượng (story point) và thứ tự Sprint: `TBD` (Q-01).

"Đã chạy trên bản thử" chưa phải là xong: nội dung thật chưa được duyệt, và chưa thử trên điện thoại.

| ID | Epic | Story | Ưu tiên | Đợt | Trạng thái | UR |
|---|---|---|---|---|---|---|
| US-001 | E01 | Xem khóa không cần đăng nhập | M | 1 | Đã chạy trên bản thử | UR-01 |
| US-002 | E01 | Chọn hạng mình thi | M | 1 | Đã chạy trên bản thử | UR-04 |
| US-003 | E01 | Đổi hạng mà không mất kết quả | M | 1 | Đã chạy trên bản thử | UR-05 |
| US-004 | E01 | Nhớ hạng đã chọn | M | 1 | Đã chạy trên bản thử | UR-06 |
| US-005 | E01 | Chỉ thấy bài của hạng đang học | M | 1 | Đã chạy trên bản thử | UR-07 |
| US-006 | E01 | Xem cấu trúc đề của hạng | M | 1 | Đã chạy trên bản thử | UR-08 |
| US-007 | E01 | Quản lý hạng và gắn bài vào hạng | M | 1 | Đã chạy trên bản thử | — |
| US-008 | E02 | Tự tạo tài khoản và ghi danh miễn phí | M | 1 | Làm được một phần | UR-02 |
| US-009 | E02 | Nhận email kích hoạt và đặt lại mật khẩu | M | 1 | Chưa làm | UR-03 |
| US-010 | E03 | Luyện tập với bộ câu của hạng | M | 1 | Đã chạy trên bản thử | UR-09 |
| US-011 | E03 | Thấy đáp án và giải thích ngay | M | 1 | Làm được một phần | UR-10 |
| US-012 | E03 | Học trên điện thoại, dừng rồi làm tiếp | M | 1 | Chưa làm | UR-18 |
| US-013 | E03 | Nhận biết câu điểm liệt | S | 1 | Chưa làm | UR-16 |
| US-014 | E04 | Thi thử đúng cấu trúc đề | M | 1 | Đã chạy trên bản thử | UR-11 |
| US-015 | E04 | Chấm đúng luật câu điểm liệt | M | 1 | Đã chạy trên bản thử | UR-11 |
| US-016 | E04 | Đồng hồ và tự nộp khi hết giờ | S | 1 | Làm được một phần | UR-12 |
| US-017 | E04 | Chuyển qua lại giữa các câu | S | 1 | Đã chạy trên bản thử | UR-13 |
| US-018 | E04 | Thi lại không giới hạn | M | 1 | Chưa làm | UR-11 |
| US-019 | E04 | Không cấp chứng nhận | M | 1 | Làm được một phần | UR-20 |
| US-020 | E04 | Nhảy tới câu bất kỳ bằng lưới số câu | S | Sau | Chưa làm | UR-13 |
| US-021 | E05 | Biết vì sao đạt hay trượt | M | 1 | Làm được một phần | UR-14 |
| US-022 | E05 | Xem lại từng câu sau khi nộp | M | 1 | Đã chạy trên bản thử | UR-15 |
| US-023 | E05 | Thấy đúng hình của câu hỏi | M | 1 | Làm được một phần | UR-22 |
| US-024 | E06 | Ôn riêng các câu đã sai | M | 1 | Đã chạy trên bản thử | UR-17 |
| US-025 | E07 | Xem tiến độ của hạng đang học | M | 1 | Đã chạy trên bản thử | UR-19 |
| US-026 | E08 | Chuyển PDF thành dữ liệu câu hỏi | M | 1 | Làm được một phần | UR-30 |
| US-027 | E08 | Máy đối chiếu đáp án trước | M | 1 | Chưa làm | UR-32 |
| US-028 | E08 | Soạn nháp lời giải thích | M | 1 | Chưa làm | UR-31 |
| US-029 | E08 | Xuất lô ra bảng duyệt | M | 1 | Làm được một phần | UR-33 |
| US-030 | E08 | Duyệt từng câu trên bảng duyệt | M | 1 | Làm được một phần | UR-33 |
| US-031 | E08 | Theo dõi trạng thái và số vòng sửa | M | 1 | Chưa làm | UR-34 |
| US-032 | E08 | Tra người duyệt và ngày duyệt | M | 1 | Chưa làm | UR-35 |
| US-033 | E08 | Chỉ nhập câu đã "Đạt" | M | 1 | Làm được một phần | UR-36 |
| US-034 | E09 | Sửa một câu một lần cho mọi nơi | S | 1 | Chưa làm | UR-38 |
| US-035 | E09 | Báo cho học viên khi khóa cập nhật | M | 1b | Chưa làm | UR-21 |
| US-036 | E09 | Thi thử theo cấu trúc đề mới | S | 1b | Chưa làm | UR-11 |
| US-037 | E10 | Xem số liệu tuần theo hạng | S | 1 | Chưa làm | UR-39 |
| US-038 | E10 | Xem 10 câu sai nhiều nhất | S | 1 | Chưa làm | UR-39 |
| US-039 | E11 | Đưa khóa lên hệ thống thật an toàn | M | 1 | Chưa làm | UR-37 |
| US-040 | E11 | Xem kết quả làm thử trước khi duyệt | M | 1 | Chưa làm | UR-41 |
| US-041 | E11 | Có hướng dẫn trả lời học viên | M | 1 | Chưa làm | UR-40 |
| US-042 | E12 | Xem giá khóa thu phí trước khi mua | M | CR-02 | Đã chạy trên bản thử | UR-23 |
| US-043 | E12 | Mua khóa và trả bằng chuyển khoản | M | CR-02 | Làm được một phần | UR-24 |
| US-044 | E12 | Không trả tiền khi nhận hàng cho khóa học | M | CR-02 | Đã chạy trên bản thử | UR-42 |
| US-045 | E12 | Chờ xác nhận, chưa vào học khi chưa nhận tiền | M | CR-02 | Đã chạy trên bản thử | UR-25, UR-42 |
| US-046 | E12 | Kế toán thấy đơn khóa học đang chờ tiền | M | CR-02 | Làm được một phần | UR-43 |
| US-047 | E12 | Xác nhận đơn là học viên vào học | M | CR-02 | Đã chạy trên bản thử | UR-25, UR-44 |
| US-048 | E12 | Tạo hóa đơn và ghi nhận thanh toán | M | CR-02 | Đã chạy trên bản thử | UR-45 |
| US-049 | E12 | Xem doanh thu theo khóa | S | CR-02 | Làm được một phần | UR-46 |
| US-050 | E12 | Hoàn tiền và gỡ học viên khỏi khóa | S | CR-02 | Chưa làm | UR-47 |
| US-051 | E12 | Nhận thông báo mở khóa và hóa đơn | S | CR-02 | Chưa làm | UR-25, UR-26 |

## 2. Chi tiết

### E01. Khóa học và chọn hạng

#### US-001. Xem khóa không cần đăng nhập

**Là** khách, **tôi muốn** xem khóa có những hạng nào và mỗi bài là gì, **để** biết khóa có hạng mình cần trước khi tạo tài khoản.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-01; FR-TRK-01, 05; FR-ENR-04 | Đã chạy trên bản thử | CR-01; UQ-02 |

**Tiêu chí chấp nhận**

1. **Cho trước** khách chưa đăng nhập, **khi** mở trang khóa "Ôn thi lý thuyết lái xe", **thì** thấy hạng đang xem là B, mô tả loại xe, nút "Đổi hạng" và danh sách bài của hạng B.
2. **Cho trước** khách chưa đăng nhập, **khi** mở bài "Cấu trúc đề thi và cách tính điểm", **thì** đọc được bài mà không bị hỏi đăng nhập.
3. **Cho trước** khách chưa đăng nhập, **khi** bấm vào bài luyện tập hoặc bài thi thử, **thì** được mời đăng nhập hoặc tạo tài khoản.

#### US-002. Chọn hạng mình thi

**Là** học viên, **tôi muốn** chọn một trong 7 hạng, mặc định là hạng B, **để** học đúng nội dung của hạng mình thi.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-04; FR-TRK-02, 04, 05 | Đã chạy trên bản thử | CR-01 |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên mới ghi danh, chưa chọn hạng nào, **khi** mở trang khóa, **thì** hạng đang xem là B.
2. **Cho trước** học viên bấm "Đổi hạng", **khi** danh sách mở ra, **thì** thấy đủ 7 hạng A1, A, B1, B, C1, C, D1/D2/D, mỗi hạng có mô tả loại xe.
3. **Cho trước** học viên đang ở hạng B, **khi** chọn hạng A1, **thì** trang khóa mở lại với hạng A1 và danh sách bài của hạng A1.

#### US-003. Đổi hạng mà không mất kết quả

**Là** học viên, **tôi muốn** đổi hạng bất cứ lúc nào, **để** thử hạng khác mà không phải học lại.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-05; FR-TRK-06, 09 | Đã chạy trên bản thử | CR-01 |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên có tiến độ và câu sai ở hạng B, **khi** đổi B sang A1 rồi đổi lại B, **thì** tiến độ và danh sách câu sai của hạng B giống như trước khi đổi.
2. **Cho trước** yêu cầu đổi sang hạng của một khóa khác, **khi** hệ thống nhận yêu cầu, **thì** trả lỗi 404 và hạng đang chọn không đổi.

#### US-004. Nhớ hạng đã chọn

**Là** học viên, **tôi muốn** được nhớ hạng tôi đã chọn, **để** không phải chọn lại mỗi lần vào học.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-06; FR-TRK-04, 06, 07 | Đã chạy trên bản thử | CR-01 |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên đã chọn hạng C1, **khi** đăng xuất rồi đăng nhập lại trên một máy khác, **thì** hạng đang xem là C1.
2. **Cho trước** khách chọn hạng A1 khi chưa đăng nhập, **khi** đăng nhập và ghi danh trong cùng phiên trình duyệt, **thì** hạng đang xem sau khi ghi danh là A1.

#### US-005. Chỉ thấy bài của hạng đang học

**Là** học viên, **tôi muốn** chỉ thấy bài của hạng tôi đang học, **để** không học nhầm bài của hạng khác.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-07; FR-TRK-03, 08 | Đã chạy trên bản thử | CR-01 |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên đang ở hạng A1, **khi** xem danh sách bài, thanh bên của bài học và nút bài trước, bài sau, **thì** chỉ có bài của hạng A1 và bài dùng chung.
2. **Cho trước** một bài không gắn hạng nào, **khi** học viên ở hạng bất kỳ mở khóa, **thì** bài đó hiện trong danh sách.

#### US-006. Xem cấu trúc đề của hạng

**Là** học viên, **tôi muốn** biết cấu trúc đề và luật đạt của hạng mình, **để** chuẩn bị đúng cho kỳ thi.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-08; BRL-01; SRS bảng 4.2 | Đã chạy trên bản thử | OI-15 (6 hạng ngoài B) |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên đang ở hạng B, **khi** mở bài cấu trúc đề, **thì** thấy 30 câu, phải đúng 27, 20 phút, số câu từng phần 8/1/1/1/1/9/9 và luật "sai câu điểm liệt là trượt".
2. **Cho trước** học viên ở mỗi hạng còn lại, **khi** mở bài cấu trúc đề, **thì** số liệu khớp dòng của hạng đó ở bảng 4.2 của SRS.
3. **Cho trước** học viên ở hạng bất kỳ, **khi** đọc bài cấu trúc đề, **thì** thấy lưu ý đề thi đổi từ 1/3/2027.

#### US-007. Quản lý hạng và gắn bài vào hạng

**Là** quản trị Odoo, **tôi muốn** thêm, sửa, sắp xếp hạng và gắn bài vào hạng ngay trên khóa, **để** mở thêm hạng mà không phải tạo khóa mới.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | —; FR-TRK-02, 03, 10, 11 | Đã chạy trên bản thử | CR-01. Story lấy từ SRS, URD chưa có UR tương ứng (Q-04) |

**Tiêu chí chấp nhận**

1. **Cho trước** quản trị Odoo mở thẻ "Lộ trình" của khóa, **khi** thêm một hạng và gắn 2 bài vào hạng đó, **thì** học viên chọn hạng đó thấy 2 bài vừa gắn và các bài dùng chung.
2. **Cho trước** quản trị Odoo đang sửa một bài, **khi** gắn bài với hạng của một khóa khác, **thì** hệ thống báo lỗi và không lưu.
3. **Cho trước** một khóa khác không có hạng nào, **khi** học viên mở khóa đó, **thì** khóa chạy như eLearning gốc, không có nút "Đổi hạng".

### E02. Ghi danh và tài khoản

#### US-008. Tự tạo tài khoản và ghi danh miễn phí

**Là** khách, **tôi muốn** tự tạo tài khoản và ghi danh miễn phí, **để** vào học ngay, không phải chờ ai.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-02; FR-TRK-01; FR-ENR-01, 03, 05 | Làm được một phần | UQ-01 (số điện thoại); OI-02 (ai được ghi danh, thời hạn học) |

**Tiêu chí chấp nhận**

1. **Cho trước** khách chưa có tài khoản, **khi** đăng ký bằng họ tên, email và mật khẩu, **thì** tài khoản được tạo mà không cần nhân viên duyệt.
2. **Cho trước** học viên đã đăng nhập, chưa ghi danh, **khi** bấm nút tham gia khóa một lần, **thì** vào học được ngay; không có giỏ hàng, không có bước trả tiền.
3. **Cho trước** email đã có tài khoản, **khi** khách đăng ký lại bằng email đó, **thì** không tạo tài khoản thứ hai và thấy MSG-01.

#### US-009. Nhận email kích hoạt và đặt lại mật khẩu

**Là** học viên, **tôi muốn** nhận email để kích hoạt tài khoản và đặt lại mật khẩu, **để** tự vào lại được khi quên mật khẩu.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-03; FR-ENR-02; IF-04 | Chưa làm | DEP-01; Q-02 |

**Tiêu chí chấp nhận**

1. **Cho trước** khách vừa đăng ký, **khi** hệ thống gửi email kích hoạt, **thì** email tiếng Việt đến trong `TBD` phút (Q-02).
2. **Cho trước** học viên bấm "Quên mật khẩu" và nhập email của mình, **khi** mở liên kết trong email trên điện thoại, **thì** đặt được mật khẩu mới và đăng nhập được bằng mật khẩu đó.

### E03. Luyện tập

#### US-010. Luyện tập với bộ câu của hạng

**Là** học viên, **tôi muốn** luyện tập không giới hạn với bộ câu của hạng mình, **để** quen với mọi câu có thể gặp.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-09; FR-PRC-01, 02, 04, 05 | Đã chạy trên bản thử | — |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên ở hạng B, **khi** bắt đầu một lượt luyện tập, **thì** lượt có 30 câu, rút ngẫu nhiên theo từng phần từ bộ 600 câu.
2. **Cho trước** học viên ở hạng A1, **khi** bắt đầu một lượt luyện tập, **thì** lượt có 25 câu, mọi câu đều thuộc bộ 250 câu.
3. **Cho trước** học viên vừa xong một lượt, **khi** bắt đầu lượt mới, **thì** làm được ngay; không giới hạn số lượt và không có đồng hồ.

#### US-011. Thấy đáp án và giải thích ngay

**Là** học viên, **tôi muốn** thấy đáp án đúng và lời giải thích ngay sau mỗi câu luyện tập, **để** hiểu vì sao đúng thay vì học thuộc.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-10; FR-PRC-03; FR-RES-03 | Làm được một phần | Lời giải thích mới chưa soạn (POL-08) |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên đang luyện tập, **khi** trả lời một câu, **thì** thấy đáp án đúng và lời giải thích của câu đó trước khi sang câu sau.
2. **Cho trước** một câu bất kỳ trên hệ thống thật, **khi** học viên xem lời giải thích, **thì** lời giải thích là bản đã được duyệt "Đạt", không phải bản lấy từ `sathachlaixe`.

#### US-012. Học trên điện thoại, dừng rồi làm tiếp

**Là** học viên, **tôi muốn** học trên điện thoại mỗi lần một ít và làm tiếp lượt đang dở, **để** tận dụng những lúc rảnh 10–15 phút.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-18; FR-PRC-07; IF-01 | Chưa làm | OI-08 (chưa thử trên điện thoại) |

**Tiêu chí chấp nhận**

1. **Cho trước** điện thoại có màn hình rộng 360 px, dùng Chrome trên Android hoặc Safari trên iOS, **khi** học viên làm lần lượt UC-01 đến UC-09, **thì** làm được hết mà không phải kéo ngang.
2. **Cho trước** học viên đã trả lời 10 câu của một lượt luyện tập, **khi** đóng trình duyệt, sau đó đăng nhập và mở lại bài, **thì** tiếp tục lượt đó, 10 câu đã trả lời còn nguyên.

#### US-013. Nhận biết câu điểm liệt

**Là** học viên, **tôi muốn** biết câu nào là câu điểm liệt, **để** học kỹ các câu này.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| S | 1 | UR-16; FR-PRC-06 | Chưa làm | Ưu tiên BR-15 chờ anh Nam |

**Tiêu chí chấp nhận**

1. **Cho trước** một câu nằm trong danh sách điểm liệt của hạng đang học, **khi** câu hiện trong luyện tập hoặc khi xem lại bài thi, **thì** có nhãn "Câu điểm liệt" cạnh tiêu đề câu.
2. **Cho trước** câu là điểm liệt ở hạng B1 nhưng không phải ở hạng A1, **khi** học viên hạng A1 gặp câu đó, **thì** không có nhãn.
3. **Cho trước** học viên đang làm bài thi thử, chưa nộp, **khi** gặp câu điểm liệt, **thì** không có nhãn.

### E04. Thi thử

#### US-014. Thi thử đúng cấu trúc đề

**Là** học viên, **tôi muốn** thi thử với đề đúng cấu trúc của hạng mình, **để** biết mình đã sẵn sàng thi thật chưa.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-11; FR-EXM-01, 02; FR-IMP-02 | Đã chạy trên bản thử | OI-15 (6 hạng ngoài B) |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên ở hạng B, **khi** bắt đầu bài thi thử, **thì** đề có 30 câu theo phần 8/1/1/1/1/9/9, trong đó có đúng 1 câu điểm liệt.
2. **Cho trước** học viên ở mỗi hạng còn lại, **khi** bắt đầu bài thi thử, **thì** số câu từng phần khớp bảng 4.2 của SRS và có đúng 1 câu điểm liệt.
3. **Cho trước** học viên thi hai lượt liên tiếp, **khi** so hai đề, **thì** câu được rút ngẫu nhiên lại ở lượt sau.

#### US-015. Chấm đúng luật câu điểm liệt

**Là** học viên, **tôi muốn** được chấm đúng luật của kỳ thi thật, **để** không bị bất ngờ khi thi thật.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-11; FR-EXM-07; BRL-02, 03, 04 | Đã chạy trên bản thử | OI-15 (6 hạng ngoài B) |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên hạng B đúng 29/30 câu, câu sai duy nhất là câu điểm liệt, **khi** nộp bài, **thì** kết quả là Trượt.
2. **Cho trước** học viên hạng B đúng 27/30 câu, đúng câu điểm liệt, **khi** nộp bài, **thì** kết quả là Đạt.
3. **Cho trước** học viên hạng B đúng 26/30 câu, đúng câu điểm liệt, **khi** nộp bài, **thì** kết quả là Trượt.
4. **Cho trước** học viên bỏ trống một câu, **khi** nộp bài, **thì** câu đó tính là sai.

#### US-016. Đồng hồ và tự nộp khi hết giờ

**Là** học viên, **tôi muốn** có đồng hồ đếm ngược và bài tự nộp khi hết giờ, **để** tập làm bài đúng thời gian.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| S | 1 | UR-12; FR-EXM-03, 04 | Làm được một phần | A-03 (tự nộp chưa thử) |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên hạng B bắt đầu bài thi, **khi** bài mở ra, **thì** đồng hồ đếm ngược từ 20:00 và hiện "Câu 1 / 30".
2. **Cho trước** học viên hạng B còn 5 câu chưa trả lời, **khi** đồng hồ về 00:00, **thì** bài tự nộp, được chấm, 5 câu đó tính là sai.

#### US-017. Chuyển qua lại giữa các câu

**Là** học viên, **tôi muốn** quay lại câu trước và sửa câu trả lời trước khi nộp, **để** kiểm tra lại bài như khi thi thật.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| S | 1 | UR-13; FR-EXM-05 | Đã chạy trên bản thử | — |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên đang ở câu 12 và đã trả lời câu 11, **khi** bấm "Câu trước", **thì** thấy câu 11 với phương án đã chọn.
2. **Cho trước** học viên đổi phương án của câu 11, **khi** nộp bài, **thì** bài được chấm theo phương án mới.

#### US-018. Thi lại không giới hạn

**Là** học viên, **tôi muốn** thi lại bao nhiêu lần cũng được, kể cả khi đã đạt, **để** luyện cho chắc trước ngày thi.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-11; FR-EXM-09 | Chưa làm | OI-SRS-02 |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên đã có một lượt Đạt, **khi** mở lại bài thi thử, **thì** có nút "Thi lại" và bắt đầu được lượt mới.
2. **Cho trước** học viên đã có một lượt Trượt, **khi** mở lại bài thi thử, **thì** có nút "Thi lại" và bắt đầu được lượt mới.

#### US-019. Không cấp chứng nhận

**Là** học viên, **tôi muốn** không nhận giấy chứng nhận khi đạt bài thi thử, **để** không nhầm đó là giấy tờ có giá trị.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-20; FR-EXM-08; FR-PRC-04; FR-REV-05 | Làm được một phần | OI-SRS-03 |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên đạt bài thi thử, **khi** xem trang kết quả, **thì** không có nút tải chứng nhận.
2. **Cho trước** học viên đạt bài thi thử, **khi** hệ thống xử lý kết quả, **thì** không gửi email chứng nhận, không tạo tệp PDF, không trao huy hiệu.

#### US-020. Nhảy tới câu bất kỳ bằng lưới số câu

**Là** học viên, **tôi muốn** mở lưới số câu và nhảy thẳng tới một câu, **để** tìm nhanh câu còn bỏ trống.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| S | Sau | UR-13; FR-EXM-06 | Chưa làm | OI-SRS-04. Để đợt sau là `[Phương án BA]` |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên đang ở câu 12 của bài thi, **khi** mở lưới và bấm số 25, **thì** màn hình chuyển tới câu 25, các câu đã trả lời không đổi.
2. **Cho trước** học viên đã trả lời 11/30 câu, **khi** mở lưới, **thì** 11 ô có dấu đã trả lời, 19 ô chưa.

### E05. Kết quả và giải thích

#### US-021. Biết vì sao đạt hay trượt

**Là** học viên, **tôi muốn** thấy rõ lý do đạt hay trượt sau khi nộp bài, **để** biết cần ôn phần nào.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-14; FR-RES-01; WF-03 | Làm được một phần | UQ-03. Không hiện phần trăm là `[Phương án BA]` |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên hạng B đúng 28/30 câu và sai câu điểm liệt, **khi** nộp bài, **thì** thấy "Trượt", "Đúng 28/30 câu (cần 27)" và MSG-02.
2. **Cho trước** học viên hạng B đúng 28/30 câu và đúng câu điểm liệt, **khi** nộp bài, **thì** thấy "Đạt" và "Đúng 28/30 câu (cần 27)".
3. **Cho trước** học viên xem trang kết quả, **khi** trang hiện ra, **thì** không có phần trăm điểm của Odoo.

#### US-022. Xem lại từng câu sau khi nộp

**Là** học viên, **tôi muốn** xem lại từng câu kèm đáp án đúng và lời giải thích, **để** học từ lỗi sai.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-15; FR-RES-02, 03 | Đã chạy trên bản thử | — |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên vừa nộp bài thi hạng B, **khi** mở phần xem lại, **thì** thấy đủ 30 câu, mỗi câu có phương án đã chọn, đáp án đúng và lời giải thích.
2. **Cho trước** một câu không có lời giải thích, **khi** học viên xem lại câu đó, **thì** không hiện khung giải thích trống.

#### US-023. Thấy đúng hình của câu hỏi

**Là** học viên, **tôi muốn** thấy đúng hình của những câu có hình, **để** trả lời được câu về biển báo và sa hình.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-22; FR-RES-04; FR-IMP-04 | Làm được một phần | OI-05 (nguồn hình hợp lệ) |

**Tiêu chí chấp nhận**

1. **Cho trước** câu có hình trong bảng duyệt đã "Đạt", **khi** học viên gặp câu đó ở luyện tập, thi thử, xem lại hoặc ôn câu sai, **thì** hình hiện ra là hình gắn với mã câu đó trong bảng duyệt.
2. **Cho trước** màn hình rộng 360 px, **khi** câu có hình hiện ra, **thì** thấy trọn hình mà không phải kéo ngang.
3. **Cho trước** câu không có hình, **khi** câu hiện ra, **thì** không có khung hình trống.

### E06. Ôn câu sai

#### US-024. Ôn riêng các câu đã sai

**Là** học viên, **tôi muốn** ôn riêng những câu tôi đã làm sai, **để** tập trung vào phần còn yếu.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-17; FR-REV-01 đến 06 | Đã chạy trên bản thử | — |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên có 9 câu mà lần trả lời gần nhất là sai ở hạng B, **khi** mở "Ôn lại câu sai" của hạng B, **thì** lượt ôn gồm đúng 9 câu đó.
2. **Cho trước** học viên trả lời đúng 7 trong 9 câu, **khi** mở lại bài ôn, **thì** lượt ôn còn 2 câu.
3. **Cho trước** học viên không còn câu sai, **khi** mở bài ôn, **thì** thấy MSG-03 và nút về bài luyện tập.

### E07. Tiến độ theo hạng

#### US-025. Xem tiến độ của hạng đang học

**Là** học viên, **tôi muốn** thấy tiến độ của riêng hạng mình, **để** biết còn bao nhiêu phải học.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-19; FR-PRG-01 đến 03 | Đã chạy trên bản thử | CR-01 |

**Tiêu chí chấp nhận**

1. **Cho trước** hạng đang học có 4 bài đã đăng và học viên đã xong 1 bài, **khi** mở trang khóa, **thì** tiến độ là 25%.
2. **Cho trước** học viên đổi sang hạng chưa học bài nào, **khi** mở trang khóa, **thì** tiến độ là 0%, trừ khi đã xong bài dùng chung.
3. **Cho trước** học viên đã xong mọi bài của hạng B, **khi** đổi sang hạng khác, **thì** trạng thái ghi danh vẫn là "hoàn thành".

### E08. Soạn, duyệt, nhập nội dung

#### US-026. Chuyển PDF thành dữ liệu câu hỏi

**Là** người làm nội dung, **tôi muốn** chuyển bộ câu hỏi PDF thành dữ liệu mà không gõ tay, **để** làm khóa nhanh và ít lỗi.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-30; FR-CNT-01 | Làm được một phần | Mới làm với nguồn `sathachlaixe` |

**Tiêu chí chấp nhận**

1. **Cho trước** PDF bộ 600 câu chính thức, **khi** chạy bước chuyển dữ liệu, **thì** có 600 câu, mỗi câu có số câu, nội dung, phương án, đáp án đúng, tệp hình (nếu có), chương và cờ điểm liệt theo hạng.
2. **Cho trước** dữ liệu vừa tạo, **khi** đếm câu điểm liệt theo hạng, **thì** A1 và A có 20 câu, B1 có 30 câu, các hạng ô tô có 60 câu.

#### US-027. Máy đối chiếu đáp án trước

**Là** người kiểm duyệt, **tôi muốn** được máy đối chiếu đáp án và chỉ ra câu cần xem kỹ, **để** dành thời gian cho những câu chưa chắc.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-32; FR-CNT-02 | Chưa làm | OI-06 (ai quyết định 43 câu không rõ) |

**Tiêu chí chấp nhận**

1. **Cho trước** câu có đúng một phương án gạch chân trong PDF và trùng với đáp án trong dữ liệu, **khi** chạy đối chiếu, **thì** cột Đối chiếu ghi "Khớp".
2. **Cho trước** câu có nhiều gạch chân, không tìm thấy trong PDF, hoặc lệch đáp án, **khi** chạy đối chiếu, **thì** cột Đối chiếu ghi "Cần xem".

#### US-028. Soạn nháp lời giải thích

**Là** người làm nội dung, **tôi muốn** có bản nháp lời giải thích mới cho từng câu, **để** không phải viết 600 lời giải thích từ đầu.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-31; FR-CNT-03 | Chưa làm | — |

**Tiêu chí chấp nhận**

1. **Cho trước** 600 câu đã có dữ liệu, **khi** chạy bước soạn nháp, **thì** mỗi câu có một lời giải thích nháp, câu ở trạng thái "Nháp".
2. **Cho trước** AI đang soạn nháp, **khi** kiểm tra tài liệu đưa vào, **thì** chỉ có tài liệu công khai; không có dữ liệu học viên và không có lời giải thích của `sathachlaixe`.

#### US-029. Xuất lô ra bảng duyệt

**Là** người làm nội dung, **tôi muốn** xuất câu hỏi thành từng lô theo mẫu bảng duyệt, **để** gửi cho người kiểm duyệt mà không phải chép tay.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-33; FR-CNT-04; WF-01 | Làm được một phần | DEP-06 (mẫu chờ thầy Phúc góp ý) |

**Tiêu chí chấp nhận**

1. **Cho trước** có 250 câu ở trạng thái "Nháp", **khi** xuất bảng duyệt, **thì** có 3 tệp, tệp lớn nhất có 100 câu.
2. **Cho trước** một tệp vừa xuất, **khi** mở bằng Excel hoặc Google Sheets, **thì** các cột đúng thứ tự của mẫu `BangDuyet_OdooAICourse_v0.1.xlsx`.
3. **Cho trước** lô đã gửi, **khi** xem trạng thái, **thì** các câu trong lô là "Chờ duyệt".

#### US-030. Duyệt từng câu trên bảng duyệt

**Là** người kiểm duyệt, **tôi muốn** ghi "Đạt" hoặc "Sửa" cho từng câu trên một bảng tính, **để** duyệt nhanh và không bỏ sót.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-33; FR-CNT-04, 05; WF-01 | Làm được một phần | DEP-06. Tiêu chí 4 là `[Phương án BA]` |

**Tiêu chí chấp nhận**

1. **Cho trước** một câu trong lô, **khi** chọn "Sửa" mà để trống lý do, **thì** cột Kiểm tra ghi "Thiếu lý do".
2. **Cho trước** một câu trong lô, **khi** chọn "Đạt" và điền ngày duyệt, **thì** cột Kiểm tra ghi "Xong".
3. **Cho trước** người kiểm duyệt bấm vào ô câu hỏi, đáp án hoặc hình, **khi** gõ nội dung mới, **thì** bảng không cho sửa.
4. **Cho trước** câu đang ở vòng 2 trở đi và chỉ có lời giải thích chưa đạt, **khi** người kiểm duyệt viết vào cột "Lời giải thích viết lại" và chọn "Đạt", **thì** câu được tính là "Đạt".

#### US-031. Theo dõi trạng thái và số vòng sửa

**Là** người kiểm duyệt, **tôi muốn** biết câu nào đã duyệt, còn chờ, hoặc bị trả lại mấy lần, **để** biết việc còn lại và câu nào cần tự viết.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-34; FR-CNT-05; SRS 4.5 | Chưa làm | Tên trạng thái là `[Phương án BA]`; Q-03 |

**Tiêu chí chấp nhận**

1. **Cho trước** bảng duyệt đã điền, **khi** đọc lại bảng, **thì** mỗi câu có trạng thái theo SRS mục 4.5 và số vòng.
2. **Cho trước** câu bị "Sửa" ở vòng 1 và được gửi lại, **khi** xem câu đó trong lô mới, **thì** cột Vòng ghi 2.
3. **Cho trước** bảng có dòng thiếu kết quả, hoặc "Sửa" mà không có lý do, **khi** đọc lại bảng, **thì** nhận được danh sách mã câu của các dòng đó.

#### US-032. Tra người duyệt và ngày duyệt

**Là** sponsor, **tôi muốn** tra được ai duyệt câu nào, ngày nào, **để** có căn cứ khi học viên báo lỗi.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-35; FR-CNT-05; FR-IMP-03, 07 | Chưa làm | — |

**Tiêu chí chấp nhận**

1. **Cho trước** một câu trên khóa có mã GPLX-NNN, **khi** tra mã câu trên hệ thống, **thì** thấy tên người duyệt và ngày duyệt của lần duyệt gần nhất.
2. **Cho trước** bất kỳ câu nào học viên thấy, **khi** kiểm tra lưu vết, **thì** không có câu nào trống người duyệt hoặc ngày duyệt.

#### US-033. Chỉ nhập câu đã "Đạt"

**Là** quản trị Odoo, **tôi muốn** công cụ nhập chỉ nhận câu đã "Đạt" và đặt đúng hạng, **để** học viên không gặp câu chưa duyệt.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-36; FR-IMP-01, 02, 05 | Làm được một phần | Tiêu chí 3 là `[Phương án BA]` |

**Tiêu chí chấp nhận**

1. **Cho trước** lô có 100 câu, trong đó 1 câu chưa "Đạt", **khi** chạy công cụ nhập, **thì** công cụ dừng, không lưu câu nào và nêu mã câu chưa "Đạt".
2. **Cho trước** lô có 100 câu đều "Đạt", **khi** chạy công cụ nhập, **thì** có báo cáo số câu mỗi bài, số câu điểm liệt, mức đạt và 0 câu lệch với bảng duyệt.
3. **Cho trước** câu có nội dung ở cột "Lời giải thích viết lại", **khi** chạy công cụ nhập, **thì** học viên thấy bản viết lại, không phải bản AI soạn.

### E09. Cập nhật nội dung

#### US-034. Sửa một câu một lần cho mọi nơi

**Là** người làm nội dung, **tôi muốn** sửa một câu một lần cho mọi bài dùng câu đó, **để** không sót bản cũ ở hạng khác.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| S | 1 | UR-38; FR-UPD-01 | Chưa làm | UQ-06 |

**Tiêu chí chấp nhận**

1. **Cho trước** câu GPLX-NNN dùng ở luyện tập và thi thử của nhiều hạng, **khi** áp dụng lời giải thích mới đã duyệt, **thì** mọi bản của câu đó ở mọi hạng hiện lời giải thích mới.
2. **Cho trước** học viên đã có kết quả với câu đó, **khi** áp dụng lời giải thích mới, **thì** kết quả cũ không đổi.

#### US-035. Báo cho học viên khi khóa cập nhật

**Là** học viên, **tôi muốn** được báo khi khóa đổi theo quy định mới, **để** không học nội dung đã cũ.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1b | UR-21; FR-UPD-03 | Chưa làm | UQ-05 (kênh); OI-01 (hạn) |

**Tiêu chí chấp nhận**

1. **Cho trước** có văn bản quy định mới và khóa đã cập nhật xong, **khi** gửi thông báo, **thì** mọi học viên đã ghi danh nhận được thông báo.
2. **Cho trước** ngày có văn bản quy định mới, **khi** tính tới ngày gửi thông báo, **thì** không quá 10 ngày làm việc.

#### US-036. Thi thử theo cấu trúc đề mới

**Là** học viên, **tôi muốn** thi thử được cả đề cũ và đề mới đến hết 28/2/2027, **để** ôn đúng đề của ngày mình thi.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| S | 1b | UR-11; FR-EXM-10; FR-UPD-02 | Chưa làm | OI-01, OI-03, OI-04, OI-SRS-05. Cấu trúc đề mới: `TBD` |

**Tiêu chí chấp nhận**

1. **Cho trước** đề mới của một hạng đã được duyệt, **khi** học viên hạng đó mở mục "Thi thử" trước ngày 1/3/2027, **thì** thấy cả bài theo cấu trúc cũ và bài theo cấu trúc mới.
2. **Cho trước** học viên có kết quả ở bài cũ, **khi** bài mới được thêm vào, **thì** kết quả cũ còn nguyên.

### E10. Báo cáo tuần

#### US-037. Xem số liệu tuần theo hạng

**Là** sponsor, **tôi muốn** xem mỗi tuần số học viên mới, tỉ lệ đạt theo hạng và số câu chờ duyệt, **để** theo dõi khóa và ra quyết định.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| S | 1 | UR-39; FR-RPT-01, 02, 04, 05; WF-04 | Chưa làm | OI-SRS-06; A-09 (người lập) |

**Tiêu chí chấp nhận**

1. **Cho trước** chọn một tuần từ thứ Hai đến Chủ nhật, **khi** mở báo cáo, **thì** mỗi hạng có số học viên mới, số lượt thi thử đã nộp, số lượt đạt và tỉ lệ đạt.
2. **Cho trước** hạng B có 40 lượt đã nộp, 30 lượt đạt, **khi** mở báo cáo, **thì** tỉ lệ đạt của hạng B là 75%.
3. **Cho trước** báo cáo bất kỳ, **khi** mở báo cáo, **thì** không có tên, email, số điện thoại học viên; lượt làm thử của quản trị không được tính.

#### US-038. Xem 10 câu sai nhiều nhất

**Là** sponsor, **tôi muốn** xem 10 câu bị sai nhiều nhất của từng hạng trong tuần, **để** biết nội dung nào cần giải thích rõ hơn.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| S | 1 | UR-39; FR-RPT-03 | Chưa làm | OI-SRS-06 |

**Tiêu chí chấp nhận**

1. **Cho trước** chọn một tuần và một hạng, **khi** mở báo cáo, **thì** thấy tối đa 10 mã câu, xếp từ số lần sai nhiều đến ít, tính trên luyện tập và thi thử.

### E11. Hạ tầng, đưa lên hệ thống thật

#### US-039. Đưa khóa lên hệ thống thật an toàn

**Là** quản trị Odoo, **tôi muốn** đưa khóa lên hệ thống thật mà không ảnh hưởng shop, **để** shop vẫn bán hàng bình thường.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-37; FR-IMP-06; NFR-04, 05 | Chưa làm | DEP-01; OI-05 |

**Tiêu chí chấp nhận**

1. **Cho trước** bản sao lưu vừa tạo ngay trước khi cài, **khi** cài module và nhập nội dung, **thì** số đơn hàng, sản phẩm và khách hàng của shop không đổi do việc cài và nhập.
2. **Cho trước** công cụ nhập đã chạy một lần, **khi** chạy lại với cùng dữ liệu, **thì** không có câu hay bài bị trùng, kết quả của học viên còn nguyên.
3. **Cho trước** nội dung đưa lên hệ thống thật, **khi** kiểm tra nguồn, **thì** không có hình hay lời giải thích lấy từ `sathachlaixe`.

#### US-040. Xem kết quả làm thử trước khi duyệt

**Là** sponsor, **tôi muốn** xem kết quả làm thử từng hạng trước khi đồng ý công khai, **để** quyết định ra mắt có căn cứ.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-41; Ngoài phần mềm (biên bản làm thử) | Chưa làm | OI-06. Tiêu chí 2 là `[Phương án BA]` |

**Tiêu chí chấp nhận**

1. **Cho trước** đã làm thử xong, **khi** sponsor nhận biên bản, **thì** biên bản có kết quả của đủ 7 hạng và danh sách lỗi theo mã câu.
2. **Cho trước** sponsor không đồng ý ra mắt, **khi** ghi quyết định, **thì** khóa chưa công khai; chỉ các câu được nêu lỗi về trạng thái "Cần sửa".

#### US-041. Có hướng dẫn trả lời học viên

**Là** nhân viên chăm sóc khách hàng, **tôi muốn** có hướng dẫn ngắn về tài khoản, ghi danh và đổi hạng, **để** trả lời học viên nhanh và thống nhất.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | 1 | UR-40; Ngoài phần mềm (tài liệu hướng dẫn) | Chưa làm | OI-09 (phỏng vấn 28/12/2026) |

**Tiêu chí chấp nhận**

1. **Cho trước** trước ngày ra mắt, **khi** chị Hà nhận hướng dẫn, **thì** có cách tạo tài khoản, ghi danh, đổi hạng, xử lý khi không nhận được email, và nơi chuyển câu hỏi chuyên môn.

### E12. Bán khóa thu phí (CR-02)

Luồng nghiệp vụ: BRD mục 7.5; ca sử dụng: URD UC-17, UC-18. Khóa đầu tiên: Streamline English Departures, 10.000 đồng. Kết quả chạy thử ngày 23/12/2026 trên `streamline_elearning`: đơn S00016 (đã xong), S00019 (đang chờ), hóa đơn INV/2026/00001.

#### US-042. Xem giá khóa thu phí trước khi mua

**Là** khách, **tôi muốn** thấy giá của khóa thu phí ngay trên trang khóa, **để** quyết định có mua hay không trước khi phải tạo tài khoản.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | CR-02 | UR-23; FR-PAY-01, 02 | Đã chạy trên bản thử | OI-16 (duyệt giá) |

**Tiêu chí chấp nhận**

1. **Cho trước** khách chưa đăng nhập, **khi** mở trang khóa Streamline English Departures, **thì** thấy giá "10.000 ₫" và nút "Thêm vào giỏ".
2. **Cho trước** khóa thu phí đã đăng, **khi** khách mở trang khóa, **thì** trang mở bình thường, không bị lỗi truy cập (sản phẩm của khóa cũng phải được đăng).
3. **Cho trước** học viên đã mua và đã được mở khóa, **khi** mở trang khóa, **thì** vào học được, không bị mời mua lại.

#### US-043. Mua khóa và trả bằng chuyển khoản

**Là** học viên, **tôi muốn** mua khóa và trả bằng chuyển khoản, biết rõ phải chuyển bao nhiêu, vào đâu, ghi nội dung gì, **để** chuyển một lần là đúng.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | CR-02 | UR-24; FR-PAY-03, 13; IF-07 | Làm được một phần: có lựa chọn chuyển khoản; trang hướng dẫn chuyển khoản chưa xem trên trình duyệt; luồng khách vãng lai chưa chạy thử | OI-16 (số tài khoản thật; bản thử dùng số giả định); OI-SRS-14 (khách vãng lai) |

**Tiêu chí chấp nhận**

1. **Cho trước** khách chưa đăng nhập đã thêm khóa vào giỏ, **khi** bấm thanh toán, **thì** được chọn đăng nhập hoặc mua không cần tài khoản (website đặt "Tài khoản khách hàng" = Tùy chọn), và giỏ vẫn còn khóa đã chọn.
2. **Cho trước** học viên ở bước thanh toán, **khi** chọn "Chuyển khoản ngân hàng" và đặt hàng, **thì** thấy số tiền, số tài khoản, chủ tài khoản, ngân hàng, mã đơn cần ghi vào nội dung chuyển khoản, và MSG-04.
3. **Cho trước** học viên đã đặt hàng, **khi** xem lại nội dung chuyển khoản được hướng dẫn, **thì** đó đúng là mã đơn của mình (ví dụ S00019).
4. **Cho trước** khách vãng lai vừa đặt hàng không cần tài khoản, **khi** tới trang cảm ơn, **thì** thấy dòng "khi đơn được thanh toán và xác nhận, bạn sẽ được vào học" và một đường dẫn tạo tài khoản gắn với đơn đó.

#### US-044. Không trả tiền khi nhận hàng cho khóa học

**Là** sponsor, **tôi muốn** khóa học không được trả bằng hình thức trả tiền khi nhận hàng (COD), **để** không ai vào học trước khi công ty nhận tiền.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | CR-02 | UR-42; FR-PAY-04; POL-10 | Đã chạy trên bản thử: 3/3 kiểm thử tự động của `website_sale_slides_no_cod` | Q-05 |

**Tiêu chí chấp nhận**

1. **Cho trước** giỏ chỉ có sách và phương thức giao hàng cho phép COD, **khi** học viên tới bước thanh toán, **thì** thấy cả "Chuyển khoản ngân hàng" và "Thanh toán khi nhận hàng".
2. **Cho trước** giỏ đó có thêm khóa học, **khi** học viên tới bước thanh toán, **thì** chỉ còn "Chuyển khoản ngân hàng".
3. **Cho trước** giỏ chỉ có khóa học, **khi** học viên tới bước thanh toán, **thì** chỉ có "Chuyển khoản ngân hàng".

#### US-045. Chờ xác nhận, chưa vào học khi chưa nhận tiền

**Là** sponsor, **tôi muốn** đơn trả bằng chuyển khoản chưa mở khóa cho tới khi kế toán xác nhận, **để** chỉ người đã trả tiền mới được học.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | CR-02 | UR-25, UR-42; FR-PAY-05 | Đã chạy trên bản thử (đơn S00019) | OI-SRS-13 (chuyển thiếu, thừa, quên mã đơn) |

**Tiêu chí chấp nhận**

1. **Cho trước** học viên vừa đặt hàng bằng chuyển khoản, **khi** hệ thống ghi nhận đơn, **thì** đơn ở trạng thái "Đã gửi báo giá", giao dịch ở trạng thái "Chờ", và học viên chưa được ghi danh.
2. **Cho trước** đơn đang chờ, **khi** học viên mở một bài của khóa, **thì** chưa xem được nội dung bài, chỉ thấy lời mời mua khóa.
3. **Cho trước** đơn đang chờ, **khi** học viên vào trang "Tài khoản của tôi", **thì** thấy đơn của mình đang chờ thanh toán.

#### US-046. Kế toán thấy đơn khóa học đang chờ tiền

**Là** kế toán, **tôi muốn** thấy danh sách đơn khóa học đang chờ tiền, **để** đối chiếu với sao kê ngân hàng.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | CR-02 | UR-43; FR-PAY-03, 05; ROL-KT | Làm được một phần: dữ liệu đơn đúng; chưa thử trên giao diện với tài khoản `ketoan` | OI-16 (kế toán là ai); OI-SRS-11 |

**Tiêu chí chấp nhận**

1. **Cho trước** kế toán đăng nhập, **khi** mở danh sách báo giá trong phần Bán hàng, **thì** thấy các đơn đang chờ, mỗi đơn có mã đơn, tên học viên, số tiền và ngày đặt.
2. **Cho trước** sao kê có một khoản ghi nội dung "S00019", **khi** kế toán tìm theo mã đó, **thì** ra đúng một đơn, cùng số tiền.
3. **Cho trước** có cả đơn sách và đơn khóa học, **khi** kế toán lọc theo sản phẩm khóa học, **thì** chỉ còn đơn khóa học.

#### US-047. Xác nhận đơn là học viên vào học

**Là** kế toán, **tôi muốn** xác nhận đơn một lần là học viên vào học được, **để** không phải ghi danh tay cho từng người.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | CR-02 | UR-25, UR-44; FR-PAY-06, 13; NFR-14 | Đã chạy trên bản thử (đơn S00016, học viên có tài khoản); tiêu chí 4 chưa chạy thử | OI-SRS-11 (ai được xác nhận); OI-SRS-14 |

**Tiêu chí chấp nhận**

1. **Cho trước** tiền của đơn đã về đủ, **khi** kế toán bấm "Xác nhận" trên đơn, **thì** học viên của đơn được ghi danh vào khóa ngay, không cần thao tác nào khác.
2. **Cho trước** đơn đã được xác nhận, **khi** học viên mở một bài của khóa, **thì** xem được nội dung bài.
3. **Cho trước** một đơn bị hủy, **khi** học viên mở khóa, **thì** vẫn chưa được ghi danh.
4. **Cho trước** khách hàng của đơn là khách vãng lai chưa có tài khoản, **khi** kế toán xác nhận đơn, **thì** liên hệ đó được ghi danh, và kế toán cấp quyền portal cho liên hệ đó (Liên hệ → Hành động → Cấp quyền truy cập cổng thông tin) rồi báo cho khách. Odoo không tự làm bước này (OI-SRS-14).

#### US-048. Tạo hóa đơn và ghi nhận thanh toán

**Là** kế toán, **tôi muốn** tạo hóa đơn và ghi nhận thanh toán ngay từ đơn khóa học, **để** doanh thu khóa học vào sổ sách của công ty.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| M | CR-02 | UR-45; FR-PAY-07, 08; POL-15 | Đã chạy trên bản thử (INV/2026/00001) | OI-17 (thuế, hóa đơn điện tử) |

**Tiêu chí chấp nhận**

1. **Cho trước** đơn khóa học đã xác nhận, **khi** kế toán tạo hóa đơn và xác nhận hóa đơn, **thì** bút toán là Nợ 131 Phải thu / Có 511 Doanh thu, đúng số tiền của đơn.
2. **Cho trước** hóa đơn đã xác nhận, **khi** kế toán ghi nhận thanh toán vào sổ Ngân hàng, **thì** hóa đơn chuyển sang "Đã thanh toán".
3. **Cho trước** tài khoản ngân hàng của công ty chưa được đánh dấu tin cậy, **khi** kế toán xác nhận hóa đơn, **thì** hệ thống báo lỗi và không ghi sổ; chỉ quản trị đánh dấu tin cậy được, sau khi đối chiếu số tài khoản thật.

#### US-049. Xem doanh thu theo khóa

**Là** sponsor, **tôi muốn** biết doanh thu của từng khóa học, tách khỏi doanh thu bán sách, **để** biết khóa nào đem lại tiền.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| S | CR-02 | UR-46; FR-PAY-10 | Làm được một phần: doanh thu theo khóa có; tách tài khoản doanh thu đào tạo chưa làm | OI-17 |

**Tiêu chí chấp nhận**

1. **Cho trước** khóa đã bán được một đơn 10.000 đồng, **khi** sponsor mở khóa trong phần quản trị, **thì** thấy doanh thu 10.000 đồng.
2. **Cho trước** kế toán đã chốt tài khoản doanh thu đào tạo (OI-17), **khi** xem báo cáo kế toán, **thì** doanh thu khóa học nằm riêng, không lẫn với doanh thu bán sách.

#### US-050. Hoàn tiền và gỡ học viên khỏi khóa

**Là** kế toán, **tôi muốn** hoàn tiền cho học viên và học viên không còn vào học được, **để** sổ sách và quyền học khớp nhau.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| S | CR-02 | UR-47; FR-PAY-09; POL-13 | Chưa làm | OI-02 (chính sách hoàn tiền) |

**Tiêu chí chấp nhận**

1. **Cho trước** hóa đơn đã thanh toán và được duyệt hoàn tiền, **khi** kế toán lập hóa đơn điều chỉnh giảm từ hóa đơn gốc, **thì** doanh thu của khóa giảm đúng số tiền hoàn.
2. **Cho trước** đã hoàn tiền, **khi** người vận hành khóa gỡ học viên khỏi khóa, **thì** học viên mở bài của khóa không còn xem được nội dung. Odoo không tự gỡ, nên đây là bước làm tay.

#### US-051. Nhận thông báo mở khóa và hóa đơn

**Là** học viên, **tôi muốn** được báo khi khóa đã mở và nhận hóa đơn cho khoản đã trả, **để** biết lúc nào học được và có chứng từ.

| Ưu tiên | Đợt | Truy vết | Trạng thái | Còn mở |
|---|---|---|---|---|
| S | CR-02 | UR-25, UR-26; FR-PAY-11, 12 | Chưa làm | DEP-01 (email); UQ-09, UQ-10; OI-17 |

**Tiêu chí chấp nhận**

1. **Cho trước** kế toán vừa xác nhận đơn, **khi** hệ thống gửi thông báo, **thì** học viên nhận MSG-05 qua kênh đã chọn ở UQ-10.
2. **Cho trước** kế toán đã xuất hóa đơn, **khi** học viên mở đơn trong "Tài khoản của tôi", **thì** xem hoặc tải được hóa đơn; hóa đơn điện tử theo kết luận của OI-17.

## 3. Thông báo

Câu chữ là đề xuất của BA.

| ID | Dùng ở | Nội dung |
|---|---|---|
| MSG-01 | US-008 | Email này đã có tài khoản. Bạn hãy đăng nhập hoặc chọn "Quên mật khẩu". |
| MSG-02 | US-021 | Bạn sai câu điểm liệt, nên bài thi bị trượt dù đủ số câu đúng. |
| MSG-03 | US-024 | Bạn không còn câu sai nào. Hãy luyện tập thêm. |
| MSG-04 | US-043 | Vui lòng chuyển khoản đúng số tiền vào tài khoản dưới đây và ghi mã đơn hàng ở nội dung chuyển khoản. Khóa học được mở ngay sau khi kế toán xác nhận đã nhận tiền, thường trong giờ làm việc cùng ngày. (Đã đặt trên bản thử.) |
| MSG-05 | US-051 | Khóa học [tên khóa] của bạn đã được mở. Bạn vào học tại [đường dẫn khóa]. |

## 4. Truy vết UR → US

| UR | US |
|---|---|
| UR-01 | US-001 |
| UR-02 | US-008 |
| UR-03 | US-009 |
| UR-04 | US-002 |
| UR-05 | US-003 |
| UR-06 | US-004 |
| UR-07 | US-005 |
| UR-08 | US-006 |
| UR-09 | US-010 |
| UR-10 | US-011 |
| UR-11 | US-014, US-015, US-018, US-036 |
| UR-12 | US-016 |
| UR-13 | US-017, US-020 |
| UR-14 | US-021 |
| UR-15 | US-022 |
| UR-16 | US-013 |
| UR-17 | US-024 |
| UR-18 | US-012 |
| UR-19 | US-025 |
| UR-20 | US-019 |
| UR-21 | US-035 |
| UR-22 | US-023 |
| UR-30 | US-026 |
| UR-31 | US-028 |
| UR-32 | US-027 |
| UR-33 | US-029, US-030 |
| UR-34 | US-031 |
| UR-35 | US-032 |
| UR-36 | US-033 |
| UR-37 | US-039 |
| UR-38 | US-034 |
| UR-39 | US-037, US-038 |
| UR-40 | US-041 |
| UR-41 | US-040 |
| UR-23 | US-042 |
| UR-24 | US-043 |
| UR-25 | US-045, US-047, US-051 |
| UR-26 | US-051 |
| UR-42 | US-044, US-045 |
| UR-43 | US-046 |
| UR-44 | US-047 |
| UR-45 | US-048 |
| UR-46 | US-049 |
| UR-47 | US-050 |

## 5. Open Questions

Các mục mở của BRD, URD và SRS vẫn áp dụng; cột "Còn mở" của từng story ghi mục liên quan. Câu hỏi thêm của tài liệu này:

| ID | Câu hỏi | Ảnh hưởng | Hỏi ai |
|---|---|---|---|
| Q-01 | Ước lượng và thứ tự Sprint của từng story? Ai là Product Owner? | Mọi story | Anh Nam, nhóm làm |
| Q-02 | Email phải đến trong bao lâu? URD (UR-03) dẫn sang SRS, nhưng SRS chưa có con số | US-009 | Anh Nam, anh Khôi |
| Q-03 | Câu bị trả lại từ bản thử thì đếm vòng tiếp hay đếm lại từ 1? | US-031 | Thầy Phúc |
| Q-04 | Có thêm một UR cho việc quản lý hạng không? SRS có FR-TRK-11 nhưng URD chưa có UR | US-007 | BA Team |
| Q-05 | Khi giỏ có khóa học, Odoo chỉ ẩn lựa chọn COD mà không nói lý do. Có cần hiện một dòng giải thích cho học viên không? | US-044 | Anh Nam, chị Hà |
