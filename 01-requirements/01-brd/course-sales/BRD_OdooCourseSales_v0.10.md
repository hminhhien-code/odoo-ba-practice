# Tài liệu yêu cầu nghiệp vụ (BRD): Bán khóa học online

| Mục | Giá trị |
|---|---|
| Phiên bản | v0.10 (bản nháp để rà soát) |
| Ngày | 25/12/2026 |
| Người lập | Group1_AIBA03 |
| Nhà tài trợ dự án (sponsor) | TBD (Q-15) |
| Trạng thái | Bản nháp, chưa phê duyệt |

### Lịch sử thay đổi

| Phiên bản | Ngày | Nội dung |
|---|---|---|
| v0.1 | 22/12/2026 | Bản nháp đầu tiên, tiếng Anh |
| v0.2 | 23/12/2026 | Chuyển sang tiếng Việt. Bỏ toàn bộ phần gia hạn khóa học (RULE-25, RULE-26, BR-014, BR-026, Q-10c, Q-12a, Q-23) vì không có trong source code. Cập nhật BR-024 và phiên bản Odoo theo source code. |
| v0.3 | 23/12/2026 | Khóa miễn phí hết hạn sau 1 năm và phải đăng ký lại (RULE-29, BR-029). Vì vậy thời hạn học thuộc phạm vi giai đoạn 1. Xác nhận Odoo 20 và giữ hai phần làm mới. Đóng Q-17 và Q-24; thêm Q-25 đến Q-27. |
| v0.4 | 23/12/2026 | Giữ tiến độ, kết quả thi và chứng chỉ khi đăng ký lại hoặc mua lại (RULE-30, BR-030). Khóa miễn phí chuyển sang thu phí được tự động gia hạn 1 tháng (RULE-31, BR-031). Mua lại theo giá hiện hành (RULE-32, BR-032). Đóng Q-25 đến Q-29; thu hẹp Q-13. |
| v0.5 | 23/12/2026 | Xác nhận số lần thi được tính lại từ đầu khi khách vào lại khóa học. Giả định A-05 trở thành RULE-33. |
| v0.6 | 25/12/2026 | Làm rõ hai loại khóa học trial và premium: khách chưa đăng nhập chỉ nhìn thấy khóa trial (RULE-28, BR-018, BR-019). Thêm RULE-34 cho đường dẫn trực tiếp đến khóa premium. |
| v0.7 | 25/12/2026 | Cập nhật mục 9 theo kết quả chạy thử Odoo 20: trang sản phẩm của khóa premium vẫn mở được khi chưa đăng nhập, cần làm thêm (BR-046). |
| v0.8 | 25/12/2026 | Ghi nhận năm quyết định: khóa trial không có thời hạn (RULE-35), không dùng COD cho đơn có khóa thu phí (RULE-36), mua sách không cần tài khoản (RULE-37), chặn sản phẩm premium khi chưa đăng nhập (BR-046), hiện lời mời đăng nhập (BR-047). Đóng Q-08. |
| v0.9 | 25/12/2026 | Hoàn tiền không giới hạn, do nhân viên phê duyệt (RULE-38). Xác nhận đơn có cả sách và khóa thu phí không dùng COD (RULE-36) và lời mời đăng nhập không nêu tên khóa premium (BR-047). Đóng Q-10a; thu hẹp Q-15. |
| v0.10 | 25/12/2026 | Chuyển khoản tính từ ngày nhận được tiền (RULE-22). Được hoàn riêng tiền khóa học trong đơn có cả sách (RULE-23). Vẫn xem được chứng chỉ khi quyền học đã đóng (RULE-39). Đóng Q-10b, Q-13 và Q-22. Xác nhận các phần đang là đề xuất: RULE-34, BR-011, BR-013, giả định A-04 (chuyển vào RULE-29), chỉ số đo, RACI và mức ưu tiên. Thêm Q-30. |

### Nguồn thông tin

