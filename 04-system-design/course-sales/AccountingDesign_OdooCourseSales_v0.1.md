# Thiết kế hạch toán và thanh toán: Bán sách và khóa học online

| Mục | Giá trị |
|---|---|
| Phiên bản | v0.1 (bản nháp để rà soát) |
| Ngày | 26/12/2026 |
| Người lập | Group1_AIBA03 |
| Người xác nhận về kế toán | TBD (Q-15) |
| Nền tảng | Odoo 20 Community, hệ thống tài khoản Việt Nam có sẵn (`l10n_vn`) |
| Tài liệu liên quan | `BRD_OdooCourseSales_v0.11`, `URD_OdooCourseSales_v0.7`, `ProductBacklog_OdooCourseSales_v0.2` (US-048) |

> Tài khoản kế toán, thuế suất, giá và phí trong tài liệu này là **số mẫu** để hệ thống chạy được. Kế toán trưởng phải xác nhận trước khi dùng thật (mục 7).

## 1. Hệ thống làm được gì

Đơn sách và đơn khóa học dùng chung một giỏ hàng. Khi khách trả tiền, nhận sách hoặc được hoàn tiền, Odoo tự tạo hóa đơn và bút toán. Thanh toán thẻ là giả lập, không có tiền thật.

| Mã | Yêu cầu | Cách làm | Kết quả chạy thử |
|---|---|---|---|
| BR-050 | Hóa đơn và bút toán được tạo tự động cho đơn trên website | Có sẵn, cấu hình | Đạt |
| BR-051 | Doanh thu khóa thu phí được phân bổ theo thời hạn học | Làm mới | Đạt |
| BR-052 | Hóa đơn sách được tạo khi giao sách, hóa đơn khóa học được tạo khi nhận tiền | Làm mới | Đạt |
| BR-053 | Nhân viên xác nhận đã nhận tiền chuyển khoản hoặc COD trên đơn hàng | Làm mới | Đạt |
| BR-054 | Đơn có khóa thu phí không có lựa chọn COD (RULE-36) | Làm mới | Đạt |
| BR-055 | Hoàn riêng toàn bộ tiền khóa học và khóa quyền học (RULE-23, RULE-24) | Làm mới | Đạt |
| BR-056 | Đối soát tiền cổng thanh toán chuyển về, có trừ phí | Làm mới | Đạt |
| BR-057 | Xem bảng cân đối phát sinh theo kỳ | Làm mới, vì bản Community không có | Đạt |

"Đạt" nghĩa là đã chạy đúng trên Odoo 20 với dữ liệu mẫu. 13 bài kiểm thử tự động của module đều đạt.

![Hình 1. Đơn có cả sách và khóa thu phí: không có lựa chọn COD](images/OdooCourseSales_accounting-1-thanh-toan_v0.1.png)

## 2. Quy tắc hạch toán đang chạy

| Mã | Quy tắc | Trạng thái |
|---|---|---|
| RULE-50 | Tiền khóa thu phí ghi vào doanh thu chưa thực hiện (3387) khi xuất hóa đơn. Cuối mỗi tháng chuyển sang doanh thu theo số ngày học, trong 12 tháng. | Đề xuất (Q-45) |
| RULE-51 | Doanh thu sách ghi khi giao sách, cùng lúc với giá vốn. | Đề xuất (Q-56) |
| RULE-52 | Tiền thẻ ghi vào tiền đang chuyển (113), chuyển sang ngân hàng (112) khi đối soát. | Đề xuất (Q-45) |
| RULE-53 | Tiền chuyển khoản và COD ghi thẳng vào ngân hàng khi nhân viên bấm **Đã nhận tiền**. | Đề xuất (Q-45) |
| RULE-54 | Khi hoàn tiền, phần chưa phân bổ được xóa khỏi 3387. Phần đã ghi doanh thu được ghi giảm ở 521. | Đề xuất (Q-45) |
| RULE-55 | Khóa học miễn phí không có hóa đơn và bút toán. | Theo RULE-27 |
| RULE-56 | Mỗi khóa học trên một hóa đơn chỉ được hoàn tiền một lần, đủ số tiền. Hệ thống chặn nếu sai. | Theo RULE-23 |

Số tháng phân bổ và các tài khoản sửa được ở **Hóa đơn > Cấu hình > Cài đặt > Bán sách và khóa học**. Đặt 0 tháng thì toàn bộ doanh thu được ghi ngay khi xuất hóa đơn.

