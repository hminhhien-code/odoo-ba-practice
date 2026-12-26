# Tài liệu yêu cầu người dùng (URD): Bán khóa học online

| Mục | Giá trị |
|---|---|
| Phiên bản | v0.6 (bản nháp để rà soát) |
| Ngày | 25/12/2026 |
| Người lập | Group1_AIBA03 |
| Trạng thái | Bản nháp, chưa phê duyệt |
| Căn cứ | `BRD_OdooCourseSales_v0.10`, các quyết định của Group1_AIBA03 ngày 22 và 25/12/2026, và source code: Odoo Community 20.0 cùng bốn module tự viết trong `odoo-ba-practice` |

**Lịch sử thay đổi**

| Phiên bản | Ngày | Nội dung |
|---|---|---|
| v0.1 | 22/12/2026 | Bản nháp đầu tiên |
| v0.2 | 23/12/2026 | Sửa nguyên nhân lỗi 403 ở mục 6: lỗi do module tự viết `website_slides_track`, không phải do Odoo chuẩn, và đã được sửa. Tách quy tắc về số lượt thi thành RULE-33 theo BRD v0.5. |
| v0.3 | 25/12/2026 | Sửa cách phân biệt trial và premium: khách chưa đăng nhập chỉ nhìn thấy khóa trial, khách đã đăng nhập nhìn thấy cả hai. Thêm mục 2.1 và Hình 1 cho luồng khách chưa đăng nhập. Hình 2 bắt đầu từ lúc khách đã đăng nhập. Sửa RULE-28, RULE-40, RULE-41, thêm RULE-34, BR-046. Đóng Q-40, thêm Q-49 và Q-50. |
| v0.4 | 25/12/2026 | Ghi nhận năm quyết định của Group1_AIBA03: khóa trial không hết hạn (RULE-35); không dùng COD cho đơn có khóa thu phí (RULE-36); khách chỉ mua sách không bắt buộc có tài khoản (RULE-37); chặn trang sản phẩm của khóa premium khi chưa đăng nhập (BR-046); hiện lời mời đăng nhập (BR-047). Đóng Q-08, Q-47, Q-49, Q-50. |
| v0.5 | 25/12/2026 | Thêm quy tắc hoàn tiền theo quyết định của Group1_AIBA03: không giới hạn thời gian hoặc điều kiện, nhân viên phê duyệt (RULE-38). Bổ sung các bước hoàn tiền ở mục 3.5 và quyền cần có ở mục 1.3. Group1_AIBA03 xác nhận đơn có cả sách và khóa thu phí không dùng được COD, và lời mời đăng nhập không nêu tên khóa premium. Đóng Q-10a. |
| v0.6 | 25/12/2026 | Ba quyết định của Group1_AIBA03: chuyển khoản tính 1 năm từ ngày nhận được tiền (RULE-22), được hoàn riêng toàn bộ tiền khóa học trong đơn có sách (RULE-23), vẫn xem được chứng chỉ cũ khi quyền học đã đóng (RULE-39). Group1_AIBA03 đồng ý các đề xuất còn lại: thi thử không giới hạn số lượt (RULE-46), bỏ phần địa chỉ ở phase 1 cho đơn chỉ có khóa học (BR-041), đơn vị vận chuyển lấy sách từ kho của doanh nghiệp trong bản giả lập. BR-040 đến BR-044 chuyển thành đã xác nhận. Đóng Q-10b, Q-13, Q-22, Q-41, Q-46; thu hẹp Q-44. |

**Cách đọc tài liệu**

- Mã BR-001 đến BR-032, RULE-01 đến RULE-39 và Q-01 đến Q-30 giữ nguyên ý nghĩa như trong BRD. Mã mới của URD bắt đầu từ BR-040, RULE-40 và Q-40.
- Cột "Trạng thái" dùng bốn từ sau.

| Trạng thái | Ý nghĩa |
|---|---|
| **Có sẵn** | Odoo 20 hoặc module tự viết đã làm được |
| **Cấu hình** | Không cần viết code, chỉ cần thiết lập |
| **Cần làm thêm** | Chưa có trong source code, phải viết mới |
| **Giả lập** | Dùng dữ liệu mẫu, không kết nối hệ thống thật |

## 1. Tổng quan yêu cầu

### 1.1 Mục đích và phạm vi

Doanh nghiệp đang bán sách trực tuyến và muốn bán **khóa học online như một loại hàng hóa mới**. Khóa học nằm trên cùng website, cùng giỏ hàng và cùng danh sách đơn hàng với sách.

| Lĩnh vực | Trong phạm vi | Ngoài phạm vi |
|---|---|---|
| Hàng hóa | Loại hàng hóa mới: khóa học online, có hai loại là trial và premium | Thay đổi cách bán sách (Q-18) |
| Hành trình khách hàng | Từ lúc vào website chưa đăng nhập đến lúc hoàn thành khóa học | Ứng dụng di động |
| Quản trị | Khóa học, bài học, câu hỏi, mức phí, thời hạn học | Mua suất học cho người khác, nhiều gói giá cho một khóa |
| Quyền học | Hết hạn sau 1 năm, đăng ký lại, mua lại, khóa khi hoàn tiền | Gia hạn sớm khi còn hạn, kèm giảm giá và cộng dồn thời gian |
| ERP | **Giả lập** CRM, thanh toán, hóa đơn, kế toán, kho, nhà cung cấp, giao hàng | Kết nối ERP, ngân hàng, nhà cung cấp hoặc đơn vị vận chuyển thật |

**Vì sao phải giả lập ERP:** doanh nghiệp chưa có hệ thống ERP thực sự. Phần giả lập giúp chạy và kiểm tra trọn hành trình. Sau này có thể thay bằng ERP thật mà không phải đổi màn hình khóa học.

### 1.2 Giai đoạn

| Giai đoạn | Mức phí | Thanh toán |
|---|---|---|
| Phase 1 | Mọi khóa học miễn phí (mức phí = 0) | Không có bước thanh toán |
| Giai đoạn thu phí | Đặt riêng cho từng khóa | Thẻ, chuyển khoản hoặc COD qua thanh toán giả lập. Đơn có khóa thu phí không dùng được COD (RULE-36). |

### 1.3 Đối tượng người dùng

| Người dùng | Công việc chính | Quyền trong Odoo |
|---|---|---|
| **Khách hàng**, chưa đăng nhập | Chỉ nhìn thấy và xem khóa trial; đăng nhập hoặc tạo tài khoản | Khách vãng lai (public) |
| **Khách hàng**, đã đăng nhập | Nhìn thấy cả khóa trial và premium; mua khóa premium, học, luyện tập, thi thử, đăng ký lại | Người dùng portal |
| **Nhân viên quản lý đơn hàng** | Theo dõi đơn, xác nhận chuyển khoản, hủy đơn, phê duyệt và thực hiện hoàn tiền toàn bộ | Sales: xem mọi đơn hàng. Thêm quyền Invoicing để tạo credit note |
| **Quản trị viên** | Tạo và cập nhật khóa học, câu hỏi, mức phí, thiết lập | Quản lý eLearning, quyền Survey và Website |

