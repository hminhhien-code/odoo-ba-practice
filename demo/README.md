# Hướng dẫn demo cửa hàng khóa học Odoo 20

Bộ này chạy Odoo Community 20.0 cùng bốn module trong `05-source-code/custom_addons/` trên GitHub Codespaces, kèm một khóa học mẫu. Chỉ dùng để demo, không dùng để bán thật.

## 1. Chuẩn bị một lần, trước ngày trình bày

| Bước | Việc cần làm |
|---|---|
| 1 | Vào [Settings > Codespaces](https://github.com/settings/codespaces), mục **Default idle timeout**, đặt **240** phút rồi bấm **Save**. Phải làm trước bước 2, vì cài đặt này chỉ áp dụng cho codespace tạo sau đó. Mặc định là 30 phút không thao tác thì máy tự tắt. |
| 2 | [Tạo codespace](https://codespaces.new/hminhhien-code/odoo-ba-practice), chọn máy **2-core** rồi bấm **Create codespace**. |
| 3 | Chờ cài đặt xong. Khi xong, thông báo về cổng 8069 hiện ra. |
| 4 | Mở thẻ **PORTS**, dòng **Odoo demo (8069)**, bấm biểu tượng quả địa cầu để mở website. |
| 5 | Mở file `demo/.run/tai-khoan.txt` để lấy tài khoản `admin` và `hocvien`. Mật khẩu được tạo ngẫu nhiên, nên hãy lưu lại. |
| 6 | Tập thử theo mục 3, sau đó chạy `bash demo/reset.sh` trong thẻ **TERMINAL** để xóa đơn hàng thử. |

## 2. Mở lại vào ngày trình bày (thứ 7 và chủ nhật)

Làm trước giờ trình bày khoảng 15 phút:

1. Vào [github.com/codespaces](https://github.com/codespaces) và bấm vào codespace đã tạo. **Không tạo codespace mới.**
2. Chờ một lát. Odoo tự bật lại và dữ liệu vẫn còn.
3. Trong thẻ **TERMINAL**, chạy `bash demo/reset.sh`. Lệnh này đưa dữ liệu về như ban đầu, để tài khoản học viên lại là người chưa mua khóa học. Mật khẩu không đổi.
4. Mở website từ thẻ **PORTS**, cổng 8069. Đăng nhập `hocvien` ở cửa sổ thường và `admin` ở cửa sổ ẩn danh.
5. Giữ thẻ codespace mở trong lúc trình bày.

Trình bày xong, vào [github.com/codespaces](https://github.com/codespaces), bấm **...** cạnh codespace, chọn **Stop codespace** để không tốn giờ miễn phí. **Không chọn Delete**, vì sẽ mất dữ liệu.

**Người xem muốn tự mở website:** trong thẻ **PORTS**, bấm chuột phải vào cổng 8069, chọn **Port Visibility > Public**, rồi gửi địa chỉ cho họ. Kiểm tra lại mục này mỗi lần mở lại codespace. Mặc định chỉ bạn mở được.

## 3. Kịch bản demo (khoảng 15 phút)

| # | Vai | Thao tác | Điều cần nói |
|---|---|---|---|
| 1 | Học viên | Mở trang chủ, rồi vào **Cửa hàng** | Giao diện cửa hàng và sản phẩm mẫu do module `streamline_ecommerce_theme` tạo |
| 2 | Học viên | Vào **Khóa học**, mở "Nhập môn phân tích nghiệp vụ (khóa mẫu)" | Khóa học có giá bán. Chưa mua thì chỉ mở được bài "Xem trước miễn phí" |
| 3 | Học viên | Bấm **Thêm vào giỏ**, mở giỏ hàng, bấm **Thanh toán** | Khóa học dùng chung giỏ hàng và đơn hàng của Odoo |
| 4 | Học viên | Chọn trạng thái **Thành công**, bấm **Pay now** và chờ vài giây | Cổng thanh toán giả lập, không trừ tiền thật |
| 5 | Học viên | Ở trang cảm ơn, bấm **Bắt đầu học** | Quyền học được mở ngay sau khi thanh toán, không cần duyệt tay |
| 6 | Học viên | Bấm **Đổi lộ trình**, chọn "Tester chuyển sang BA" | Một khóa có nhiều lộ trình: một bài học được thay bằng bài khác. Module `website_slides_track` |
| 7 | Học viên | Mở bài "Xác định các bên liên quan", vào **Quiz**, trả lời đúng cả hai câu, rồi bấm **Làm lại trắc nghiệm** | Odoo gốc khóa quiz sau khi làm xong. Module `website_slides_quiz_retake` cho học viên làm lại |
| 8 | Học viên | Mở bài "Luyện tập", cố ý trả lời sai một câu và làm hết 6 câu | Lời giải thích hiện ngay sau từng câu. Module `survey_answer_review` |
| 9 | Học viên | Mở bài "Ôn lại câu sai" | Chỉ hiện lại câu vừa trả lời sai |
| 10 | Quản trị | Vào `/odoo`, mở **Trang web > Thương mại điện tử > Đơn hàng** | Đơn hàng đã được xác nhận tự động |
| 11 | Quản trị | Mở **Học online**, bấm vào khóa học | Theo dõi số học viên, tiến độ và doanh thu |

## 4. Những điều bản demo chưa có

| Nội dung | Tình trạng |
|---|---|
| Hết hạn quyền học sau 1 năm | Chưa có module nào làm phần này |
| Khóa quyền học khi hoàn tiền | Chưa có. Đã thử: xuất hóa đơn điều chỉnh toàn bộ và hủy đơn, học viên vẫn mở được khóa học |
| Thanh toán thật | Đang dùng cổng giả lập của Odoo |
| Gửi email | Chưa có máy chủ gửi email |
| Khóa lái xe và Streamline English | Không đưa vào, vì nguồn không có trong repository và Streamline thuộc bản quyền Oxford |
| Bản dịch | Một số chữ của Odoo vẫn là tiếng Anh, ví dụ "Pay now" |

Giá 499.000 ₫, mức đạt 70% và thời gian làm bài 10 phút là **số mẫu**, không phải quy định đã chốt.

## 5. Khi có sự cố

| Hiện tượng | Cách xử lý |
|---|---|
| Website không mở được | Chạy `bash demo/start.sh`. Nếu vẫn lỗi, xem `demo/.run/odoo.log` |
| Báo "Chưa dựng xong bản demo" | Chạy `bash demo/setup.sh`, rồi `bash demo/start.sh` |
| Codespace tạo trước ngày 23/12/2026, mở bài học bị báo lỗi 403 | Chạy `git pull`, rồi `bash demo/reset.sh`. Không cần tạo codespace mới, mật khẩu không đổi |
| Học viên đã mua khóa học từ lần demo trước | Chạy `bash demo/reset.sh` |
| Muốn dựng lại hoàn toàn | Chạy `bash demo/stop.sh`, `bash demo/setup.sh`, rồi `bash demo/start.sh`. Mật khẩu sẽ đổi |
| Mạng tại nơi trình bày yếu | Quay sẵn video màn hình của mục 3 để dự phòng |

## 6. Các file

| File | Việc làm |
|---|---|
| `.devcontainer/devcontainer.json` | Cấu hình Codespaces |
| `demo/setup.sh` | Cài Odoo, tạo cơ sở dữ liệu và dữ liệu mẫu |
| `demo/start.sh`, `demo/stop.sh` | Bật và tắt Odoo |
| `demo/reset.sh` | Đưa dữ liệu demo về ban đầu |
| `demo/tao_du_lieu_mau.py` | Nội dung khóa học mẫu |

Commit Odoo đã ghim nằm trong `demo/common.sh`. Đây là bản nhánh 20.0 ngày 22/12/2026, mới hơn commit `a84a2d9` ghi trong `README.md` ở gốc.