| ID | Nguồn | Ngày |
|---|---|---|
| S1 | Group1_AIBA03, yêu cầu đầu tiên: thêm module tạo và bán khóa học online, dựa trên eLearning và Survey của Odoo | 22/12/2026 |
| S2 | Group1_AIBA03, quyết định về nền tảng, thời hạn học và hoàn tiền | 22/12/2026 |
| S3 | Group1_AIBA03, yêu cầu viết URD: bối cảnh bán sách, nhóm người dùng, giai đoạn 1, mô phỏng ERP | 22/12/2026 |
| S4 | Group1_AIBA03, quyết định về ngày bắt đầu tính thời hạn và hoàn tiền toàn bộ | 22/12/2026 |
| S5 | `FeatureAnalysis_OdooCourseSales_v0.1` và `FlowAnalysis_OdooCourseSales_v0.1` (đọc mã nguồn Odoo) | 22/12/2026 |
| S6 | Group1_AIBA03, mô tả flow từ khách chưa đăng nhập đến hoàn thành khóa học, theo source code hiện có | 22/12/2026 |
| S7 | Group1_AIBA03, yêu cầu bỏ phần gia hạn và chuyển sang tiếng Việt | 23/12/2026 |
| S8 | Source code dự án: `hminhhien-code/odoo-ba-practice`, commit `25388e7`, thư mục `05-source-code/custom_addons` | 22/12/2026 |
| S9 | Group1_AIBA03, xác nhận giữ hai phần làm mới, dùng phiên bản theo source code, và quy tắc hết hạn của khóa miễn phí | 23/12/2026 |
| S10 | Group1_AIBA03, quyết định về giữ tiến độ, khóa miễn phí chuyển sang thu phí và mua lại khóa thu phí | 23/12/2026 |
| S11 | Group1_AIBA03, quyết định: năm trả phí tính từ ngày thanh toán; giữ kết quả và chứng chỉ cũ | 23/12/2026 |
| S12 | Group1_AIBA03, đồng ý với giả định về số lần thi | 23/12/2026 |
| S13 | Group1_AIBA03, làm rõ khóa trial và premium theo trạng thái đăng nhập | 25/12/2026 |
| S14 | Group1_AIBA03, đồng ý chuyển khách chưa đăng nhập đến trang đăng nhập khi mở đường dẫn trực tiếp của khóa premium | 25/12/2026 |
| S15 | Kết quả chạy thử hiển thị khóa trial và premium trên Odoo 20, thực hiện khi viết URD | 25/12/2026 |
| S16 | Group1_AIBA03, đồng ý năm đề xuất về khóa premium, khóa trial, tài khoản và COD | 25/12/2026 |
| S17 | Group1_AIBA03, quyết định: hoàn tiền không có giới hạn, do nhân viên xử lý phê duyệt | 25/12/2026 |
| S18 | Group1_AIBA03, đồng ý hai điểm bổ sung về COD cho đơn có cả sách và về lời mời đăng nhập | 25/12/2026 |
| S19 | Group1_AIBA03, đồng ý ba đề xuất về hoàn riêng tiền khóa học, xem chứng chỉ cũ và ngày tính khi chuyển khoản | 25/12/2026 |
| S20 | Group1_AIBA03, đồng ý tất cả các phần đề xuất | 25/12/2026 |

Mã từ 040 trở lên dùng chung với URD. Mã yêu cầu nối tiếp từ S5, nên BR-001 có cùng ý nghĩa trong mọi tài liệu. Mã đã bỏ không được dùng lại.

## 1. Tóm tắt

Doanh nghiệp đang bán sách trực tuyến và muốn bán thêm **khóa học online như một loại hàng hóa mới**. Khách hàng có thể tìm khóa học, đăng ký và học ngay trên website đang mua sách.

Khóa học có hai loại: **trial** và **premium**. Khách chưa đăng nhập chỉ nhìn thấy khóa trial. Khách đã đăng nhập nhìn thấy cả hai loại. Khóa trial không có thời hạn học.

Dự án có hai giai đoạn. Ở **giai đoạn 1**, mọi khóa học đều miễn phí nên chưa phát sinh thanh toán. Quyền học khóa premium miễn phí hết hạn sau 1 năm, sau đó khách phải đăng ký lại. Ở **giai đoạn có thu phí**, khách trả tiền và được học trong 1 năm kể từ ngày mua. Hết hạn thì khách mua lại theo giá hiện hành và học tiếp từ tiến độ cũ. Khi hoàn tiền toàn bộ, quyền học bị khóa.

Nếu khóa miễn phí đã chuyển sang thu phí khi quyền học hết hạn, khách được tự động gia hạn thêm 1 tháng và được yêu cầu trả phí cho 1 năm tiếp theo. Không trả phí thì quyền học bị đóng.

Doanh nghiệp chưa có hệ thống ERP thực sự. Vì vậy CRM, thanh toán, hóa đơn và các phần ERP khác sẽ được mô phỏng để thể hiện đủ hành trình của khách hàng.

Người đọc cần xác nhận phạm vi, các quy tắc nghiệp vụ ở mục 7 và các câu hỏi mở ở mục 14.