### 1.4 Bối cảnh nghiệp vụ (giả thiết của Group1_AIBA03)

- Doanh nghiệp có kho sách tại trụ sở và kết nối với các nhà cung cấp để hiển thị sách.
- Khách thanh toán bằng thẻ, chuyển khoản hoặc COD. COD không áp dụng cho đơn có khóa thu phí.
- Sách được giao đến địa chỉ khách chọn qua đơn vị vận chuyển.
- Doanh thu và chi phí được hạch toán vào các module của ERP.

Khóa học không có tồn kho và không cần giao hàng. Vì vậy đơn chỉ có khóa học sẽ bỏ qua bước giao hàng.

### 1.5 Trả lời: phí bằng 0 có bỏ qua bước thanh toán không?

**Có, khi tổng cả đơn hàng bằng 0.** Chúng tôi đã đặt thử một khóa phí 0 trên Odoo 20: trang cuối không hiện phương thức thanh toán, khách chỉ bấm xác nhận, không có giao dịch thanh toán nào được tạo và khóa học mở ngay.

| Trường hợp | Có phải thanh toán không? | Khóa học mở khi nào? |
|---|---|---|
| Đơn chỉ có khóa phí 0 | Không | Ngay khi bấm xác nhận |
| Khóa phí 0 đi cùng sách hoặc khóa có phí | Có, vì hệ thống xét **tổng đơn** | Khi đơn được xác nhận |
| Khóa có phí được giảm 100% bằng mã giảm giá | Không, theo source code (chưa chạy thử) | Ngay khi bấm xác nhận |

Ba điểm cần lưu ý:

- Mức phí nằm ở ô **Giá bán** của sản phẩm gắn với khóa học. Đổi từ 0 sang số khác là bước thanh toán tự hiện ra, không cần sửa code.
- Khách đã đăng nhập vẫn đi qua giỏ hàng và nhập địa chỉ. Chỉ bước chọn phương thức thanh toán được bỏ.
- Đơn 0 đồng không tự tạo hóa đơn.

## 2. Flow chọn, mua, học và hoàn thành khóa học

### 2.1 Khách chưa đăng nhập

Khóa học có hai loại: **trial** và **premium**. Trạng thái đăng nhập quyết định khách nhìn thấy loại nào.

| Khách hàng có thể | Chưa đăng nhập | Đã đăng nhập |
|---|---|---|
| Nhìn thấy khóa **trial** trong danh sách và tìm kiếm | Có | Có |
| Nhìn thấy khóa **premium** trong danh sách và tìm kiếm | **Không** | Có |
| Mở bài học của khóa trial | Có | Có |
| Lưu tiến độ, nộp trắc nghiệm của khóa trial | Không, phải đăng nhập | Có, sau khi bấm Tham gia khóa học |
| Mở link trực tiếp của khóa premium | Được chuyển đến trang đăng nhập | Có |
| Mua khóa premium | Không, phải đăng nhập | Có |

![Hình 1. Luồng của khách chưa đăng nhập](images/OdooCourseSales_urd-anonymous-flow_v0.4.png)

Danh sách khóa học có lời mời "Đăng nhập để xem khóa premium" (BR-047). Khách chỉ mua sách thì không cần tài khoản (RULE-37).

Khách đến trang đăng nhập từ link của khóa premium thì sau khi đăng nhập sẽ quay lại đúng khóa học đó.

### 2.2 Khách đã đăng nhập chọn và mua khóa học

![Hình 2. Chọn và mua khóa học sau khi đăng nhập](images/OdooCourseSales_urd-buy-flow_v0.6.png)

### 2.3 Từ khi vào học đến khi hoàn thành khóa học

Luyện tập (8), ôn lại câu sai (10) và thi thử (12) là các bài trong khóa học. Khách có thể mở theo thứ tự bất kỳ.

![Hình 3. Học, luyện tập, thi thử và hoàn thành](images/OdooCourseSales_urd-learn-flow_v0.6.png)

### 2.4 Khi quyền học hết hạn

Flow này áp dụng cho khóa premium, kể cả khi khóa đó miễn phí. Khóa trial không hết hạn (RULE-35).

Hoàn tiền toàn bộ khóa học cũng đóng quyền học như bước 4, nhưng chưa cần chờ hết 1 năm. Sau bước 4, khách không học tiếp được nhưng vẫn xem được chứng chỉ cũ (RULE-39).

Khách thấy ngày hết hạn và được nhắc trước khi hết hạn (BR-013, cần làm thêm). Nhắc trước bao lâu: TBD (Q-30).

![Hình 4. Hết hạn, đăng ký lại và mua lại](images/OdooCourseSales_urd-expiry-flow_v0.3.png)

### 2.5 Quy tắc nghiệp vụ của flow

