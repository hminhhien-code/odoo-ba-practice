# Tài liệu Yêu cầu Người dùng (URD): Khóa ôn thi lý thuyết lái xe trên Odoo, có AI hỗ trợ soạn nội dung

**Phiên bản:** 0.3 | **Trạng thái:** Bản nháp, chờ góp ý | **Tác giả:** BA Team | **Ngày:** 2026-12-23 | **Sponsor:** Lê Hoàng Nam

> **Cách đọc.** BRD v0.8 nói **doanh nghiệp cần gì và vì sao**. URD này nói **từng nhóm người dùng cần làm được gì**, theo ngôn ngữ của người dùng. Tài liệu không mô tả màn hình, trường dữ liệu hay cách cài đặt Odoo; các chi tiết đó để cho SRS.
>
> Ký hiệu:
> - `[Cần xác nhận với <người>]`: chưa có người có thẩm quyền xác nhận.
> - `[Giả định: …]`: điều BA tự giả định.
> - `[Cần kiểm chứng]`: chưa thử trên Odoo.
> - `[Phương án BA]`: cách làm tạm do BA chọn ngày 22/12/2026, chưa có người xác nhận.
> - Ưu tiên theo MoSCoW: M = Must, S = Should, C = Could, W = Won't (đợt này).
> - Những yêu cầu phụ thuộc CR-01 (gom một khóa, mở 7 hạng), hiện còn chờ anh Nam duyệt, được ghi rõ ở cột Trạng thái.
> - Những yêu cầu của CR-02 (khóa thu phí, trả bằng chuyển khoản) cũng còn chờ anh Nam duyệt (BRD OI-16). Khóa đầu tiên áp dụng là khóa tiếng Anh Streamline English Departures, chỉ chạy trên bản thử vì vướng bản quyền (BRD R-13).

## 0. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Người duyệt |
|---|---|---|---|---|
| 0.1 | 2026-12-20 | BA Team | Bản đầu tiên, viết từ BRD v0.6 và các tài liệu đầu vào | Chưa duyệt |
| 0.2 | 2026-12-22 | BA Team | - Thêm UR-22 (hiện đúng hình của câu hỏi) để đáp ứng BR-03. <br>- Nâng UC-09, UR-19 từ S lên M cho khớp BR-19. <br>- Ghi phương án BA cho UQ-03, UR-13 và ngoại lệ của UC-12, UC-13 | Chưa duyệt |
| 0.3 | 2026-12-23 | BA Team | Theo CR-02 của BRD v0.8 (khóa thu phí): <br>- Thêm nhóm người dùng NG-08 (kế toán). <br>- Thêm UC-17 (mua khóa thu phí bằng chuyển khoản), UC-18 (xác nhận chuyển khoản, làm hóa đơn). <br>- Thêm UR-23 đến UR-26 (học viên) và UR-42 đến UR-47 (đội ngũ), UQ-09, UQ-10. <br>- Sửa mục 1.2, 2, 4, 9, 10. <br>- Sơ đồ ca sử dụng lên v0.2 (thêm UC-17, UC-18); bản v0.1 ở `archive/use-case/` | Chưa duyệt |

**Nguồn sử dụng**

| ID | Nguồn | Ghi chú |
|---|---|---|
| BRD | `BRD-AI-Course-Authoring-v0.8_VI.md` | Mã BR-, SR-, POL-, OI-, A-, R- trong URD này là mã của BRD |
| S4 | `sponsor-interview.md` (anh Nam) | Phạm vi, báo cáo tuần, quyền sở hữu nội dung |
| S5 | `content-expert-interview.md` (thầy Phúc) | Tiêu chí duyệt, nhu cầu người duyệt và học viên (§5–§8) |
| S6 | `odoo-system-and-pilot-results.md` | Odoo làm được gì; kết quả bản thử |
| S8 | `Danh-gia-gom-hang-va-khoa-tieng-Anh_VI.md` | Cách C: chọn hạng trong một khóa |
| S10 | Xác nhận của anh Nam ngày 20/12/2026 | Khóa lái xe miễn phí; khóa khác có thể thu phí |
| S11 | Câu hỏi của anh Nam và yêu cầu của nhóm dự án ngày 23/12/2026 | Khóa tiếng Anh giá 10.000 đồng, chuyển khoản, kế toán xác nhận thì học viên vào học (CR-02) |
| P | Bản thử `streamline_elearning` ngày 20/12/2026 | Những gì đã chạy được, dùng để đánh dấu "Đã làm được trên bản thử" |
| P2 | Bản thử `streamline_elearning` ngày 23/12/2026 | Chạy thử luồng mua khóa thu phí (đơn S00016, S00019; hóa đơn INV/2026/00001), dùng để đánh dấu trạng thái của UR CR-02 |

## 1. Giới thiệu

### 1.1 Mục đích

Ghi lại nhu cầu của từng nhóm người dùng trong đợt 1, đủ để:
- anh Nam, chị Trang, thầy Phúc, anh Khôi, chị Hà kiểm tra "đúng là chúng tôi cần như vậy";
- viết SRS và kịch bản kiểm thử nghiệm thu từ đó.

### 1.2 Phạm vi

- **Trong phạm vi:** khóa **Ôn thi lý thuyết lái xe** trên website của shop, 7 hạng (A1, A, B1, B, C1, C, D1/D2/D), **miễn phí** (S10). Gồm cả việc học của học viên và việc làm khóa của đội ngũ (soạn có AI hỗ trợ, duyệt, đưa lên, cập nhật, báo cáo).
- **Thêm theo CR-02:** mua khóa thu phí trên website, trả bằng chuyển khoản; kế toán xác nhận đã nhận tiền thì học viên vào học; công ty có hóa đơn và doanh thu của khóa (BRD IS-08, mục 7.5).
- **Ngoài phạm vi:** cổng thanh toán trực tuyến (thẻ, ví điện tử), chứng chỉ hoàn thành, ứng dụng di động riêng, thi thực hành, bảng xếp hạng, email nhắc học (BRD 4.2).

### 1.3 Thuật ngữ