## 2. Bối cảnh và vấn đề

| Chủ đề | Mô tả | Nguồn |
|---|---|---|
| Hoạt động hiện tại | Bán sách trực tuyến, có kho tại trụ sở và kết nối với nhà cung cấp để hiển thị sách | S3 |
| Cách thanh toán khi mua sách | Thẻ, chuyển khoản hoặc thanh toán khi nhận hàng (COD) | S3 |
| Cách giao sách | Đơn vị vận chuyển giao đến địa chỉ khách chọn | S3 |
| Cơ hội | Thêm khóa học online làm loại hàng hóa mới | S3 |
| Quy mô | Doanh số, số khách hàng và nhu cầu dự kiến: TBD | Q-16 |

## 3. Mục tiêu kinh doanh

Chưa có chỉ tiêu nào được cung cấp. Các ô TBD không phải là ước tính.

| ID | Mục tiêu | Chỉ số đo | Hiện trạng | Chỉ tiêu và thời hạn |
|---|---|---|---|---|
| OBJ-01 | Đưa khóa học online thành loại hàng hóa mới | Số khóa học đã đăng; số đơn khóa học | TBD | TBD (Q-16) |
| OBJ-02 | Khách tự đăng ký và học mà không cần nhân viên hỗ trợ | Tỷ lệ đơn khóa học hoàn tất không cần nhân viên xử lý | TBD | TBD (Q-16) |
| OBJ-03 | Có doanh thu từ khóa học thu phí | Doanh thu khóa học | TBD | TBD (Q-16) |
| OBJ-04 | Chứng minh trọn hành trình khách hàng trước khi có ERP thật | Trình diễn được từ lúc đăng ký đến lúc hoàn thành khóa học, với các phần ERP mô phỏng | Không áp dụng | TBD (Q-16) |

## 4. Phạm vi

### 4.1 Trong phạm vi

| Hạng mục | Giai đoạn 1 (miễn phí) | Giai đoạn có thu phí |
|---|---|---|
| Danh sách khóa học: chỉ có khóa trial khi chưa đăng nhập, có cả trial và premium khi đã đăng nhập | Có | Có |
| Tài khoản khách hàng | Có | Có |
| Đăng ký khóa học | Không cần thanh toán | Có thanh toán |
| Học, luyện tập, thi thử, hoàn thành khóa học | Có | Có |
| Thiết lập khóa học, câu hỏi và mức phí | Có | Có |
| Quản lý đơn khóa học | Có | Có |
| Thời hạn học 1 năm cho khóa premium | Có | Có |
| Đăng ký lại khóa premium miễn phí khi hết hạn | Có | Có, với khóa còn miễn phí |
| Giữ tiến độ, kết quả thi và chứng chỉ khi đăng ký lại hoặc mua lại | Có | Có |
| Tự động gia hạn 1 tháng khi khóa miễn phí chuyển sang thu phí | Không áp dụng vì chưa thu phí | Có |
| Mua lại khóa thu phí khi hết hạn | Không áp dụng vì chưa thu phí | Có |
| Hoàn tiền và khóa quyền học | Không áp dụng vì chưa thu tiền | Có |
| CRM, thanh toán, hóa đơn và các phần ERP khác | Mô phỏng | Mô phỏng cho đến khi có ERP thật |

### 4.2 Ngoài phạm vi

| Hạng mục | Lý do |
|---|---|
| Gia hạn sớm khóa thu phí khi quyền học còn hiệu lực, kèm giảm giá và cộng dồn thời gian | Group1_AIBA03 yêu cầu bỏ vì không có trong source code (S7). Đăng ký lại, mua lại sau khi hết hạn và 1 tháng tự động gia hạn (RULE-31) vẫn trong phạm vi. |
| Kết nối thật với ERP, nhà cung cấp, đơn vị vận chuyển hoặc kế toán | Doanh nghiệp chưa có ERP thật (S3) |
| Thay đổi cách bán, lưu kho hoặc giao sách | Đây là bối cảnh của hành trình, không phải phần thay đổi. Cần xác nhận (Q-18). |
| Hoàn tiền một phần của một khóa học | Group1_AIBA03 đã quyết định (S4) |
| Mua suất học cho người khác, nhiều gói giá cho một khóa, chia doanh thu cho giảng viên, bảo vệ video nâng cao | Chưa được yêu cầu. Đây là các điểm BR-003, BR-004, BR-010 và BR-005 trong S5. |

## 5. Các bên liên quan