| ID | Quy tắc | Trạng thái |
|---|---|---|
| RULE-27 | Khóa học phase 1 miễn phí nên không phát sinh thanh toán. | Cấu hình |
| RULE-28 | Khóa học có hai loại: trial và premium. Khách chưa đăng nhập chỉ nhìn thấy khóa trial. Khách đã đăng nhập nhìn thấy cả khóa trial và khóa premium. | Cấu hình: trial chọn "Everyone", premium chọn "Signed In" |
| RULE-34 | Khách chưa đăng nhập mở link trực tiếp của khóa premium thì được chuyển đến trang đăng nhập. Đăng nhập xong, khách quay lại đúng khóa học đó. | Cần làm thêm. Hiện Odoo đưa khách về danh sách khóa học và báo không có quyền. |
| RULE-40 | Mọi bài đọc và video của khóa trial đều bật "Cho phép xem trước" để khách chưa đăng nhập xem được. Tiến độ chỉ được lưu khi khách đăng nhập và tham gia khóa học. | Cấu hình |
| RULE-41 | Khách phải đăng nhập trước khi thêm khóa premium vào giỏ. | Đúng với danh sách khóa học. Cần làm thêm cho trang sản phẩm (BR-046). |
| RULE-42 | Chỉ bỏ qua thanh toán khi **tổng cả đơn** bằng 0. | Có sẵn |
| RULE-06 | Mỗi khóa học chỉ có số lượng 1 trong giỏ. | Có sẵn |
| RULE-03 | Quyền học mở khi đơn được **xác nhận**, không phải khi tiền về. | Có sẵn |
| RULE-43 | Đơn COD được xác nhận ngay khi đặt, trước khi thu được tiền. Khóa premium miễn phí trong đơn đó mở ngay. | Có sẵn |
| RULE-36 | Đơn hàng có khóa thu phí thì không được chọn COD. Đơn có cả sách và khóa thu phí cũng không được chọn COD. | Cần làm thêm. Hiện Odoo vẫn cho chọn COD khi đơn có sách. |
| RULE-37 | Khách chỉ mua sách không bắt buộc tạo tài khoản. | Cấu hình |
| RULE-22 | Quyền học khóa thu phí kéo dài 1 năm, tính từ ngày mua. Khách chuyển khoản thì tính từ ngày nhận được tiền. | Cần làm thêm |
| RULE-35 | Khóa trial không có thời hạn. Thời hạn 1 năm chỉ áp dụng cho khóa premium, kể cả khi khóa đó miễn phí. | Cần làm thêm cùng phần hết hạn |
| RULE-23 | Chỉ hoàn tiền toàn bộ, không hoàn một phần. Đơn có cả sách và khóa học thì được hoàn riêng toàn bộ tiền khóa học. | Có sẵn: credit note chọn được từng dòng. Odoo không chặn hoàn một phần, nhân viên phải làm đúng quy tắc. |
| RULE-24 | Hoàn tiền toàn bộ khóa học thì khóa quyền học của khóa đó. Các khóa khác trong đơn không bị ảnh hưởng. | Cần làm thêm |
| RULE-38 | Hoàn tiền không giới hạn thời gian hoặc điều kiện. Nhân viên quản lý đơn hàng xem xét và phê duyệt từng yêu cầu. | Có sẵn: Odoo không giới hạn. Phê duyệt là việc nhân viên tạo và xác nhận credit note. |
| RULE-29 | Khóa premium miễn phí hết hạn sau 1 năm, khách phải đăng ký lại nếu khóa vẫn miễn phí. | Cần làm thêm phần hết hạn |
| RULE-30 | Đăng ký lại hoặc mua lại cùng khóa học bằng cùng tài khoản thì giữ tiến độ, **kết quả thi và chứng chỉ cũ**. | Tiến độ: có sẵn. Hiển thị kết quả thi và chứng chỉ cũ: cần làm thêm, vì Odoo tách bài thi cũ khỏi khóa học khi đóng quyền học. |
| RULE-39 | Khi quyền học đã đóng, khách vẫn xem được chứng chỉ cũ. | Đường tải chứng chỉ của Odoo không kiểm tra quyền học (theo source code, chưa chạy thử). Cần làm thêm chỗ hiển thị, vì trang hồ sơ không còn hiện chứng chỉ sau khi đóng quyền học. |
| RULE-33 | Khi đăng ký lại hoặc mua lại, số lượt thi được tính lại từ đầu. Kết quả cũ vẫn được giữ. | Có sẵn. Hiện chỉ ảnh hưởng số đếm lượt thi, vì không giới hạn lượt (RULE-46) |
| RULE-31 | Khóa premium miễn phí hết hạn khi đã chuyển sang thu phí: tự động gia hạn 1 tháng và yêu cầu trả phí cho 1 năm tiếp theo. Không trả thì đóng. **Năm mới tính từ ngày thanh toán.** | Cần làm thêm |
| RULE-32 | Khóa thu phí hết hạn thì khách mua lại theo giá hiện hành. | Có sẵn sau khi có phần hết hạn |
| RULE-44 | Trắc nghiệm chỉ hoàn thành khi mọi câu đều đúng. Không giới hạn số lần làm. | Có sẵn |
| RULE-46 | Không giới hạn số lượt thi thử. Khách trượt thì ôn lại và thi lại, không bị đưa ra khỏi khóa. Vì vậy RULE-15 không áp dụng. | Cấu hình: tắt giới hạn số lượt ở bài thi |
| RULE-45 | Khóa hoàn thành khi mọi bài đã đăng của lộ trình đang chọn đều xong, kể cả bài thi. Đã hoàn thành thì giữ trạng thái này. | Có sẵn |

### 2.6 Trường hợp ngoại lệ

| Trường hợp | Kết quả mong muốn | Trạng thái |
|---|---|---|
| Email đã có tài khoản | Báo lỗi, khách đăng nhập hoặc đặt lại mật khẩu | Có sẵn |
| Khách chưa đăng nhập mở link trang sản phẩm của khóa premium, `/shop/<sản phẩm>` | Chuyển đến trang đăng nhập | Cần làm thêm. Hiện khách vẫn xem được tên khóa và thêm được vào giỏ (BR-046). |
| Giỏ có sách và khóa thu phí | Không hiện COD, khách chọn thẻ hoặc chuyển khoản. Muốn trả COD cho sách thì đặt sách thành đơn riêng. | Cần làm thêm (RULE-36) |
| Khách đã đăng nhập nhưng chưa mua, mở link một bài học của khóa premium | Đưa về danh sách khóa học và báo không có quyền. Bài có "Cho phép xem trước" thì mở được. | Có sẵn |
| Khách đã có khóa học | Hiện nút học tiếp, không hiện nút Thêm vào giỏ | Có sẵn |
| Khách đang trong tháng tự động gia hạn | Vẫn học được và thấy nút trả phí | Cần làm thêm, vì hiện nút mua bị ẩn khi còn quyền học |
| Thẻ bị từ chối | Đơn vẫn mở, khách thử lại được | Có sẵn |
| Chuyển khoản chưa về | Đơn chờ, khóa học chưa mở cho đến khi nhân viên xác nhận | Có sẵn |
| Khách mở bài đọc thứ hai (không có trắc nghiệm) trong cùng một chương | Mở bình thường | Đã sửa trên nhánh `demo-codespaces`, xem mục 6 |
| Khóa bị gỡ khi đang trong giỏ, hoặc mất mạng khi đang thi | TBD | Q-42 |

## 3. Mô tả chi tiết các bước

### 3.1 Khách hàng xem, chọn và mua khóa học

Thứ tự màn hình của khách chưa đăng nhập: SCR-01, SCR-02, SCR-03 (chỉ khóa trial), rồi SCR-05. Sau khi đăng nhập: SCR-01, SCR-02, SCR-04, SCR-06, SCR-07a hoặc SCR-07b, SCR-08.

Cột "Nguồn dữ liệu" ghi theo dạng `bảng.trường`. Dòng "Hệ thống xử lý" cho biết hệ thống làm gì và gọi phần nào.

#### SCR-01 Danh sách khóa học, `/slides`