## 3. Bút toán mẫu

Các số dưới đây lấy từ lần chạy thử, giá đã gồm thuế. TK là tài khoản.

### 3.1 Khách mua khóa học 499.000 đ và sách 229.000 đ, phí giao 30.000 đ, trả thẻ

| Bước | Nợ | Có | Số tiền (đ) |
|---|---|---|---|
| Khách trả thẻ | 1131 Tiền đang chuyển | 1311 Phải thu khách hàng | 758.000 |
| Hóa đơn khóa học, ngay khi trả tiền | 1311 | 33871 Doanh thu chưa thực hiện | 453.636 |
|  | 1311 | 33311 Thuế GTGT đầu ra | 45.364 |
| Hóa đơn sách, khi giao | 1311 | 5111 Doanh thu bán sách | 218.095 |
|  | 1311 | 511 Phí giao hàng | 27.778 |
|  | 1311 | 33311 | 13.127 |
| Giá vốn, khi giao | 632 Giá vốn | 156 Hàng hóa | 133.333 |
| Cổng thanh toán chuyển tiền | 112 Ngân hàng | 1131 | 748.000 |
| Phí cổng thanh toán | 6417 Dịch vụ mua ngoài | 1131 | 10.000 |

### 3.2 Phân bổ doanh thu khóa học mua ngày 10/11/2026

| Ngày | Nợ | Có | Số tiền (đ) | Cách tính |
|---|---|---|---|---|
| 30/11/2026 | 33871 | 5113 Doanh thu khóa học | 26.100 | 453.636 × 21 / 365 ngày |
| 31/12/2026 và các tháng sau | 33871 | 5113 | Theo số ngày trong tháng | Odoo tự vào sổ khi đến ngày |

### 3.3 Hoàn tiền khóa học đó ngày 26/12/2026

| Bước | Nợ | Có | Số tiền (đ) |
|---|---|---|---|
| Ghi giảm hóa đơn | 33871 | 1311 | 453.636 |
|  | 33311 | 1311 | 45.364 |
| Giảm doanh thu đã ghi tháng 11 | 521 Giảm trừ doanh thu | 33871 | 26.100 |
| Trả lại tiền | 1311 | 112 | 499.000 |

Sau bước này, 3387 của đơn về 0, các kỳ phân bổ còn lại bị xóa và khách không vào học được nữa.

### 3.4 Chuyển khoản, COD và mua sách nhập kho

| Tình huống | Nợ | Có |
|---|---|---|
| Khách chuyển khoản, nhân viên bấm **Đã nhận tiền** | 112 | 1311, sau đó hóa đơn như mục 3.1 |
| Giao sách COD | 1311 và 632 | 5111, 33311 và 156 |
| Nhận tiền COD từ đơn vị vận chuyển | 112 | 1311 |
| Hóa đơn mua sách của nhà cung cấp | 156, 1331 | 3311 |

## 4. Ai làm gì

| Người dùng | Việc | Màn hình |
|---|---|---|
| Khách hàng | Chọn thẻ, chuyển khoản hoặc COD | Trang thanh toán |
| Nhân viên đơn hàng | Bấm **Đã nhận tiền** khi tiền về; giao sách; lập giấy báo có khi hoàn tiền | Đơn bán hàng, Phiếu giao hàng, Hóa đơn |
| Kế toán | Đối soát cổng thanh toán, xem bảng cân đối phát sinh, sửa tài khoản | Ứng dụng Hóa đơn |

![Hình 2. Đơn chuyển khoản đang chờ nhân viên xác nhận](images/OdooCourseSales_accounting-nv-cho-tien_v0.1.png)

![Hình 3. Bảng cân đối phát sinh](images/OdooCourseSales_accounting-kt-cdps_v0.1.png)

> Với đơn chuyển khoản, nhân viên phải bấm **Đã nhận tiền**, không bấm **Xác nhận**. Nút **Xác nhận** có sẵn của Odoo mở khóa học dù chưa nhận được tiền.

## 5. Quy định liên quan (tra cứu ngày 26/12/2026)