| Nhóm | Vai trò trong thay đổi này | Mối quan tâm chính |
|---|---|---|
| Khách hàng | Tìm, đăng ký và học khóa học | Dễ bắt đầu, rõ giá và ngày hết hạn |
| Nhân viên quản lý đơn hàng | Xử lý đơn khóa học, xem xét và phê duyệt hoàn tiền | Quản lý đơn sách và đơn khóa học ở một nơi |
| Quản trị viên | Tạo khóa học, câu hỏi và mức phí | Tự cập nhật nội dung, không cần lập trình viên |
| Nhà tài trợ dự án | Phê duyệt phạm vi và ngân sách | TBD (Q-15) |
| Kế toán | Ghi nhận doanh thu và hoàn tiền | TBD (Q-15) |

### Phân công trách nhiệm (RACI)

R = thực hiện, A = chịu trách nhiệm cuối cùng, C = được tham vấn, I = được thông báo. Group1_AIBA03 đã đồng ý bảng này (S20). Tên người cụ thể: TBD (Q-15).

| Quyết định | Nhà tài trợ | Business Analyst | Quản trị viên | Nhân viên đơn hàng | Kế toán |
|---|---|---|---|---|---|
| Phê duyệt phạm vi và BRD | A | R | C | C | C |
| Đặt mức phí khóa học | A | I | R | I | C |
| Phê duyệt hoàn tiền | I | I | I | A, R | C |
| Đăng khóa học | I | I | A, R | I | I |

## 6. Hiện trạng và tương lai

| Bước | Hiện tại | Tương lai | Yêu cầu |
|---|---|---|---|
| Tìm hiểu, chưa đăng nhập | Khách chỉ thấy sách | Khách thấy sách, khóa trial và lời mời đăng nhập để xem khóa premium | BR-017, BR-018, BR-047 |
| Đăng nhập hoặc tạo tài khoản | Theo quy trình mua sách hiện có | Sau khi đăng nhập, khách thấy cả khóa trial và khóa premium | BR-019 |
| Nhận sản phẩm | Thanh toán, sau đó sách được giao | Khóa miễn phí: không thanh toán. Khóa thu phí: thanh toán xong thì mở quyền học. Khóa học không cần giao hàng. | BR-020, BR-028 |
| Sử dụng | Ngoài website | Học, luyện tập, thi thử và hoàn thành khóa học trên website | BR-024 |
| Sau khi đăng ký hoặc mua | Theo quy trình mua sách hiện có | Quyền học khóa premium là 1 năm. Hết hạn thì đăng ký lại hoặc mua lại và học tiếp từ tiến độ cũ. Hoàn tiền thì khóa quyền học. | BR-001, BR-002, BR-029, BR-030, BR-031, BR-032 |
| Quản lý | Đơn sách | Đơn sách và đơn khóa học, khóa học, câu hỏi và mức phí | BR-021, BR-022, BR-023 |

Flow chi tiết, màn hình và ERD nằm trong URD.

## 7. Quy tắc nghiệp vụ