Dùng theo BRD mục 21. Thêm:

| Thuật ngữ | Nghĩa |
|---|---|
| Khách | Người vào website nhưng chưa đăng nhập |
| Bài luyện tập | Bài làm không giới hạn số lần, không tính giờ, hiện đáp án đúng và lời giải thích ngay sau mỗi câu |
| Bài thi thử | Bài theo đúng cấu trúc đề và thời gian của hạng, chấm đạt/trượt khi nộp |
| Bài ôn câu sai | Bài chỉ gồm các câu học viên đã làm sai ở bài luyện tập và bài thi thử |
| Bảng duyệt | Bảng tính thầy Phúc dùng để duyệt từng câu (S5 §8) |
| Khóa thu phí | Khóa phải mua mới vào học được. Khóa đầu tiên: Streamline English Departures, 10.000 đồng (BRD POL-11) |
| Mã đơn | Mã đơn hàng Odoo cấp khi học viên đặt mua (ví dụ S00019). Học viên ghi mã này vào nội dung chuyển khoản để kế toán đối chiếu |

## 2. Các nhóm người dùng

| Mã | Nhóm | Ai | Dùng khi nào, bằng gì | Hiểu biết | Mục tiêu chính |
|---|---|---|---|---|---|
| NG-01 | Khách | Người tìm khóa ôn thi, thường được giáo viên giới thiệu (BRD mục 5) | Điện thoại, lần đầu ghé | Không biết Odoo | Biết khóa có gì, có hạng mình cần không |
| NG-02 | Học viên | Người ôn thi lý thuyết một trong 7 hạng; phần lớn ôn hạng B `[Giả định: theo POL-14]` | Điện thoại, mỗi lần 10–15 phút, nhiều lần mỗi tuần (S5 §8) | Không rành công nghệ `[Giả định]` | Đậu kỳ thi lý thuyết |
| NG-03 | Người làm nội dung | Chị Trang | Máy tính, 20 giờ/tuần | Biết dùng bảng tính và công cụ AI; không biết lập trình | Làm khóa nhanh, không gõ lại |
| NG-04 | Người kiểm duyệt | Thầy Phúc (người duyệt thay: thầy Long, OI-07) | Máy tính, tối đa 10 giờ/tuần, duyệt theo lô | Giáo viên lái xe; dùng được bảng tính | Duyệt nhanh, chắc đúng chuyên môn |
| NG-05 | Quản trị Odoo | Anh Khôi | Máy tính, 8 giờ/tuần | Quản trị Odoo | Đưa nội dung lên an toàn, không đụng dữ liệu shop |
| NG-06 | Chăm sóc khách hàng | Chị Hà | Máy tính, điện thoại, Zalo | Dùng phần bán hàng của Odoo | Trả lời học viên nhanh |
| NG-07 | Sponsor | Anh Nam | 2 giờ/tuần | Quản lý | Quyết định ra mắt; theo dõi kết quả mỗi tuần |
| NG-08 | Kế toán (CR-02) | Chưa xác định người (BRD OI-16) | Máy tính, trong giờ làm việc; xem sao kê ngân hàng | Kế toán; dùng phần hóa đơn của Odoo `[Giả định]` | Xác nhận đúng tiền về, ghi nhận đúng doanh thu và hóa đơn |

## 3. Bối cảnh sử dụng

- **Thiết bị:** học viên dùng trình duyệt trên điện thoại là chính (BR-06). Đội ngũ dùng máy tính.
- **Thời lượng:** một lần học 10–15 phút, nên học viên phải dừng giữa chừng và quay lại được (SR-04).
- **Ngôn ngữ:** tiếng Việt cho mọi thứ học viên nhìn thấy (BRD mục 12).
- **Kết nối:** mạng di động; con số cụ thể về tốc độ để cho SRS.
- **Tài khoản:** học viên tự tạo tài khoản bằng email (DEP-01: máy chủ phải gửi được email).

## 4. Tổng quan ca sử dụng

Sơ đồ ca sử dụng UML (PlantUML, có bản `.png` và `.svg`): `use-case/UseCaseDiagram-HocVien_OdooAICourse_v0.2` (phía học viên, có UC-17) và `use-case/UseCaseDiagram-DoiNgu_OdooAICourse_v0.2` (phía đội ngũ, có UC-18). Sơ đồ dưới đây là bản tóm tắt.

```mermaid
flowchart LR
  K([Khách]) --- U1[UC-01 Xem khóa và các hạng]
  K --- U2[UC-02 Tạo tài khoản, ghi danh]
  H([Học viên]) --- U3[UC-03 Chọn, đổi hạng]
  H --- U4[UC-04 Xem cấu trúc đề của hạng]
  H --- U5[UC-05 Luyện tập]
  H --- U6[UC-06 Thi thử]
  H --- U7[UC-07 Xem kết quả và lời giải thích]
  H --- U8[UC-08 Ôn câu sai]
  H --- U9[UC-09 Xem tiến độ]
  T([Chị Trang]) --- U10[UC-10 Soạn nội dung có AI hỗ trợ]
  P([Thầy Phúc]) --- U11[UC-11 Duyệt câu theo lô]
  KH([Anh Khôi]) --- U12[UC-12 Đưa lên bản thử, làm thử]
  N([Anh Nam]) --- U13[UC-13 Duyệt ra mắt]
  N --- U14[UC-14 Xem báo cáo tuần]
  HA([Chị Hà]) --- U15[UC-15 Trả lời học viên]
  T --- U16[UC-16 Cập nhật khi quy định đổi]
  K --- U17[UC-17 Mua khóa thu phí bằng chuyển khoản]
  H --- U17
  KT([Kế toán]) --- U18[UC-18 Xác nhận chuyển khoản, làm hóa đơn]
```