| Trường | Kiểu và định dạng | Nhập liệu | Nguồn dữ liệu |
|---|---|---|---|
| Tìm kiếm | Chữ | Tùy chọn | Tìm theo tên và nội dung khóa học |
| Lọc theo thẻ | Danh sách | Tùy chọn | `slide_channel_tag.name` |
| Ảnh, tên khóa học | Ảnh, chữ | Hiển thị | `slide_channel.name`, tệp đính kèm |
| Mô tả ngắn | Chữ | Hiển thị | `slide_channel.description_short` |
| Danh sách khóa học | Chưa đăng nhập: chỉ khóa trial. Đã đăng nhập: khóa trial và khóa premium | Hiển thị | `slide_channel.visibility` |
| Loại khóa: Trial hoặc Premium | Nhãn | Hiển thị | Suy ra từ `slide_channel.visibility`. **Cần làm thêm** phần hiện nhãn |
| Lời mời "Đăng nhập để xem khóa premium" | Chữ kèm nút, không nêu tên khóa premium | Bấm. Chỉ hiện khi chưa đăng nhập | Sang SCR-05. **Cần làm thêm** (BR-047) |
| Mức phí | Tiền VND, không có số lẻ. Hiện "Miễn phí" khi bằng 0 | Hiển thị | `product_template.list_price`. **Cần làm thêm** ở màn hình này; Odoo chỉ hiện giá ở trang chi tiết |

**Hệ thống xử lý:** kiểm tra khách đã đăng nhập chưa. Chưa đăng nhập thì chỉ đọc các khóa đã đăng có `visibility` = `public`. Đã đăng nhập thì đọc thêm các khóa có `visibility` = `connected`. Phần tìm kiếm dùng cùng quy tắc. Không gọi ERP.

#### SCR-02 Chi tiết khóa học, `/slides/<khóa học>`

| Trường | Kiểu và định dạng | Nhập liệu | Nguồn dữ liệu |
|---|---|---|---|
| Tên, mô tả | Chữ | Hiển thị | `slide_channel.name`, `.description` |
| Danh sách bài theo chương | Danh sách, loại bài, thời lượng | Hiển thị | `slide_slide.name`, `.slide_category`, `.completion_time` |
| Nhãn "Xem trước miễn phí" | Nhãn | Hiển thị | `slide_slide.is_preview` |
| Lộ trình | Danh sách; ẩn khi khóa không có lộ trình | Tùy chọn, đã chọn sẵn lộ trình mặc định | `slide_channel_track.name` (module tự viết) |
| Mức phí | Tiền VND | Hiển thị | `product_template.list_price` |
| Thời hạn học | Chữ, ví dụ "1 năm". Khóa trial hiện "Không giới hạn" | Hiển thị | **Cần làm thêm:** `slide_channel.access_months` |
| Thêm vào giỏ | Nút, chỉ có ở khóa premium | Bấm, khi đã đăng nhập | Gọi giỏ hàng |
| Tham gia khóa học | Nút, chỉ có ở khóa trial | Bấm. Chưa đăng nhập thì hệ thống mời đăng nhập hoặc tạo tài khoản | `slide_channel_partner` |

**Hệ thống xử lý:** khách chưa đăng nhập mở khóa premium thì chuyển đến SCR-05, đăng nhập xong thì quay lại khóa học (RULE-34, cần làm thêm). Các trường hợp còn lại: kiểm tra khách đã có quyền học chưa (`slide_channel_partner`), rồi hiện nút Thêm vào giỏ, nút Tham gia khóa học hoặc tiến độ học.

#### SCR-03 Bài học của khóa trial, `/slides/slide/<bài học>`

| Trường | Kiểu và định dạng | Nhập liệu | Nguồn dữ liệu |
|---|---|---|---|
| Nội dung bài | Bài viết, ảnh, PDF, hoặc video YouTube, Google Drive, Vimeo | Hiển thị | `slide_slide.html_content`, `.binary_content`, `.url` |
| Trắc nghiệm | Chọn đáp án | Khách xem được câu hỏi, phải đăng nhập mới nộp được | `slide_question`, `slide_answer` |

**Hệ thống xử lý:** kiểm tra "Cho phép xem trước". Bài bị khóa thì chuyển khách về danh sách khóa học. Bài thi không bật được "Cho phép xem trước", nên khách chưa đăng nhập không làm được bài thi.

#### SCR-04 Giỏ hàng, `/shop/cart`

| Trường | Kiểu và định dạng | Nhập liệu | Nguồn dữ liệu |
|---|---|---|---|
| Tên khóa học | Chữ | Hiển thị | `sale_order_line.name` |
| Số lượng | Số nguyên, luôn là 1 với khóa học | Không tăng được | `sale_order_line.product_uom_qty` |
| Đơn giá, thuế, tổng tiền | Tiền VND | Hiển thị | `sale_order_line.price_unit`, `sale_order.amount_tax`, `.amount_total` |
| Xóa | Nút | Bấm | Xóa dòng đơn hàng |
| Thanh toán | Nút | Bấm | Sang thông tin liên hệ |

**Hệ thống xử lý:** tạo **đơn hàng nháp** (`sale_order.state` = draft). Giỏ hàng và đơn hàng là cùng một bản ghi.

#### SCR-05 Tạo tài khoản hoặc đăng nhập, `/web/signup`, `/web/login`

| Trường | Kiểu và định dạng | Nhập liệu | Nguồn dữ liệu |
|---|---|---|---|
| Tên | Chữ | Bắt buộc khi tạo tài khoản | `res_partner.name` |
| Email | Định dạng email, chưa có tài khoản khác dùng | Bắt buộc | `res_users.login`, `res_partner.email` |
| Mật khẩu | Chữ ẩn. Quy tắc độ mạnh: TBD (Q-43) | Bắt buộc | Lưu dạng mã hóa trong `res_users` |
| Xác nhận mật khẩu | Trùng với mật khẩu | Bắt buộc khi tạo tài khoản | Không lưu |

**Hệ thống xử lý:** tạo khách hàng và người dùng portal, đăng nhập, rồi hiện cả khóa trial và khóa premium. Khách đến từ link của khóa premium thì quay lại khóa đó. Hiện nút Đăng nhập trên menu đưa khách đến trang tài khoản `/my`; cần làm thêm để đưa về danh sách khóa học. **CRM giả lập:** tạo hoặc cập nhật lead với email và khóa học quan tâm. Odoo tự tạo khách hàng; phần tạo lead cần làm thêm (BR-042).

#### SCR-06 Thông tin liên hệ, `/shop/address`

| Trường | Kiểu và định dạng | Nhập liệu | Nguồn dữ liệu |
|---|---|---|---|
| Tên | Chữ | Bắt buộc | `res_partner.name` |
| Email | Định dạng email | Bắt buộc | `res_partner.email` |
| Điện thoại | Số điện thoại | Bắt buộc | `res_partner.phone` |
| Quốc gia | Danh sách | Bắt buộc | `res_partner.country_id` |
| Thành phố | Chữ | Bắt buộc | `res_partner.city` |
| Địa chỉ | Chữ | Bắt buộc | `res_partner.street` |
| Tỉnh | Danh sách | Tùy chọn với Việt Nam | `res_partner.state_id` |
| Địa chỉ 2, tên công ty, mã số thuế | Chữ | Tùy chọn | `res_partner.street2`, `.parent_name`, `.vat` |