| ID | Quy tắc | Giai đoạn | Nguồn |
|---|---|---|---|
| RULE-22 | Quyền học khóa thu phí kéo dài 1 năm, tính từ ngày mua. Khách chuyển khoản thì tính từ ngày nhận được tiền. | Thu phí | S2, S4, S19 |
| RULE-23 | Chỉ hoàn tiền toàn bộ, không hoàn một phần. Đơn có cả sách và khóa học thì được hoàn riêng toàn bộ tiền khóa học. | Thu phí | S4, S19 |
| RULE-24 | Khi hoàn tiền, quyền học bị khóa. | Thu phí | S2 |
| RULE-27 | Khóa học giai đoạn 1 miễn phí nên không phát sinh thanh toán. | 1 | S3 |
| RULE-28 | Khóa học có hai loại: trial và premium. Khách chưa đăng nhập chỉ nhìn thấy khóa trial. Khách đã đăng nhập nhìn thấy cả khóa trial và khóa premium. | 1 và thu phí | S3, S13 |
| RULE-29 | Quyền học khóa premium miễn phí hết hạn sau 1 năm, tính từ ngày đăng ký. Khách muốn học tiếp phải đăng ký lại, nếu khóa vẫn miễn phí. Mỗi lần đăng ký lại bắt đầu 1 năm mới. | 1 và thu phí | S9, S20 |
| RULE-30 | Khi đăng ký lại hoặc mua lại cùng một khóa học bằng cùng một tài khoản, khách giữ tiến độ học, kết quả thi và chứng chỉ cũ. | 1 và thu phí | S10, S11 |
| RULE-31 | Nếu khóa premium miễn phí đã chuyển sang thu phí khi quyền học hết hạn, hệ thống tự động gia hạn thêm 1 tháng và yêu cầu khách trả phí cho 1 năm tiếp theo. Năm trả phí tính từ ngày thanh toán. Hết 1 tháng mà khách chưa trả phí thì quyền học bị đóng. | Thu phí | S10, S11 |
| RULE-32 | Khóa thu phí hết hạn thì khách mua lại theo giá hiện hành. | Thu phí | S10 |
| RULE-33 | Khi khách đăng ký lại hoặc mua lại cùng khóa học, số lần thi được tính lại từ đầu. Kết quả cũ vẫn được giữ. | 1 và thu phí | S12 |
| RULE-34 | Khách chưa đăng nhập mở link trực tiếp của khóa premium thì được chuyển đến trang đăng nhập. Đăng nhập xong, khách quay lại đúng khóa học đó. | 1 và thu phí | S14, S20 |
| RULE-35 | Khóa trial không có thời hạn. Thời hạn 1 năm chỉ áp dụng cho khóa premium, kể cả khi khóa đó miễn phí. | 1 và thu phí | S16 |
| RULE-36 | Đơn hàng có khóa thu phí thì không được chọn COD. Đơn có cả sách và khóa thu phí cũng không được chọn COD. | Thu phí | S16, S18 |
| RULE-37 | Khách chỉ mua sách không bắt buộc tạo tài khoản. | 1 và thu phí | S16 |
| RULE-38 | Hoàn tiền không giới hạn thời gian hoặc điều kiện. Nhân viên quản lý đơn hàng xem xét và phê duyệt từng yêu cầu. | Thu phí | S17 |
| RULE-39 | Khi quyền học đã đóng, khách vẫn xem được chứng chỉ cũ. | 1 và thu phí | S19 |

Ví dụ cho RULE-22, ngày chỉ để minh họa: khách mua ngày 10/01/2027 thì quyền học kết thúc ngày 10/01/2028. Khóa premium miễn phí đăng ký cùng ngày cũng hết hạn vào ngày đó (RULE-29).

Ví dụ cho RULE-31, với ngày minh họa ở trên: nếu khóa miễn phí đã chuyển sang thu phí, quyền học được tự động kéo dài đến ngày 10/02/2028. Khách thanh toán ngày 20/01/2028 thì quyền học kéo dài đến ngày 20/01/2029. Khách chưa trả phí đến ngày đó thì quyền học bị đóng.

## 8. Yêu cầu nghiệp vụ

**Đã xác nhận** nghĩa là Group1_AIBA03 đã nêu hoặc đã đồng ý với đề xuất. Mức ưu tiên cũng đã được Group1_AIBA03 đồng ý (S20).

### 8.1 Từ giai đoạn 1

Các yêu cầu này tiếp tục áp dụng ở giai đoạn có thu phí, trừ khi bảng ghi khác.