| UC | Tên | Người dùng chính | Ưu tiên | Bản thử |
|---|---|---|---|---|
| UC-01 | Xem khóa và các hạng | Khách | M | Đã làm được |
| UC-02 | Tạo tài khoản, ghi danh | Khách | M | Ghi danh: làm được. Email tạo tài khoản: chưa (DEP-01) |
| UC-03 | Chọn, đổi hạng | Học viên, khách | M | Đã làm được |
| UC-04 | Xem cấu trúc đề của hạng | Học viên, khách | M | Đã làm được |
| UC-05 | Luyện tập | Học viên | M | Đã làm được |
| UC-06 | Thi thử | Học viên | M | Làm được; tự nộp khi hết giờ chưa thử (A-03) |
| UC-07 | Xem kết quả và lời giải thích | Học viên | M | Đã làm được |
| UC-08 | Ôn câu sai | Học viên | M | Đã làm được |
| UC-09 | Xem tiến độ | Học viên | M | Đã làm được, tính theo hạng |
| UC-10 | Soạn nội dung có AI hỗ trợ | Chị Trang | M | Đã làm một lần cho 600 câu (S6 §5) |
| UC-11 | Duyệt câu theo lô | Thầy Phúc | M | Có mẫu bảng duyệt v0.1, chờ góp ý (DEP-06) |
| UC-12 | Đưa lên bản thử, làm thử | Anh Khôi, thầy Phúc, chị Trang | M | Đã làm được bằng script |
| UC-13 | Duyệt ra mắt | Anh Nam | M | Ngoài hệ thống |
| UC-14 | Xem báo cáo tuần | Anh Nam | S | Chưa làm |
| UC-15 | Trả lời học viên | Chị Hà | M | Ngoài hệ thống |
| UC-16 | Cập nhật khi quy định đổi | Chị Trang, thầy Phúc, anh Khôi | M | Chưa làm |
| UC-17 | Mua khóa thu phí bằng chuyển khoản (CR-02) | Khách, học viên | M | Làm được trên bản thử (P2); trang hướng dẫn chuyển khoản chưa xem trên trình duyệt |
| UC-18 | Xác nhận chuyển khoản, làm hóa đơn (CR-02) | Kế toán | M | Làm được trên bản thử (P2) |

## 5. Mô tả ca sử dụng

### UC-01 Xem khóa và các hạng
- **Người dùng:** khách hoặc học viên. **Kích hoạt:** mở trang khóa học trên website.
- **Luồng chính:**
  1. Người dùng mở trang khóa "Ôn thi lý thuyết lái xe".
  2. Trang cho biết đang xem hạng nào (mặc định B) và loại xe của hạng đó.
  3. Người dùng xem danh sách bài của hạng: cấu trúc đề, luyện tập, ôn câu sai, thi thử.
  4. Người dùng mở được bài xem trước (cấu trúc đề) mà không cần đăng nhập.
- **Ngoại lệ:** khách bấm vào bài cần ghi danh → được mời đăng nhập hoặc tạo tài khoản (UC-02).
- **Kết quả:** người dùng biết khóa miễn phí, có hạng mình cần, và biết phải làm gì tiếp.

### UC-02 Tạo tài khoản, ghi danh
- **Người dùng:** khách. **Điều kiện:** máy chủ gửi được email (DEP-01).
- **Luồng chính:**
  1. Khách bấm tham gia khóa.
  2. Khách tạo tài khoản bằng họ tên, email (và số điện thoại `[Cần xác nhận với anh Nam: có bắt buộc không]`), nhận email để kích hoạt.
  3. Khách quay lại khóa, bấm tham gia; không phải trả tiền, không chờ nhân viên.
  4. Hạng khách đã chọn trước khi đăng nhập được giữ lại sau khi ghi danh.
- **Ngoại lệ:** không nhận được email → lấy lại email hoặc liên hệ chị Hà (UC-15). Quên mật khẩu → tự đặt lại qua email.
- **Kết quả:** học viên đã ghi danh, vào học được ngay.

### UC-03 Chọn, đổi hạng
- **Người dùng:** học viên (khách cũng chọn được, hạng được nhớ trong lần ghé đó).
- **Luồng chính:**
  1. Người dùng thấy hạng hiện tại ở đầu trang khóa.
  2. Bấm "Đổi hạng", chọn một trong 7 hạng; mỗi hạng có mô tả loại xe.
  3. Trang hiện bài và tiến độ của hạng mới.
  4. Lần sau đăng nhập, học viên vẫn ở hạng đã chọn.
- **Quy tắc:** đổi hạng không xóa kết quả của hạng cũ. Bài dùng chung cho mọi hạng (nếu có) hiện ở mọi hạng.
- **Kết quả:** học viên chỉ thấy đúng nội dung của hạng mình thi.

### UC-04 Xem cấu trúc đề của hạng
- **Luồng chính:** học viên mở bài "Cấu trúc đề thi và cách tính điểm" của hạng đang chọn và thấy: số câu, số câu phải đúng, thời gian, số câu theo từng phần, luật câu điểm liệt, cách hiểu phần trăm điểm hiển thị.
- **Quy tắc:** số liệu theo bảng 11.1 của BRD. Có lưu ý cấu trúc đề đổi từ 1/3/2027.

### UC-05 Luyện tập
- **Luồng chính:**
  1. Học viên bắt đầu một lượt luyện tập của hạng đang chọn.
  2. Mỗi lượt rút ngẫu nhiên số câu bằng một đề của hạng, từ bộ câu của hạng (250, 300 hoặc 600 câu).
  3. Sau mỗi câu, học viên thấy ngay đáp án đúng và lời giải thích.
  4. Học viên dừng lúc nào cũng được, và làm lại không giới hạn.
- **Quy tắc:** không tính giờ. Câu điểm liệt được đánh dấu rõ (BR-15, S).

### UC-06 Thi thử
- **Luồng chính:**
  1. Học viên bắt đầu bài thi thử của hạng đang chọn.
  2. Đề được rút theo đúng số câu từng phần, có đúng 1 câu điểm liệt.
  3. Đồng hồ đếm ngược theo thời gian của hạng; học viên chuyển qua lại giữa các câu và sửa câu đã trả lời.
  4. Học viên nộp bài, hoặc bài tự nộp khi hết giờ.
  5. Hệ thống báo đạt hay trượt (UC-07).