| Chủ đề | Nội dung | Ảnh hưởng |
|---|---|---|
| Chế độ kế toán | [Thông tư 99/2025/TT-BTC](https://luatvietnam.vn/thue-phi-le-phi/diem-moi-cua-thong-tu-99-ve-che-do-ke-toan-doanh-nghiep-565-105064-article.html) thay Thông tư 200 từ 01/01/2026. Doanh nghiệp nhỏ và vừa [vẫn được dùng Thông tư 133](https://newca.vn/thong-tu-133-con-ap-dung-khong). | Q-55 |
| Tài khoản trong Odoo | Mô tả của `l10n_vn` ghi Thông tư 200, nhưng danh sách tài khoản đã theo một số tên mới, ví dụ 112 "Tiền gửi không kỳ hạn" và 215. Chưa đối chiếu từng tài khoản với thông tư. | Kế toán cần rà soát |
| Tài khoản cấp 2 của 511 | Theo [MISA](https://helpact.misa.vn/kb/tong-hop-cac-diem-thay-doi-trong-thong-tu-99-thay-the-thong-tu-200/), Thông tư 99 không bắt buộc cấp 2 cho 511 và 521. Hệ thống mẫu mở 5111 cho sách và 5113 cho khóa học. | Q-45 |
| Thời điểm lập hóa đơn | Theo [bài tóm tắt Nghị định 254/2026/NĐ-CP](https://ketoanleanh.edu.vn/kinh-nghiem-ke-toan/thoi-diem-lap-hoa-don-dien-tu.html): hàng hóa lập khi chuyển giao; dịch vụ thu tiền trước lập khi thu tiền. | Phù hợp với BR-052 |
| Thuế GTGT của sách | [Luật Thuế GTGT 2024](https://thuvienphapluat.vn/hoi-dap-phap-luat/sach-chiu-thue-suat-thue-gtgt-bao-nhieu-phan-tram-tu-ngay-172025-138040593.html): sách giáo khoa, giáo trình, sách khoa học - kỹ thuật và một số loại khác không chịu thuế; sách còn lại 5%. | Q-57 |
| Thuế GTGT của khóa học | [Có thể không chịu thuế hoặc chịu 8% đến 10%](https://taca.com.vn/dao-tao-truc-tuyen-co-chiu-thue-gtgt-khong/), tùy giấy phép giáo dục và cách dạy. Mẫu đang dùng 10%, là mức mặc định của Odoo. | Q-57 |

Phần lớn nguồn trên là bài tóm tắt, không phải văn bản gốc.

## 6. Ngoài phạm vi của v0.1

| Nội dung | Lý do |
|---|---|
| Cổng thanh toán thật | Đã chọn thanh toán giả lập |
| Phát hành hóa đơn điện tử cho cơ quan thuế | Cần nhà cung cấp hóa đơn điện tử. Odoo có sẵn module cho Viettel, chưa thử |
| Bảng cân đối kế toán, báo cáo kết quả kinh doanh theo mẫu, kết chuyển 911 | Bản Community không có các báo cáo này |
| Khớp sao kê ngân hàng tự động | Bản Community không có màn hình này |
| Hết hạn quyền học sau 1 năm | Thuộc US-024. Phần phân bổ doanh thu không phụ thuộc vào story này |

## 7. Câu hỏi mở

Các câu dưới đây dành cho kế toán trưởng. Q-55 đến Q-57 là câu mới.

| Mã | Câu hỏi | Hệ thống mẫu đang dùng |
|---|---|---|
| Q-14 | Hủy đơn mà không hoàn tiền thì xử lý hóa đơn và quyền học thế nào? | Như Odoo có sẵn: khóa học vẫn mở |
| Q-44 | Hóa đơn khóa học có cần địa chỉ của khách không? | Hỏi đủ địa chỉ |
| Q-45 | Khóa học hạch toán vào tài khoản doanh thu và chi phí nào? | 3387, 5113 và 521. Chi phí sản xuất khóa học: TBD |
| Q-55 | Doanh nghiệp áp dụng Thông tư 99 hay Thông tư 133? | Hệ thống tài khoản có sẵn của Odoo |
| Q-56 | Doanh thu khóa học ghi dần 12 tháng hay ghi ngay? Doanh thu sách ghi khi giao có đúng không? | Khóa học ghi dần theo ngày; sách ghi khi giao |
| Q-57 | Thuế suất GTGT của từng loại sách, khóa học và phí giao hàng là bao nhiêu? | Sách 5%, khóa học 10%, phí giao hàng 8% |