| ID | Yêu cầu | Mục tiêu | Ưu tiên | Trạng thái | Nguồn |
|---|---|---|---|---|---|
| BR-017 | Doanh nghiệp phải bán được khóa học online như một loại hàng hóa mới bên cạnh sách. | OBJ-01 | Bắt buộc | Đã xác nhận | S3 |
| BR-018 | Khách chưa đăng nhập phải nhìn thấy khóa trial và không nhìn thấy khóa premium. | OBJ-01 | Bắt buộc | Đã xác nhận. Đường dẫn trực tiếp theo RULE-34. | S3, S13, S14 |
| BR-019 | Khách phải đăng nhập để nhìn thấy và dùng khóa premium. Sau khi đăng nhập, khách nhìn thấy cả khóa trial và khóa premium. | OBJ-02 | Bắt buộc | Đã xác nhận | S3, S6, S13 |
| BR-046 | Khách chưa đăng nhập không xem hoặc mua được sản phẩm của khóa premium trong cửa hàng; hệ thống chuyển họ đến trang đăng nhập. | OBJ-01 | Bắt buộc | Đã xác nhận | S15, S16 |
| BR-047 | Danh sách khóa học hiện lời mời "Đăng nhập để xem khóa premium" cho khách chưa đăng nhập, không nêu tên khóa premium. | OBJ-01 | Nên có | Đã xác nhận | S16, S18 |
| BR-020 | Khách phải nhận được khóa miễn phí mà không qua bước thanh toán. | OBJ-02 | Bắt buộc | Đã xác nhận cho giai đoạn 1. Khóa có phí bằng 0 về sau: Q-19. | S3 |
| BR-021 | Quản trị viên phải đặt được mức phí cho từng khóa, kể cả bằng 0. | OBJ-03 | Bắt buộc | Đã xác nhận | S3 |
| BR-022 | Quản trị viên phải tạo và cập nhật được khóa học và câu hỏi. | OBJ-01 | Bắt buộc | Đã xác nhận | S3 |
| BR-023 | Nhân viên phải quản lý được đơn khóa học. | OBJ-02 | Bắt buộc | Đã xác nhận | S3 |
| BR-024 | Khách phải học, luyện tập, thi thử và hoàn thành khóa học được trên website. | OBJ-02 | Bắt buộc | Đã xác nhận | S1, S6 |
| BR-025 | Trọn hành trình khách hàng phải chạy được với các phần ERP mô phỏng, gồm CRM, thanh toán và hóa đơn. | OBJ-04 | Bắt buộc | Đã xác nhận | S3 |
| BR-002 | Quyền học khóa premium phải kết thúc sau 1 năm, tính từ ngày mua với khóa thu phí và từ ngày đăng ký với khóa miễn phí. Khóa trial không có thời hạn. | OBJ-02, OBJ-03 | Bắt buộc | Đã xác nhận | S2, S4, S9, S16, S20 |
| BR-029 | Khách phải đăng ký lại được khóa premium còn miễn phí sau khi quyền học hết hạn. | OBJ-02 | Bắt buộc | Đã xác nhận | S9 |
| BR-030 | Khách phải học tiếp được từ tiến độ cũ và giữ kết quả thi, chứng chỉ cũ khi đăng ký lại hoặc mua lại cùng khóa học bằng cùng tài khoản. | OBJ-02 | Bắt buộc | Đã xác nhận. Số lần thi theo RULE-33. | S10, S11, S12 |
| BR-011 | Quản trị viên nên đặt được thời hạn học cho từng khóa premium, mặc định là 1 năm. | OBJ-03 | Nên có | Đã xác nhận | S5, S20 |
| BR-013 | Khách nên thấy ngày hết hạn và được nhắc trước ngày đó. | OBJ-03 | Nên có | Đã xác nhận; thời điểm nhắc TBD (Q-30) | S5, S20 |

### 8.2 Thêm ở giai đoạn có thu phí

| ID | Yêu cầu | Mục tiêu | Ưu tiên | Trạng thái | Nguồn |
|---|---|---|---|---|---|
| BR-028 | Khách phải thanh toán được cho khóa học bằng thẻ hoặc chuyển khoản, không dùng COD. | OBJ-03 | Bắt buộc | Đã xác nhận | S2, S3, S16 |
| BR-001 | Quyền học của một khóa phải bị khóa khi tiền của khóa đó được hoàn toàn bộ. | OBJ-03 | Bắt buộc | Đã xác nhận | S2, S4, S19 |
| BR-027 | Doanh nghiệp chỉ cho phép hoàn tiền toàn bộ, sau khi nhân viên quản lý đơn hàng phê duyệt. Tiền khóa học được hoàn riêng với tiền sách. | OBJ-03 | Bắt buộc | Đã xác nhận | S4, S17, S19 |
| BR-031 | Khách có khóa miễn phí hết hạn sau khi khóa chuyển sang thu phí phải được tự động gia hạn 1 tháng và nhận yêu cầu trả phí cho 1 năm tiếp theo. | OBJ-03 | Bắt buộc | Đã xác nhận | S10, S11 |
| BR-032 | Khách phải mua lại được khóa thu phí đã hết hạn theo giá hiện hành. | OBJ-03 | Bắt buộc | Đã xác nhận | S10 |

BR-012, BR-015 và BR-016 trong S5 mô tả cách xây dựng nên sẽ chuyển sang SRS.

## 9. Đối chiếu với source code

Kết quả dựa trên việc đọc mã nguồn. Riêng phần hiển thị khóa trial và premium đã được chạy thử trên Odoo 20 (S15).