- **Quy tắc:** câu bỏ trống tính là sai. Sai câu điểm liệt là trượt dù đủ số câu đúng (POL-02). Không cấp chứng chỉ hay chứng nhận (POL-12).
- **Ngoại lệ:** mất mạng giữa chừng `[Cần kiểm chứng: bài làm dở có được giữ không]`.

### UC-07 Xem kết quả và lời giải thích
- **Luồng chính:** sau khi nộp bài thi thử, học viên thấy: đạt/trượt, số câu đúng trên tổng số câu, có sai câu điểm liệt không, từng câu đúng sai kèm đáp án đúng và lời giải thích.
- **Quy tắc:** phần trăm Odoo hiển thị không bằng tỉ lệ số câu đúng, vì câu điểm liệt nặng điểm hơn (S6 §4). Học viên phải hiểu được kết quả mà không cần tự tính `[Cần xác nhận với thầy Phúc: chỉ hiện "đạt/trượt + số câu đúng" hay hiện cả phần trăm]`.

### UC-08 Ôn câu sai
- **Luồng chính:**
  1. Học viên mở "Ôn lại câu sai" của hạng đang chọn.
  2. Bài gồm mọi câu học viên đã làm sai ở luyện tập và thi thử của hạng đó.
  3. Trả lời đúng thì câu được bỏ khỏi danh sách; sai lại thì câu vẫn còn.
- **Ngoại lệ:** chưa có câu sai nào → báo cho học viên và gợi ý làm luyện tập.

### UC-09 Xem tiến độ
- **Luồng chính:** học viên thấy phần trăm hoàn thành của hạng đang chọn và bài nào đã xong.
- **Quy tắc:** chỉ tính các bài của hạng đang chọn. Học xong các bài của hạng mình là khóa hoàn thành; không cấp chứng chỉ.

### UC-10 Soạn nội dung có AI hỗ trợ
- **Người dùng:** chị Trang. **Điều kiện:** thầy Phúc đã xác nhận văn bản quy định và luật chấm (BR-11).
- **Luồng chính:**
  1. Chị Trang đưa tài liệu gốc công khai (PDF bộ câu hỏi, văn bản quy định) vào công cụ AI.
  2. AI chuyển thành dữ liệu câu hỏi: câu hỏi, đáp án, đáp án đúng, hình, chương, điểm liệt theo hạng.
  3. AI đối chiếu đáp án với bản chính thức và đánh dấu câu nào khớp chắc, câu nào cần người xem kỹ.
  4. AI soạn nháp lời giải thích mới cho từng câu.
  5. Chị Trang xem qua và xuất lô (tối đa 100 câu) sang bảng duyệt.
- **Quy tắc:** không đưa dữ liệu học viên vào AI (POL-09). Không dùng lời giải thích, hình của nguồn chưa được phép (POL-08).

### UC-11 Duyệt câu theo lô
- **Người dùng:** thầy Phúc.
- **Luồng chính:**
  1. Thầy mở bảng duyệt của lô: mỗi câu một dòng gồm số câu, câu hỏi, đáp án, đáp án đúng, hình thu nhỏ, lời giải thích, kết quả máy đối chiếu.
  2. Thầy xem kỹ những câu máy không khẳng định được, và đọc mọi lời giải thích.
  3. Với mỗi câu, thầy ghi "Đạt" hoặc "Sửa", kèm lý do khi "Sửa".
  4. Thầy gửi lại bảng; ngày duyệt và tên người duyệt được lưu.
- **Ngoại lệ:** câu "Sửa" quay lại chị Trang; sau 2 vòng chưa đạt thì thầy tự viết lời giải thích (POL-06). Câu hỏi, đáp án, hình chỉ được sửa cho khớp bản PDF.

### UC-12 Đưa lên bản thử, làm thử
- **Người dùng:** anh Khôi; thầy Phúc và chị Trang làm thử.
- **Luồng chính:** anh Khôi đưa các câu "Đạt" lên bản thử cho đúng hạng; ba người làm thử như học viên ở từng hạng (luyện tập, thi thử, ôn câu sai); lỗi được ghi lại.
- **Quy tắc:** chỉ câu "Đạt" mới được đưa lên (BR-08). Không đụng dữ liệu và đơn hàng của shop (SR-08). Câu có lỗi quay về sửa rồi duyệt lại, các câu khác giữ nguyên `[Phương án BA; OI-06]`.

### UC-13 Duyệt ra mắt
- **Người dùng:** anh Nam. **Luồng chính:** xem kết quả làm thử của UC-12, đồng ý thì khóa (hoặc hạng) được công khai. Không đồng ý thì khóa chưa công khai; các câu được nêu lỗi quay về sửa `[Phương án BA; OI-06]`.

### UC-14 Xem báo cáo tuần
- **Người dùng:** anh Nam; chị Trang lập `[Giả định: A-09]`.
- **Luồng chính:** mỗi tuần anh Nam xem, **tách theo hạng**: số học viên mới, tỉ lệ đạt thi thử, 10 câu bị sai nhiều nhất; và số câu đang chờ duyệt (BR-14).
- **Quy tắc:** báo cáo không hiện tên hay thông tin liên lạc của học viên `[Giả định: tối thiểu dữ liệu cá nhân, chờ OI-10]`.

### UC-15 Trả lời học viên
- **Người dùng:** chị Hà. **Luồng chính:** nhận câu hỏi qua kênh hiện có của shop (điện thoại, Zalo); hướng dẫn tạo tài khoản, ghi danh, chọn và đổi hạng; chuyển câu hỏi chuyên môn hoặc báo lỗi câu hỏi cho chị Trang.
- **Quy tắc:** báo lỗi nội dung từ học viên được ghi lại để tính OBJ-02, OBJ-03.

### UC-16 Cập nhật khi quy định đổi
- **Người dùng:** chị Trang, thầy Phúc, anh Khôi. **Kích hoạt:** có văn bản chính thức mới.
- **Luồng chính:** thầy Phúc xác nhận quy định mới → làm lại UC-10, UC-11, UC-12 cho các hạng bị ảnh hưởng → thông báo cho học viên. Xong trong 10 ngày làm việc (BR-12).
- **Quy tắc:** không gỡ khóa đang mở. Đến hết 28/2/2027 có cả đề cũ và đề mới (BR-13; hạn: OI-01).