**Hệ thống xử lý:** kiểm tra trường bắt buộc. Đơn có sách thì gọi thêm phần **giao hàng giả lập** để lấy cách giao và phí giao. Đơn chỉ có khóa học thì bỏ qua giao hàng.

> Odoo yêu cầu đủ địa chỉ kể cả với khóa học miễn phí. Ở phase 1, đơn chỉ có khóa học thì chỉ hỏi tên, email và điện thoại (BR-041, cần làm thêm). Giai đoạn thu phí còn chờ câu trả lời về địa chỉ trên hóa đơn (Q-44).

#### SCR-07a Xác nhận đơn miễn phí, `/shop/payment`, tổng đơn = 0

| Trường | Kiểu và định dạng | Nhập liệu | Nguồn dữ liệu |
|---|---|---|---|
| Tóm tắt đơn hàng | Chữ và tiền (0 ₫) | Hiển thị | `sale_order`, `sale_order_line` |
| Nút xác nhận | Nút, đổi được chữ trong thiết lập. Hiện là "Confirm Order" | Bấm | `res_company.free_order_label` |

**Hệ thống xử lý:** xác nhận đơn ngay. Không tạo giao dịch và **không gọi thanh toán giả lập**.

#### SCR-07b Thanh toán, `/shop/payment`, tổng đơn lớn hơn 0

| Trường | Kiểu và định dạng | Nhập liệu | Nguồn dữ liệu |
|---|---|---|---|
| Phương thức | Thẻ, chuyển khoản hoặc COD. Không có COD khi đơn có khóa thu phí | Bắt buộc, chọn một | `payment_provider`, `payment_method` |
| Thông tin thẻ | Nhập trên form của cổng thanh toán. Bản giả lập chỉ nhận dữ liệu thử | Bắt buộc khi chọn thẻ | Hệ thống không lưu |
| Kết quả giả lập | Thành công, đang chờ, đã hủy hoặc bị từ chối | Chỉ dùng khi demo | `payment_transaction.state` |
| Mã giao dịch | Chữ, hệ thống tự tạo | Hiển thị | `payment_transaction.reference` |

| Phương thức | Kết quả | Khóa học mở |
|---|---|---|
| Thẻ (giả lập) thành công | Giao dịch hoàn tất, đơn được xác nhận, tạo hóa đơn nếu bật tự động xuất hóa đơn | Ngay |
| Chuyển khoản | Giao dịch chờ, đơn chờ nhân viên | Khi nhân viên xác nhận |
| COD, chỉ khi đơn không có khóa thu phí | Đơn được xác nhận, giao dịch vẫn chờ | Khóa premium miễn phí trong đơn mở ngay (RULE-43) |

COD chỉ hiện khi cách giao hàng cho phép. Đơn chỉ có khóa học không có giao hàng nên không hiện COD. Đơn có sách và khóa thu phí thì hệ thống phải ẩn COD (RULE-36, cần làm thêm).

#### SCR-08 Mua thành công, `/shop/confirmation`

| Trường | Kiểu và định dạng | Nhập liệu | Nguồn dữ liệu |
|---|---|---|---|
| Số đơn hàng | Chữ | Hiển thị | `sale_order.name` |
| Tên khóa học, nút Bắt đầu học | Liên kết, nút | Bấm | `slide_channel.name` |
| Ngày hết hạn | dd/mm/yyyy | Hiển thị | **Cần làm thêm:** `slide_channel_partner.access_end` |

**Hệ thống xử lý:** khi đơn được xác nhận, thêm khách vào danh sách học viên (`slide_channel_partner`) và gửi email đơn hàng.

### 3.2 Khách hàng học và hoàn thành khóa học

#### SCR-09 Khóa học của tôi và bài học, `/slides?my=1`

| Trường | Kiểu và định dạng | Nhập liệu | Nguồn dữ liệu |
|---|---|---|---|
| Trạng thái | Chưa bắt đầu, đang học, đã hoàn thành | Hiển thị | `slide_channel_partner.member_status` |
| Tiến độ | 0 đến 100% của lộ trình đang chọn | Hiển thị | `slide_channel_partner.completion` |
| Đổi lộ trình | Danh sách | Tùy chọn | `slide_channel_partner.track_id` (module tự viết) |
| Nội dung bài | Như SCR-03 | Mở | `slide_slide` |
| Trả lời trắc nghiệm | Chọn đáp án | Bắt buộc để xong bài có trắc nghiệm | `slide_slide_partner.quiz_attempts_count`, `.completed` |
| Làm lại trắc nghiệm | Nút, hiện sau khi đã xong | Tùy chọn | Module tự viết |
| Ngày hết hạn, nút Đăng ký lại hoặc Trả phí | dd/mm/yyyy, nút | Tùy chọn | **Cần làm thêm** |

**Hệ thống xử lý:** mở bài viết hoặc tài liệu không có trắc nghiệm là tính xong bài. Bài có trắc nghiệm xong khi mọi câu đều đúng. Tiến độ được tính lại sau mỗi thay đổi.

#### SCR-10 Luyện tập và ôn lại câu sai, `/survey/start`, `/survey/review`

| Trường | Kiểu và định dạng | Nhập liệu | Nguồn dữ liệu |
|---|---|---|---|
| Câu hỏi | Chữ, có thể kèm ảnh | Hiển thị | `survey_question.title`, `.description` |
| Đáp án | Chọn một hoặc nhiều | Bấm | `survey_question_answer.value` |
| Đáp án đúng, lời giải thích | Chữ, hiện sau từng câu | Hiển thị | `survey_question_answer.is_correct`, `survey_question.explanation` (module tự viết) |

**Hệ thống xử lý:** mỗi lượt làm được lưu trong `survey_user_input`. Phần ôn lại lấy các câu có **lần trả lời gần nhất** bị sai, từ cả luyện tập và thi thử. Trả lời đúng thì câu đó ra khỏi danh sách. Không còn câu sai thì hiện thông báo.

#### SCR-11 Thi thử và kết quả, bài học loại chứng nhận