| Nhu cầu | Hiện có ở đâu | Việc cần làm |
|---|---|---|
| Khóa học, bài học, quiz, bài thi | Odoo tiêu chuẩn | Thiết lập |
| Hiển thị khóa học theo trạng thái đăng nhập (BR-018, BR-019) | Odoo tiêu chuẩn có thiết lập hiển thị cho từng khóa: khóa trial chọn "Public", khóa premium chọn "Signed In". | Thiết lập |
| Chặn xem và mua sản phẩm của khóa premium khi chưa đăng nhập (BR-046) | Khóa premium không hiện trong danh sách cửa hàng. Tuy nhiên, khách có link trang sản phẩm vẫn xem được tên khóa, thêm vào giỏ và đến bước đặt hàng. | Làm mới, cần có từ giai đoạn 1 |
| Lời mời đăng nhập (BR-047) | **Chưa có** trong Odoo và source code dự án | Làm mới, cần có từ giai đoạn 1 |
| Không dùng COD cho đơn có khóa thu phí (RULE-36) | Odoo vẫn cho chọn COD khi đơn có cả sách và khóa thu phí, và mở khóa học trước khi thu được tiền. | Làm mới, cần có ở giai đoạn thu phí |
| Mua sách không cần tài khoản (RULE-37) | Odoo tiêu chuẩn có thiết lập chung cho cả cửa hàng. | Thiết lập, dùng cùng BR-046 |
| Chuyển đến trang đăng nhập khi mở link khóa premium (RULE-34) | Odoo tiêu chuẩn đưa khách về trang danh sách khóa học kèm thông báo, không đưa đến trang đăng nhập. | Làm mới, cần có từ giai đoạn 1 |
| Làm lại quiz của bài đã hoàn thành | Source code dự án: `website_slides_quiz_retake` | Thiết lập |
| Giải thích đáp án và làm lại câu sai | Source code dự án: `survey_answer_review` | Thiết lập |
| Một khóa học có nhiều lộ trình | Source code dự án: `website_slides_track` | Thiết lập |
| Giao diện cửa hàng | Source code dự án: `streamline_ecommerce_theme` | Thiết lập |
| Xác nhận đơn thì mở khóa học | Odoo tiêu chuẩn | Thiết lập |
| Đơn có tổng tiền bằng 0 | Odoo tiêu chuẩn xác nhận đơn mà không cần giao dịch thanh toán. Khách vẫn đi qua giỏ hàng và bước đặt hàng. | Thiết lập |
| Quyền học 1 năm (BR-002) | **Chưa có** trong Odoo và source code dự án | Làm mới, cần có từ giai đoạn 1 |
| Đăng ký lại khi hết hạn (BR-029) | Đăng ký khóa học đã có trong Odoo tiêu chuẩn. Trạng thái hết hạn chưa có. | Làm mới cùng BR-002 |
| Giữ tiến độ, kết quả thi và chứng chỉ (BR-030) | Odoo tiêu chuẩn khôi phục tiến độ khi khách vào lại cùng khóa học. Bài thi cũ vẫn được lưu nhưng bị tách khỏi khóa học khi quyền học đóng. | Tận dụng phần tiến độ. Kiểm tra và bổ sung việc hiển thị kết quả thi, chứng chỉ cũ. |
| Tự động gia hạn 1 tháng và yêu cầu trả phí (BR-031) | **Chưa có** trong Odoo và source code dự án | Làm mới, cần có ở giai đoạn thu phí |
| Mua lại khi hết hạn (BR-032) | Mua khóa học đã có trong Odoo tiêu chuẩn. Nút mua hiện lại khi khách không còn quyền học. | Dùng cùng BR-002 |
| Hoàn tiền thì khóa quyền học (BR-001) | **Chưa có** trong Odoo và source code dự án | Làm mới, cần có ở giai đoạn thu phí. Phải khóa theo từng khóa học, không theo cả đơn. |
| Xem chứng chỉ cũ khi quyền học đã đóng (RULE-39) | Odoo vẫn lưu kết quả thi, nhưng chứng chỉ có thể không còn hiện trên hồ sơ học viên. | Kiểm tra và bổ sung phần hiển thị |

## 10. Kỳ vọng chung

| Lĩnh vực | Kỳ vọng |
|---|---|
| Dữ liệu cá nhân | Tài khoản khách hàng chứa dữ liệu cá nhân. Cần xác nhận quy định pháp luật áp dụng (Q-20). |
| Bản quyền nội dung | Doanh nghiệp phải có quyền bán từng khóa học (Q-21). |
| Ngôn ngữ, thời gian hoạt động, số người dùng | TBD (Q-16) |

## 11. Giả định, ràng buộc và phụ thuộc

| ID | Loại | Nội dung | Nếu sai |
|---|---|---|---|
| A-01 | Giả định | Ngày mua là ngày đơn hàng được xác nhận, vì Odoo mở quyền học vào lúc đó. Với chuyển khoản, đơn chỉ được xác nhận sau khi nhận được tiền. | Phải lưu ngày nhận tiền riêng để tính thời hạn |
| C-01 | Ràng buộc | Giải pháp dùng Odoo Community 20, theo source code hiện có (S9). | Không áp dụng |
| C-02 | Ràng buộc | Các phần ERP được mô phỏng. | Không áp dụng |