### UC-17 Mua khóa thu phí bằng chuyển khoản (CR-02)
- **Người dùng:** khách hoặc học viên chưa ghi danh. **Kích hoạt:** mở trang một khóa thu phí.
- **Luồng chính:**
  1. Người dùng thấy giá khóa ngay trên trang khóa, bấm "Thêm vào giỏ".
  2. Người dùng đăng nhập hoặc tạo tài khoản (UC-02), vào giỏ hàng, bấm thanh toán.
  3. Người dùng chọn "Chuyển khoản ngân hàng". Trang hiện số tiền, số tài khoản, chủ tài khoản, ngân hàng và mã đơn cần ghi vào nội dung chuyển khoản.
  4. Người dùng chuyển khoản bằng ứng dụng ngân hàng của mình.
  5. Người dùng biết đơn đang chờ xác nhận, và được báo khi khóa đã mở (UC-18).
- **Ngoại lệ:**
  - Giỏ có cả sách và khóa học: không được chọn trả tiền khi nhận hàng (COD) cho đơn đó (BRD POL-10).
  - Chuyển thiếu, thừa tiền hoặc quên ghi mã đơn: liên hệ shop; cách xử lý chờ chính sách (BRD POL-13, OI-02).
- **Kết quả:** công ty có đơn hàng đang chờ tiền; học viên **chưa** vào học được cho tới khi kế toán xác nhận.

### UC-18 Xác nhận chuyển khoản, làm hóa đơn (CR-02)
- **Người dùng:** kế toán. **Kích hoạt:** tiền về tài khoản công ty, hoặc tới giờ đối chiếu sao kê trong ngày.
- **Luồng chính:**
  1. Kế toán xem danh sách đơn khóa học đang chờ tiền.
  2. Kế toán đối chiếu sao kê với mã đơn và số tiền.
  3. Kế toán xác nhận đơn. Hệ thống mở khóa cho học viên ngay, không cần ai ghi danh tay.
  4. Kế toán tạo hóa đơn từ đơn và ghi nhận khoản thanh toán vào sổ ngân hàng.
- **Ngoại lệ:**
  - Không thấy tiền về: để đơn chờ; quá bao lâu thì hủy đơn: chờ chính sách (BRD OI-02).
  - Học viên đòi hoàn tiền: kế toán lập hóa đơn điều chỉnh giảm, người vận hành khóa gỡ học viên khỏi khóa (BRD mục 7.5).
- **Quy tắc:** chỉ xác nhận khi tiền đã về đủ (BRD POL-10). Mở khóa trong thời gian SRS quy định (NFR-14).
- **Kết quả:** học viên vào học được; công ty có hóa đơn và doanh thu của khóa (BRD POL-15).

## 6. Yêu cầu người dùng

Mỗi yêu cầu có tiêu chí chấp nhận ở mức người dùng. Tiêu chí chi tiết (dạng Given/When/Then) sẽ viết khi làm backlog.

### 6.1 Học viên và khách