| Trường | Kiểu và định dạng | Nhập liệu | Nguồn dữ liệu |
|---|---|---|---|
| Thời gian còn lại | Đếm ngược mm:ss | Hiển thị | `survey_survey.time_limit` |
| Câu hỏi | Có thể lấy ngẫu nhiên theo phần | Bấm chọn | `survey_question.random_questions_count` |
| Nộp bài | Nút, có hộp thoại xác nhận | Bấm | `survey_user_input.state` = done |
| Điểm, đạt hoặc chưa đạt | Phần trăm, nhãn | Hiển thị | `survey_user_input.scoring_percentage`, `.scoring_success` |
| Tải chứng chỉ | Nút, hiện khi đạt. Vẫn tải được khi quyền học đã đóng | Tùy chọn | Báo cáo của Survey |

**Hệ thống xử lý:** so điểm với điểm đạt. Đạt thì bài thi được tính xong. Khi mọi bài đều xong, khóa học chuyển sang Đã hoàn thành và hệ thống gửi email hoàn thành.

### 3.3 Phần ERP giả lập

Odoo Community đã có sẵn các module này. Dự án dùng chính chúng với dữ liệu mẫu làm ERP giả lập (Group1_AIBA03 đã đồng ý), nên không phải vẽ màn hình giả.

| Phần giả lập | Được gọi khi | Dữ liệu gửi | Dữ liệu nhận | Module Odoo | Việc cần làm |
|---|---|---|---|---|---|
| CRM | Tạo tài khoản; xác nhận đơn | Tên, email, điện thoại, khóa học | Mã lead, giai đoạn | `crm`, `sale_crm` | Cấu hình; tạo lead cần làm thêm |
| Thanh toán | Tổng đơn lớn hơn 0 | Số đơn, số tiền, loại tiền, phương thức | Mã giao dịch, kết quả | `payment_demo`, `payment_custom` | Cấu hình |
| Hóa đơn | Thanh toán hoàn tất | Khách hàng, dòng đơn, thuế, tổng | Số hóa đơn, trạng thái | `account` | Cấu hình |
| Kế toán | Ghi sổ hóa đơn, hoàn tiền | Dòng doanh thu và chi phí | Bút toán | `account` | Cấu hình; tài khoản kế toán TBD (Q-45) |
| Kho | Xác nhận đơn có sách | Sách, số lượng | Tồn kho, phiếu giao | `stock`, `sale_stock` | Cấu hình |
| Nhà cung cấp | Sách không có trong kho | Sách, số lượng, địa chỉ giao | Số đơn mua, trạng thái | `purchase` | Cấu hình. Bản giả lập: nhà cung cấp giao về kho, đơn vị vận chuyển giao từ kho đến khách |
| Giao hàng | Thanh toán và giao sách | Địa chỉ, khối lượng, tiền COD | Phí giao, mã vận đơn | `delivery` | Cấu hình; đơn vị vận chuyển giả lập |

| Hành trình mẫu | CRM | Thanh toán | Hóa đơn | Kho và giao hàng | Mở khóa học |
|---|---|---|---|---|---|
| Chỉ khóa miễn phí (phase 1) | Có | Không | Không | Không | Có |
| Chỉ khóa có phí | Có | Có | Có | Không | Có |
| Sách và khóa miễn phí | Có | Có, cho sách | Có | Có, cho sách | Có, khi đơn được xác nhận |

### 3.4 Quản trị viên tạo và cập nhật khóa học

#### Tạo khóa học

| Bước | Màn hình trong Odoo | Trường và định dạng | Quy tắc | Lưu tại |
|---|---|---|---|---|
| 1 | eLearning > Khóa học > Mới | Tên (bắt buộc), thẻ, ảnh, mô tả, người phụ trách | Khóa mới chưa được đăng | `slide_channel` |
| 2 | Tab Options | Show Course To: **Everyone** cho khóa trial, **Signed In** cho khóa premium | Đây là thiết lập quyết định loại khóa học (RULE-28) | `slide_channel.visibility` |
| 3 | Tab Options | Enroll Policy: On payment (premium), Open (trial) | "On payment" dùng cả khi mức phí bằng 0 | `slide_channel.enroll` |
| 4 | Tab Options, Product | Sản phẩm dịch vụ, loại "Course Access" | Bắt buộc với "On payment". Khóa trial không cần sản phẩm. | `slide_channel.product_id` |
| 5 | Form sản phẩm | Giá bán: số từ 0 trở lên, VND | **0 = miễn phí** | `product_template.list_price` |
| 6 | Tab Options | Thời hạn học theo tháng: premium mặc định 12, trial để trống (không hết hạn) | **Cần làm thêm** | `slide_channel.access_months` |
| 7 | Tab Tracks (tùy chọn) | Tên nhóm lộ trình, các lộ trình, lộ trình mặc định | Lộ trình mặc định phải thuộc khóa học | `slide_channel_track` |
| 8 | Tab Content | Chương và bài: tên, loại, tệp hoặc liên kết, thời lượng, lộ trình, Cho phép xem trước | Bật Cho phép xem trước cho mọi bài đọc và video của khóa trial | `slide_slide` |
| 9 | Xem trên website > Đăng | Đã đăng: có hoặc không | Sản phẩm gắn kèm cũng được đăng | `slide_channel.is_published`, `product_template.is_published` |

#### Tạo và cập nhật câu hỏi

| Mục | Trắc nghiệm trong bài học | Luyện tập và thi thử |
|---|---|---|
| Màn hình | Bài học > tab Quiz | Survey > khảo sát > tab Questions |
| Loại câu hỏi | Chọn từ đáp án có sẵn | Chín loại; câu chọn đáp án, số và ngày được chấm tự động |
| Trường bắt buộc | Câu hỏi, đáp án, đáp án đúng | Câu hỏi, loại, đáp án, đáp án đúng, điểm |
| Quy tắc | Ít nhất 1 đáp án đúng và 1 đáp án sai | Điểm đạt, thời gian, câu ngẫu nhiên. Không giới hạn số lượt |
| Lời giải thích | Ghi chú ở từng đáp án | Tab Explanation (module tự viết) |
| Lưu tại | `slide_question`, `slide_answer` | `survey_question`, `survey_question_answer` |

| Thiết lập | Luyện tập | Thi thử |
|---|---|---|
| Hiện đáp án | Sau từng trang | Cuối bài |
| Là bài chứng nhận | Tắt | Bật |
| Giới hạn thời gian | Tắt | Bật, số phút TBD theo khóa |
| Điểm đạt | Không ảnh hưởng đến hoàn thành khóa | % TBD theo khóa |
| Yêu cầu đăng nhập | Bật | Bật |
| Nơi ôn lại câu sai | Chính bài luyện tập | Bài luyện tập |

**Khi cập nhật:**

- Luyện tập và thi thử giữ **hai bản riêng** của cùng một câu hỏi, nên phải sửa cả hai. Mã `reference` giống nhau cho biết hai bản nào là một cặp.
- Bài học đăng thêm sau này được tính cho khách đang học. Khách đã hoàn thành vẫn giữ trạng thái Đã hoàn thành.
- Đổi mức phí chỉ ảnh hưởng đến đơn mới. Khách đang học miễn phí theo RULE-31 khi hết hạn.