## 12. Rủi ro

Khả năng xảy ra và mức ảnh hưởng là nhận định ban đầu, cần rà soát.

| ID | Rủi ro | Khả năng | Ảnh hưởng | Cách xử lý |
|---|---|---|---|---|
| R-01 | Phần ERP mô phỏng hoạt động khác với ERP thật được chọn sau này. | Cao | Cao | Thống nhất dữ liệu trao đổi với từng phần mô phỏng trong SRS. |
| R-02 | Khách nhận khóa miễn phí ở giai đoạn 1 nghĩ rằng khóa đó miễn phí mãi. | Trung bình | Trung bình | Thông báo thời hạn 1 năm khi khách đăng ký và giải thích quy tắc RULE-31 khi khóa chuyển sang thu phí. |
| R-03 | Khách học gần hết khóa rồi yêu cầu hoàn tiền toàn bộ. | Trung bình | Cao | Nhân viên xem xét từng yêu cầu trước khi phê duyệt (RULE-38). Nên cho nhân viên thấy tiến độ học của khách. |

## 13. Triển khai, chi phí và quản trị

| Chủ đề | Nội dung |
|---|---|
| Triển khai | Giai đoạn 1 với khóa miễn phí, sau đó đến giai đoạn có thu phí. Ngày: TBD (Q-16). |
| Đào tạo | Nhân viên đơn hàng và quản trị viên cần được hướng dẫn. Kế hoạch: TBD. |
| Chi phí và lợi ích | Chưa ước tính vì chưa có ngân sách và số liệu bán hàng (Q-16). |
| Đánh giá kết quả | Sau mỗi giai đoạn, theo các chỉ số ở mục 3 |
| Quản lý thay đổi | Thay đổi quy tắc đã xác nhận cần nhà tài trợ phê duyệt. Quy trình: TBD (Q-15). |

## 14. Câu hỏi mở

Group1_AIBA03 phụ trách các câu hỏi cho đến khi có nhà tài trợ dự án. Q-04 đến Q-07, Q-11 và Q-14 vẫn mở trong S5 và không cản trở tài liệu này. Cột "Hướng đang dùng" áp dụng cho đến khi có câu trả lời khác.

| ID | Câu hỏi | Hướng đang dùng | Ảnh hưởng đến |
|---|---|---|---|
| Q-15 | Ai là nhà tài trợ và ai phê duyệt thay đổi? | TBD | Phê duyệt tài liệu |
| Q-16 | Chỉ tiêu, thời gian, ngân sách và số người dùng dự kiến là gì? | TBD | Mục 3 |
| Q-18 | Quy trình bán sách hiện tại có giữ nguyên không? | Giữ nguyên | Phạm vi |
| Q-19 | Sau giai đoạn 1, khóa có phí bằng 0 có tiếp tục bỏ qua thanh toán không? | Có, khi tổng cả đơn bằng 0, như Odoo tiêu chuẩn | BR-020 |
| Q-20 | Quy định nào về dữ liệu cá nhân được áp dụng? | TBD | Mục 10 |
| Q-21 | Ai sở hữu bản quyền nội dung khóa học? | TBD | Ra mắt |
| Q-30 | Nhắc khách trước ngày hết hạn bao lâu? | TBD | BR-013 |

## 15. Thuật ngữ

| Thuật ngữ | Ý nghĩa |
|---|---|
| Khóa trial | Loại khóa học ai cũng nhìn thấy, kể cả khi chưa đăng nhập. Không có thời hạn học. |
| Khóa premium | Loại khóa học chỉ khách đã đăng nhập mới nhìn thấy. Ở giai đoạn 1 vẫn miễn phí. |
| Giai đoạn có thu phí | Giai đoạn sau giai đoạn 1, khi khóa học có mức phí. Ngày bắt đầu TBD. |
| Mô phỏng (mock up) | Giả lập để trình diễn, không kết nối với hệ thống thật |
| Quyền học | Quyền mở bài học và bài thi của một khóa học |
| Tự động gia hạn | 1 tháng học thêm mà hệ thống tự cấp khi khóa miễn phí đã chuyển sang thu phí |

## 16. Phê duyệt

| Họ tên | Vai trò | Quyết định | Ngày |
|---|---|---|---|
| TBD | Nhà tài trợ dự án | | |
| TBD | Chủ nghiệp vụ | | |