| ID | Yêu cầu | Tiêu chí chấp nhận | UC | Truy vết BRD | Ưu tiên | Trạng thái |
|---|---|---|---|---|---|---|
| UR-01 | Là khách, tôi muốn xem khóa có những hạng nào và mỗi bài là gì mà không cần đăng nhập | Khách mở trang khóa thấy hạng hiện tại, nút đổi hạng, danh sách bài của hạng; mở được bài cấu trúc đề | UC-01 | BR-01, BR-19 | M | Chờ CR-01 |
| UR-02 | Là khách, tôi muốn tự tạo tài khoản và ghi danh miễn phí, không phải chờ ai | Từ lúc bấm tham gia đến lúc vào học không cần nhân viên; không có bước trả tiền | UC-02 | BR-07, POL-11 | M | Giá: đã xác nhận (S10) |
| UR-03 | Là học viên, tôi muốn nhận email để kích hoạt tài khoản và đặt lại mật khẩu | Email đến trong thời gian SRS quy định; liên kết trong email dùng được trên điện thoại | UC-02 | DEP-01, mục 12 | M | Chặn bởi DEP-01 |
| UR-04 | Là học viên, tôi muốn chọn hạng mình thi, mặc định là hạng B | Lần đầu vào khóa thấy hạng B; chọn được 7 hạng; mỗi hạng có mô tả loại xe | UC-03 | BR-19, POL-14 | M | Chờ CR-01 |
| UR-05 | Là học viên, tôi muốn đổi hạng bất cứ lúc nào mà không mất kết quả đã học | Đổi B → A1 → B: tiến độ và câu sai của hạng B còn nguyên | UC-03 | BR-19, SR-09 | M | Chờ CR-01 |
| UR-06 | Là học viên, tôi muốn hệ thống nhớ hạng tôi đã chọn | Đăng xuất rồi đăng nhập lại, kể cả trên máy khác, vẫn ở hạng đã chọn. Hạng chọn trước khi ghi danh được giữ sau khi ghi danh | UC-02, UC-03 | BR-19 | M | Chờ CR-01 |
| UR-07 | Là học viên, tôi chỉ muốn thấy bài của hạng tôi đang học | Danh sách bài, thanh bên trong bài học và nút bài trước/bài sau không có bài của hạng khác | UC-01, UC-03 | BR-19 | M | Chờ CR-01 |
| UR-08 | Là học viên, tôi muốn biết cấu trúc đề và luật đạt của hạng mình | Bài cấu trúc đề của mỗi hạng khớp bảng 11.1 BRD; có lưu ý đề đổi từ 1/3/2027 | UC-04 | BR-02, POL-02 | M | 6 hạng chờ OI-15 |
| UR-09 | Là học viên, tôi muốn luyện tập không giới hạn với bộ câu của hạng mình | Mỗi lượt có câu khác nhau; chỉ có câu thuộc bộ câu của hạng; làm lại không giới hạn | UC-05 | BR-01 | M | Đã làm được trên bản thử |
| UR-10 | Là học viên, tôi muốn thấy đáp án đúng và lời giải thích ngay sau khi trả lời mỗi câu luyện tập | Mỗi câu luyện tập đều có lời giải thích đã duyệt | UC-05 | BR-04, SR-05 | M | Đã làm được; lời giải thích bản bán chưa soạn (POL-08) |
| UR-11 | Là học viên, tôi muốn thi thử đúng như đề thật của hạng mình | Số câu từng phần, thời gian, số câu phải đúng đúng theo hạng; mỗi đề đúng 1 câu điểm liệt | UC-06 | BR-02, POL-02, POL-03 | M | Đã kiểm thử 7 hạng trên bản thử |
| UR-12 | Là học viên, tôi muốn bài thi có đồng hồ đếm ngược và tự nộp khi hết giờ | Hết giờ thì bài được nộp và chấm; câu bỏ trống tính sai | UC-06 | BR-16 | S | Tự nộp: chưa thử (A-03) |
| UR-13 | Là học viên, tôi muốn chuyển qua lại giữa các câu trong bài thi, nhảy thẳng tới một câu | Quay lại sửa câu trước được; có lưới số câu để nhảy `[Cần kiểm chứng: lưới số câu]` | UC-06 | BR-16 | S | Quay lại: làm được. Lưới: để đợt sau `[Phương án BA; OI-SRS-04]` |
| UR-14 | Là học viên, tôi muốn biết vì sao mình đạt hay trượt | Kết quả nêu rõ: đạt/trượt, số câu đúng, có sai câu điểm liệt không | UC-07 | BR-02 | M | Cách hiển thị chờ thầy Phúc (UQ-03) |
| UR-15 | Là học viên, tôi muốn xem lại từng câu bài thi kèm đáp án đúng và lời giải thích sau khi nộp | Mọi câu của bài vừa nộp có đáp án đúng và lời giải thích | UC-07 | BR-04 | M | Đã làm được trên bản thử |
| UR-16 | Là học viên, tôi muốn biết câu nào là câu điểm liệt | Câu điểm liệt được đánh dấu khi luyện tập và khi xem lại bài thi | UC-05, UC-07 | BR-15 | S | Chưa làm; ưu tiên chờ anh Nam |
| UR-17 | Là học viên, tôi muốn ôn riêng những câu tôi đã làm sai | Bài ôn chỉ có câu đã sai; trả lời đúng thì câu ra khỏi danh sách | UC-08 | BR-05 | M | Đã làm được trên bản thử |
| UR-18 | Là học viên, tôi muốn học trên điện thoại, mỗi lần một ít | Mọi ca UC-01 đến UC-09 làm được trên điện thoại; dừng giữa chừng rồi quay lại được | Mọi UC học viên | BR-06, SR-04 | M | Chưa thử trên điện thoại (A-02) |
| UR-19 | Là học viên, tôi muốn thấy tiến độ của hạng mình | Phần trăm chỉ tính bài của hạng đang chọn | UC-09 | BR-19 | M | Đã làm được trên bản thử |
| UR-20 | Là học viên, tôi không muốn nhận giấy chứng nhận dễ bị hiểu nhầm là giấy tờ có giá trị | Đậu thi thử không sinh chứng chỉ, chứng nhận hay email chứng nhận | UC-06, UC-09 | POL-12 | M | Bản thử vẫn cấp (A-05) |
| UR-21 | Là học viên, tôi muốn được báo khi khóa được cập nhật theo quy định mới | Học viên đã ghi danh nhận thông báo trong 10 ngày làm việc kể từ khi có văn bản | UC-16 | BR-12 | M | Kênh thông báo: UQ-05 |
| UR-22 | Là học viên, tôi muốn thấy đúng hình của câu hỏi có hình | Mọi câu có hình trong bộ câu hiện đúng hình của câu đó khi luyện tập, thi thử, xem lại bài và ôn câu sai; đủ rõ trên điện thoại (QE-03) | UC-05, UC-06, UC-07, UC-08 | BR-03 | M | Làm được trên bản thử với hình thử. Hình hợp lệ: OI-05. Chưa thử trên điện thoại |
| UR-23 | Là khách, tôi muốn thấy giá của khóa thu phí trước khi đăng ký hay mua | Trang khóa hiện giá bằng đồng và nút mua, khi chưa đăng nhập | UC-17 | IS-08, POL-11 | M | Làm được trên bản thử (P2). Chờ CR-02 |
| UR-24 | Là học viên, tôi muốn trả tiền khóa học bằng chuyển khoản, biết rõ phải chuyển bao nhiêu, vào đâu, ghi nội dung gì | Bước thanh toán có lựa chọn chuyển khoản; hiện số tiền, số tài khoản, chủ tài khoản, ngân hàng, mã đơn; tất cả bằng tiếng Việt | UC-17 | IS-08, POL-10 | M | Có lựa chọn chuyển khoản: làm được (P2). Trang hướng dẫn chuyển khoản: chưa xem trên trình duyệt. Số tài khoản thật: OI-16 |
| UR-25 | Là học viên, tôi muốn được vào học sớm sau khi đã chuyển tiền, và biết khi nào khóa đã mở | Sau khi chuyển khoản, học viên thấy đơn đang chờ xác nhận; được mở khóa trong thời gian SRS quy định (NFR-14) và được báo khi khóa đã mở | UC-17, UC-18 | IS-08, R-09 | M | Mở khóa khi kế toán xác nhận: làm được (P2). Thông báo: UQ-10, chặn bởi DEP-01 |
| UR-26 | Là học viên, tôi muốn nhận chứng từ cho khoản đã trả | Học viên nhận được hóa đơn của khóa đã mua `[Cần xác nhận với kế toán: hóa đơn điện tử, học viên có cần nhập mã số thuế không]` | UC-18 | POL-15 | S | Chờ BRD OI-17, UQ-09 |

### 6.2 Đội ngũ