#### Thiết lập website và bán hàng

| Thiết lập | Giá trị | Lý do |
|---|---|---|
| Website > Settings > Customer Accounts | Optional (không bắt buộc) | Khách chỉ mua sách không cần tài khoản (RULE-37). **Phải làm BR-046 trước khi mở bán**, nếu không khách chưa đăng nhập mua được khóa premium qua trang sản phẩm. |
| Chặn bán sản phẩm giá 0, nếu đang dùng | Không cần đổi | Khóa học được miễn trừ |
| Chữ trên nút xác nhận đơn miễn phí | "Nhận khóa học" hoặc tương tự, TBD | Rõ hơn "Confirm Order" |
| Tự động xuất hóa đơn | Bật, giai đoạn thu phí | Tạo hóa đơn sau khi thanh toán |
| Phương thức thanh toán | Thẻ giả lập, chuyển khoản, COD | Thanh toán giả lập. Ẩn COD khi đơn có khóa thu phí (RULE-36, cần làm thêm). |

### 3.5 Nhân viên quản lý đơn hàng

| Công việc | Màn hình trong Odoo | Các bước | Kết quả | Trạng thái |
|---|---|---|---|---|
| Theo dõi đơn khóa học | Website > eCommerce > Orders | Lọc theo sản phẩm hoặc trạng thái | Danh sách có khách, tổng tiền, trạng thái | Có sẵn |
| Xác nhận chuyển khoản | Đơn hàng | Kiểm tra tiền về, nhập ngày nhận được tiền, rồi xác nhận đơn | Khóa học mở. 1 năm tính từ ngày nhận được tiền | Xác nhận đơn: có sẵn. Ngày nhận được tiền: cần làm thêm |
| Phê duyệt và hoàn tiền toàn bộ | Đơn hàng > Hóa đơn > Credit Note | 1. Xem xét yêu cầu của khách. 2. Đồng ý thì tạo credit note đủ số tiền và xác nhận. Đơn có cả sách và khóa học mà chỉ hoàn khóa học thì credit note chỉ giữ dòng khóa học, đủ số tiền của khóa. 3. Từ chối thì báo khách, không thay đổi đơn. | Phải khóa quyền học của khóa được hoàn. Hiện khóa học vẫn mở. | Credit note: có sẵn. Khóa quyền học: cần làm thêm (BR-001) |
| Hủy đơn | Đơn hàng > Cancel | Hủy | Hiện khóa học vẫn mở. Kết quả mong muốn: TBD | Q-14 |
| Kiểm tra quyền học | eLearning > khóa học > Attendees | Mở học viên | Trạng thái, tiến độ, và ngày hết hạn sau khi làm thêm | Có sẵn; ngày hết hạn cần làm thêm |

### 3.6 Data source và mapping

| Dữ liệu | Ai nhập | Màn hình | Lưu tại | Dùng ở đâu |
|---|---|---|---|---|
| Loại khóa: trial hoặc premium | Quản trị viên | Khóa học, tab Options | `slide_channel.visibility`: `public` là trial, `connected` là premium | Danh sách, tìm kiếm, trang khóa học |
| Mức phí | Quản trị viên | Sản phẩm | `product_template.list_price` | Trang khóa học, giỏ hàng, đơn hàng, hóa đơn |
| Khóa học gắn với sản phẩm | Quản trị viên | Khóa học, tab Options | `slide_channel.product_id` | Mở đúng khóa học sau khi mua |
| Khách hàng | Khách hàng | Tạo tài khoản, thông tin liên hệ | `res_partner`, `res_users` | Đơn hàng, CRM, hóa đơn, việc học |
| Ngày mua | Hệ thống | Xác nhận đơn | `sale_order.date_order` | Ngày bắt đầu tính 1 năm, trừ đơn chuyển khoản |
| Ngày nhận được tiền | Nhân viên quản lý đơn hàng | Xác nhận chuyển khoản | `sale_order.payment_received_date` (**cần làm thêm**) | Ngày bắt đầu tính 1 năm của đơn chuyển khoản |
| Ngày hết hạn | Hệ thống | Xác nhận đơn, tự động gia hạn 1 tháng | `slide_channel_partner.access_end` (**cần làm thêm**) | Khóa học của tôi, kiểm tra quyền học |
| Đơn đã mở quyền học | Hệ thống | Xác nhận đơn | `slide_channel_partner.sale_line_id` (**cần làm thêm**) | Hoàn tiền khóa đúng quyền học theo từng dòng của đơn; biết quyền miễn phí hay có phí |
| Quyền học còn mở hay đã đóng | Hệ thống | Hết hạn, hoàn tiền | `slide_channel_partner.active` | Kiểm tra quyền học. Đóng rồi mở lại vẫn giữ tiến độ. |
| Kết quả thanh toán | Thanh toán giả lập | Thanh toán | `payment_transaction.state` | Xác nhận đơn |
| Tiến độ học | Hệ thống | Bài học | `slide_slide_partner`, `slide_channel_partner` | Khóa học của tôi, báo cáo |
| Kết quả thi | Hệ thống | Thi thử | `survey_user_input` | Hoàn thành bài thi, chứng chỉ. Khi mở lại quyền học phải gắn lại với khóa học (**cần làm thêm**). |

## 4. ERD

Tên bảng và trường là tên thật trong PostgreSQL, đã đối chiếu với database Odoo 20. Hình chỉ vẽ các trường chính. **MỚI** là trường cần làm thêm, tên trường là đề xuất cho SRS.

### 4.1 Bán hàng, ERP giả lập và quyền học

![Hình 5. ERD bán hàng, ERP giả lập và quyền học](images/OdooCourseSales_erd-sales_v0.6.png)

### 4.2 Học, luyện tập và thi

![Hình 6. ERD học, luyện tập và thi](images/OdooCourseSales_erd-learning_v0.1.png)

### 4.3 Các liên kết quan trọng

| Liên kết | Ý nghĩa |
|---|---|
| `slide_channel.product_id` → `product_product` | Biến khóa học thành hàng hóa bán được. Một sản phẩm có thể mở nhiều khóa học. |
| `slide_channel_partner` (khóa học + khách hàng) | Quyền học. Mỗi khách có một bản ghi cho mỗi khóa, dùng lại khi đăng ký lại. |
| `sale_order_line` → `slide_channel_partner` | Hiện chưa có. Cần để biết đơn nào đã mở quyền học khi hoàn tiền hoặc hết hạn. |
| `slide_slide.survey_id` → `survey_survey` | Bài thi thử là một bài học. Bài luyện tập được mở bằng liên kết đặt trong bài học, nên không có liên kết trong database. |
| `survey_survey.review_survey_id` → `survey_survey` | Nơi ôn lại câu sai (module tự viết) |
| `sale_order` ↔ `payment_transaction` | Nhiều - nhiều, qua bảng `sale_order_transaction_rel`. Đơn miễn phí không có giao dịch. |