| ID | Yêu cầu | Tiêu chí chấp nhận | UC | Truy vết BRD | Ưu tiên | Trạng thái |
|---|---|---|---|---|---|---|
| UR-30 | Là người làm nội dung, tôi không muốn gõ lại câu hỏi và đáp án | 600 câu được chuyển từ tài liệu gốc mà không gõ tay câu nào | UC-10 | BR-10, SR-03 | M | Đã làm một lần (S6 §5) |
| UR-31 | Là người làm nội dung, tôi muốn có bản nháp lời giải thích mới cho từng câu | Mỗi câu có một lời giải thích nháp, không chép từ nguồn chưa được phép | UC-10 | BR-10, POL-08 | M | Chưa làm |
| UR-32 | Là người kiểm duyệt, tôi muốn máy đối chiếu đáp án trước và chỉ ra câu cần xem kỹ | Bảng duyệt có cột kết quả đối chiếu: khớp chắc / cần xem | UC-10, UC-11 | SR-02 | M | Chưa làm |
| UR-33 | Là người kiểm duyệt, tôi muốn duyệt trên một bảng tính, mỗi lô không quá 100 câu | Bảng có các cột ở S5 §8; mỗi câu ghi Đạt/Sửa và lý do | UC-11 | SR-01 | M | Có mẫu v0.1, chờ thầy Phúc góp ý (DEP-06) |
| UR-34 | Là người kiểm duyệt, tôi muốn biết câu nào đã duyệt, câu nào còn chờ, câu nào bị trả lại mấy lần | Xem được trạng thái từng câu và số vòng sửa | UC-11 | BR-09, POL-06 | M | Chưa làm |
| UR-35 | Là sponsor, tôi muốn biết ai duyệt câu nào, ngày nào | Mỗi câu trên khóa truy được người duyệt và ngày duyệt | UC-11 | BR-09 | M | Chưa làm |
| UR-36 | Là quản trị Odoo, tôi muốn chỉ đưa lên những câu đã "Đạt", đúng hạng | Không câu nào chưa Đạt xuất hiện với học viên; mỗi câu nằm đúng bộ câu của hạng | UC-12 | BR-08, BR-01 | M | Script đã có cho dữ liệu thử |
| UR-37 | Là quản trị Odoo, tôi muốn đưa khóa lên hệ thống thật mà không ảnh hưởng shop | Đơn hàng, sản phẩm, khách hàng trước và sau khi đưa lên không đổi | UC-12 | SR-08 | M | Cách làm: BRD mục 18 |
| UR-38 | Là người làm nội dung, tôi muốn sửa một câu một lần cho mọi nơi dùng câu đó | Sửa lời giải thích một câu thì luyện tập, thi thử, ôn câu sai của mọi hạng đều thấy bản mới | UC-16 | BR-12, OBJ-03 | S | **Odoo hiện không làm được**: mỗi bài giữ bản sao riêng (S6 §4). Cần quyết định (UQ-06) |
| UR-39 | Là sponsor, tôi muốn xem báo cáo tuần tách theo hạng | Có đủ các chỉ số của BR-14, tách theo hạng | UC-14 | BR-14, SR-06 | S | Chưa làm |
| UR-40 | Là chăm sóc khách hàng, tôi muốn có hướng dẫn ngắn để trả lời học viên về tài khoản và hạng | Có tài liệu hướng dẫn trước ngày ra mắt | UC-15 | SR-07 | M | Chưa làm; chờ OI-09 |
| UR-41 | Là sponsor, tôi muốn xem kết quả làm thử trước khi đồng ý công khai | Có biên bản làm thử từng hạng trước buổi duyệt | UC-12, UC-13 | BRD 7.1 bước 6–7 | M | — |
| UR-42 | Là sponsor, tôi không muốn học viên vào được khóa thu phí trước khi công ty nhận được tiền | Đơn chọn chuyển khoản không mở khóa cho tới khi kế toán xác nhận; giỏ có khóa học không chọn được COD | UC-17, UC-18 | POL-10 | M | Làm được trên bản thử (P2) |
| UR-43 | Là kế toán, tôi muốn thấy các đơn khóa học đang chờ tiền và đối chiếu được với sao kê | Danh sách đơn chờ có mã đơn, tên học viên, số tiền, ngày đặt; mã đơn trùng với nội dung học viên ghi khi chuyển khoản | UC-18 | IS-08, POL-10 | M | Làm được trên bản thử (P2) |
| UR-44 | Là kế toán, tôi muốn xác nhận một lần là học viên vào học được, không phải ghi danh tay | Xác nhận đơn thì học viên được ghi danh ngay vào khóa đã mua | UC-18 | IS-08 | M | Làm được trên bản thử (P2) |
| UR-45 | Là kế toán, tôi muốn tạo hóa đơn và ghi nhận thanh toán ngay trên đơn khóa học | Từ đơn đã xác nhận tạo được hóa đơn; ghi nhận thanh toán vào sổ ngân hàng; hóa đơn chuyển sang "đã thanh toán" | UC-18 | POL-15 | M | Làm được trên bản thử (P2). Thuế, hóa đơn điện tử: OI-17 |
| UR-46 | Là sponsor, tôi muốn biết doanh thu của từng khóa học, tách khỏi doanh thu bán sách | Xem được doanh thu theo từng khóa; doanh thu khóa học nằm trong sổ sách của công ty | UC-14, UC-18 | POL-15, S11 | S | Doanh thu theo khóa: làm được (P2). Tách tài khoản doanh thu đào tạo: OI-17 |
| UR-47 | Là kế toán, tôi muốn xử lý hoàn tiền mà học viên không còn vào học được | Lập được hóa đơn điều chỉnh giảm; học viên được hoàn tiền thì bị gỡ khỏi khóa | UC-18 | POL-13 | S | Chưa thử. Chính sách hoàn tiền: OI-02 |

## 7. Kỳ vọng chất lượng ở mức người dùng

| ID | Kỳ vọng | Truy vết |
|---|---|---|
| QE-01 | Mọi chữ học viên thấy là tiếng Việt, kể cả nút và thông báo của Odoo | Mục 12 BRD; S6 §6 (còn vài nhãn tiếng Anh) |
| QE-02 | Học viên lần đầu dùng tìm được cách đổi hạng và bắt đầu luyện tập mà không cần hỏi ai `[Giả định: kiểm bằng làm thử với 3–5 người]` | BR-19 |
| QE-03 | Hình câu hỏi đủ rõ trên điện thoại | BR-03, OI-05 |
| QE-04 | Học viên chỉ cung cấp họ tên, email và số điện thoại | Mục 12 BRD |
| QE-05 | Con số về tốc độ tải trang và số người dùng cùng lúc: để cho SRS | — |

## 8. Giả định và câu hỏi mở của URD

Các hạng mục mở của BRD (OI-01 đến OI-18) vẫn áp dụng. Thêm các câu hỏi ở mức người dùng:

| ID | Câu hỏi | Ảnh hưởng | Hỏi ai | Hạn đề xuất |
|---|---|---|---|---|
| UQ-01 | Số điện thoại có bắt buộc khi tạo tài khoản không? | UR-02, QE-04 | Anh Nam | 27/12/2026 |
| UQ-02 | Khách chưa đăng nhập có được làm thử vài câu luyện tập không, hay chỉ xem bài cấu trúc đề? | UR-01 | Anh Nam | 27/12/2026 |
| UQ-03 | Kết quả thi thử hiện "đạt/trượt + số câu đúng" hay hiện cả phần trăm của Odoo? `[Phương án BA: đạt/trượt, số câu đúng, có sai câu điểm liệt không; không hiện phần trăm]` | UR-14 | Thầy Phúc | 28/12/2026 |
| UQ-04 | Học viên có cần xem lịch sử các lần thi thử không? | UC-07 | Thầy Phúc, chị Trang | 28/12/2026 |
| UQ-05 | Thông báo cập nhật cho học viên qua kênh nào: email, thông báo trên khóa, hay Zalo? | UR-21 | Anh Nam, chị Hà | 10/1/2027 |
| UQ-06 | Chấp nhận sửa một câu ở nhiều nơi (giới hạn của Odoo), hay làm công cụ đồng bộ? | UR-38, UC-16 | Anh Nam, anh Khôi | 10/1/2027 |
| UQ-07 | Học viên báo lỗi câu hỏi bằng cách nào: nút trên câu hỏi hay qua chị Hà? | UC-15, OBJ-02 | Chị Trang, chị Hà | 10/1/2027 |
| UQ-08 | Tiến độ cũ của học viên ở 7 khóa riêng trên bản thử có cần chuyển sang khóa gộp không? Trên hệ thống thật chưa có học viên nên chỉ ảnh hưởng bản thử | UC-09 | Anh Khôi | — |
| UQ-09 | Học viên mua khóa có cần hóa đơn không, có cần nhập mã số thuế hay tên công ty không? | UR-26 | Anh Nam, kế toán | Trước khi bán thật |
| UQ-10 | Báo cho học viên "khóa đã mở" bằng kênh nào: email (cần DEP-01), Zalo, hay học viên tự vào xem? | UR-25 | Anh Nam, chị Hà | Trước khi bán thật |

## 9. Truy vết BRD → UR → UC

| BRD | UR | UC |
|---|---|---|
| BR-01 | UR-01, UR-09, UR-36 | UC-01, UC-05, UC-12 |
| BR-02, POL-02, POL-03 | UR-08, UR-11, UR-14 | UC-04, UC-06, UC-07 |
| BR-03 | UR-22, QE-03 | UC-05, UC-06, UC-07, UC-08 |
| BR-04 | UR-10, UR-15 | UC-05, UC-07 |
| BR-05 | UR-17 | UC-08 |
| BR-06 | UR-18 | UC-01 đến UC-09 |
| BR-07 | UR-02, UR-03 | UC-02 |
| BR-08 | UR-36 | UC-12 |
| BR-09 | UR-34, UR-35 | UC-11 |
| BR-10 | UR-30, UR-31, UR-32 | UC-10 |
| BR-11 | (điều kiện của UC-10) | UC-10, UC-16 |
| BR-12, BR-13 | UR-21, UR-38 | UC-16 |
| BR-14 | UR-39 | UC-14 |
| BR-15 | UR-16 | UC-05, UC-07 |
| BR-16 | UR-12, UR-13 | UC-06 |
| BR-19 | UR-04 đến UR-07, UR-19 | UC-01, UC-03, UC-09 |
| POL-12 | UR-20 | UC-06 |
| SR-01, SR-02 | UR-32, UR-33 | UC-10, UC-11 |
| SR-07 | UR-40 | UC-15 |
| SR-08 | UR-37 | UC-12 |
| IS-08, POL-11 (CR-02) | UR-23 | UC-17 |
| POL-10 (CR-02) | UR-24, UR-42, UR-43 | UC-17, UC-18 |
| IS-08, R-09 (CR-02) | UR-25, UR-44 | UC-17, UC-18 |
| POL-15 (CR-02) | UR-26, UR-45, UR-46 | UC-14, UC-18 |
| POL-13 (CR-02) | UR-47 | UC-18 |

## 10. Phê duyệt

| Tên | Vai trò | Phần cần xem | Quyết định | Ngày |
|---|---|---|---|---|
| Phạm Thu Trang | Người làm nội dung | Mục 2, 5, 6.2 | | |
| Nguyễn Văn Phúc | Người kiểm duyệt | UC-04, UC-06, UC-07, UC-11; UQ-03, UQ-04 | | |
| Võ Minh Khôi | Quản trị Odoo | UC-12, UC-16; UR-36 đến UR-38 | | |
| Đỗ Thanh Hà | Chăm sóc khách hàng | UC-02, UC-15; UR-40 | | |
| Lê Hoàng Nam | Sponsor | Toàn bộ; UQ-01, UQ-02, UQ-05, UQ-06, UQ-09, UQ-10 | | |
| Kế toán (chưa xác định) | Kế toán | UC-18; UR-26, UR-42 đến UR-47; UQ-09 | | |