## 5. Yêu cầu người dùng bổ sung

Các yêu cầu này làm rõ thêm BRD. Tất cả đã được Group1_AIBA03 **đồng ý** ngày 25/12/2026.

| ID | Yêu cầu | Người dùng | BRD | Giai đoạn | Trạng thái |
|---|---|---|---|---|---|
| BR-040 | Khách đã đăng nhập thấy khóa học là trial hay premium và mức phí ngay trong danh sách. | Khách hàng | BR-017, BR-018 | 1 | Cần làm thêm |
| BR-041 | Đơn chỉ có khóa học thì chỉ hỏi tên, email và điện thoại. | Khách hàng | BR-020 | 1 | Cần làm thêm |
| BR-042 | Tài khoản mới tạo ra lead trong CRM giả lập, kèm khóa học quan tâm. | Nhân viên | BR-025 | 1 | Cần làm thêm |
| BR-043 | Lộ trình khách chọn trước khi mua được giữ lại sau khi mua. | Khách hàng | BR-019 | 1 | Cần làm thêm. Khi chạy thử, lộ trình quay về mặc định. |
| BR-044 | Nhân viên xem được từ đơn hàng: khóa học đang mở hay đóng và ngày hết hạn. | Nhân viên | BR-023 | 1 | Cần làm thêm |
| BR-045 | Quản trị viên thêm được lời giải thích cho từng câu luyện tập và thi thử. | Quản trị viên | BR-022 | 1 | Có sẵn |
| BR-046 | Khách chưa đăng nhập không xem hoặc mua được sản phẩm của khóa premium trong cửa hàng; hệ thống chuyển họ đến trang đăng nhập. | Khách hàng | BR-018, BR-019 | 1 | Cần làm thêm |
| BR-047 | Danh sách khóa học hiện lời mời "Đăng nhập để xem khóa premium" cho khách chưa đăng nhập, không nêu tên khóa premium. | Khách hàng | BR-018, BR-019 | 1 | Cần làm thêm |

## 6. Kết quả chạy thử trên Odoo 20

Chạy trên một bản cài thử với khóa học mẫu và bốn module tự viết. Đây là kiểm tra khả thi, không phải kiểm thử nghiệm thu.

**Ngày 25/12/2026: hiển thị khóa trial và premium.** Khóa trial đặt "Everyone", khóa premium đặt "Signed In".

| Nội dung kiểm tra | Chưa đăng nhập | Đã đăng nhập, chưa mua |
|---|---|---|
| Danh sách khóa học | Chỉ có khóa trial | Có cả hai khóa |
| Tìm tên khóa premium | Không tìm thấy | Tìm thấy |
| Mở link khóa premium | Về danh sách, báo không có quyền. Chưa đúng RULE-34. | Mở được trang khóa học |
| Mở 3 bài của khóa trial | Mở được cả 3 | Mở được cả 3 |
| Bấm Tham gia khóa trial | Mời đăng nhập hoặc tạo tài khoản | Tham gia được, tiến độ được lưu |
| Danh sách sản phẩm trong cửa hàng `/shop` | Không hiện khóa học nào | Không hiện khóa học nào |
| Mở link sản phẩm của khóa premium | **Mở được, thêm được vào giỏ và đến được bước nhập địa chỉ.** Chưa đúng, cần BR-046. | Mở được |

**Ngày 22/12/2026: mua, học và thi.**

| Nội dung kiểm tra | Kết quả |
|---|---|
| Tạo tài khoản khi đang có hàng trong giỏ | Đạt. Giỏ hàng được giữ sau khi tạo tài khoản. |
| Mua khóa phí 0 | Đạt. Không có giao dịch thanh toán, không có hóa đơn, khóa học mở ngay. |
| Đơn COD có sách, khóa miễn phí và khóa có phí | Cả hai khóa mở ngay trong khi giao dịch COD vẫn đang chờ. Chưa đúng RULE-36, phải ẩn COD. |
| Đóng quyền học, rồi mua lại khóa phí 0 | Đạt. Nút mua hiện lại, tiến độ 86% được giữ nguyên. |
| Luyện tập, trắc nghiệm và thi thử | Đạt. Luyện tập hiện lời giải thích sau câu trả lời (thử 1 câu). Bài thi được chấm 100% và cho tải chứng chỉ. |
| Hoàn thành khóa học | Chỉ đạt **sau khi sắp lại chương**, vì lỗi 403 bên dưới. Email hoàn thành được tạo. |

**Lỗi 403 đã được sửa.** Trong cùng một chương, khách mở bài đọc không có trắc nghiệm thứ hai thì gặp trang lỗi 403 và khóa học không thể đạt 100%. Nguyên nhân là module tự viết `website_slides_track` tính lại tiến độ làm thiếu dữ liệu mà Odoo cần đọc sau đó. Lỗi đã được sửa trên nhánh `demo-codespaces` (commit `98878ee`), kèm một kiểm thử tự động cho trường hợp này. Bảng trên là kết quả chạy trước khi sửa. Ngày 25/12/2026, hai bài này đã mở được trên bản đã sửa. Bản sửa cần được đưa vào nhánh chính của source code.

**Chưa chạy thử:** thẻ và chuyển khoản trong lần này, email gửi ra ngoài, hoàn tiền trong lần này, và mọi phần ghi "Cần làm thêm".

## 7. Câu hỏi mở

Đã đóng: Q-08, Q-10a, Q-10b, Q-13, Q-22, Q-40, Q-41, Q-46, Q-47, Q-49 và Q-50. Các câu hỏi còn mở trong BRD vẫn áp dụng. Q-14 (hủy đơn) ảnh hưởng nhiều nhất đến tài liệu này.

| ID | Câu hỏi | Đề xuất | Ảnh hưởng đến |
|---|---|---|---|
| Q-42 | Xử lý thế nào khi khóa bị gỡ lúc đang trong giỏ, hoặc mất mạng khi đang thi? | Chưa có đề xuất. Cần chạy thử trước. | Mục 2.6 |
| Q-43 | Mật khẩu cần theo quy tắc nào? | TBD | SCR-05 |
| Q-44 | Ở giai đoạn thu phí, hóa đơn khóa học có cần địa chỉ của khách không? | TBD, hỏi kế toán | BR-041 |
| Q-45 | Khóa học hạch toán vào tài khoản doanh thu và chi phí nào? | TBD, hỏi kế toán | Mục 3.3 |
