# Bán khóa "Streamline English Departures" giá 10.000 đồng, trả bằng chuyển khoản (CR-02 của BRD).
#
# Luồng: học viên mua khóa trên website và chọn chuyển khoản -> Odoo tạo đơn ở trạng thái
# "đã gửi báo giá", học viên chưa vào học được -> kế toán thấy tiền về, mở đơn và bấm
# "Xác nhận" -> Odoo ghi danh học viên -> kế toán tạo hóa đơn và ghi nhận thanh toán vào sổ
# ngân hàng.
#
# Script làm:
# - bật phương thức chuyển khoản, gắn tài khoản ngân hàng của công ty (số giả định, phải thay);
# - tạo sản phẩm khóa học 10.000 đồng, chưa tính thuế (shop chưa đặt thuế GTGT);
# - đổi khóa sang "ghi danh khi thanh toán" và cho mọi người xem;
# - tạo tài khoản kế toán thử và học viên thử thứ hai (chưa ghi danh) để thử mua.
#
# Cần cài trước: website_sale_slides và website_sale_slides_no_cod (module này ẩn COD khi
# giỏ có khóa học, vì COD xác nhận đơn ngay mà chưa thu tiền).
#
# Chỉ dùng trên bản thử: sách và bài nghe thuộc bản quyền Oxford University Press, chưa
# được phép bán (CR-02, điều kiện trước khi đưa lên mạng).
#
# Chạy từ thư mục "OdooCE20" (lệnh ở 05-source-code/scripts/README.md). Chạy lại được.

DB_CHO_PHEP = 'streamline_elearning'
TEN_KHOA = 'Streamline English Departures (bản thử nội bộ)'
TEN_SAN_PHAM = 'Khóa học Streamline English Departures'
GIA = 10000
NGAN_HANG = 'Ngân hàng giả định (cần thay)'
SO_TAI_KHOAN = '0000000000'
CHU_TAI_KHOAN = 'CONG TY STREAMLINE'
KE_TOAN = ('ketoan', 'ketoan123', 'Kế toán thử')
HOC_VIEN_MUA = ('hocvien2', 'hocvien123', 'Học viên thử mua khóa')
LOI_NHAN_CHO = '''<p>Vui lòng chuyển khoản <strong>đúng số tiền</strong> vào tài khoản dưới đây và ghi
<strong>mã đơn hàng</strong> ở nội dung chuyển khoản.</p>
<p>Khóa học được mở ngay sau khi kế toán xác nhận đã nhận tiền, thường trong giờ làm việc
cùng ngày.</p>'''

if env.cr.dbname != DB_CHO_PHEP:
    raise SystemExit(f'Dừng lại: script chỉ chạy trên {DB_CHO_PHEP}, không chạy trên {env.cr.dbname}.')
thieu = {'website_sale_slides', 'website_sale_slides_no_cod'} - set(
    env['ir.module.module'].search([('state', '=', 'installed')]).mapped('name'))
if thieu:
    raise SystemExit(f'Dừng lại: cần cài trước {", ".join(sorted(thieu))}.')

env = env(context=dict(env.context, lang='vi_VN'))
cong_ty = env.company

# 1. Tài khoản ngân hàng của công ty và phương thức chuyển khoản
tai_khoan = env['res.partner.bank'].search([
    ('partner_id', '=', cong_ty.partner_id.id), ('account_number', '=', SO_TAI_KHOAN)], limit=1)
if not tai_khoan:
    tai_khoan = env['res.partner.bank'].create({
        'partner_id': cong_ty.partner_id.id,
        'account_number': SO_TAI_KHOAN,
        'holder_name': CHU_TAI_KHOAN,
        'bank_name': NGAN_HANG,
    })
# Odoo không ghi sổ hóa đơn có tài khoản công ty chưa được tin cậy. Trên hệ thống thật,
# người quản trị đối chiếu số tài khoản thật rồi mới bấm "Trust Bank Account".
tai_khoan.with_user(env.ref('base.user_admin')).allow_out_payment = True

chuyen_khoan = env.ref('payment.payment_provider_transfer')
chuyen_khoan.payment_method_ids.with_context(active_test=False).active = True
chuyen_khoan.write({
    'name': 'Chuyển khoản ngân hàng',
    'active': True,
    'is_published': True,
    'partner_bank_id': tai_khoan.id,
    'pending_msg': LOI_NHAN_CHO,
    'so_reference_type': 'so_name',
})

# 2. Sản phẩm khóa học
san_pham = env['product.template'].search([('name', '=', TEN_SAN_PHAM)], limit=1)
gia_tri = {
    'name': TEN_SAN_PHAM,
    'type': 'service',
    'service_tracking': 'course',
    'invoice_policy': 'order',
    'list_price': GIA,
    'sale_ok': True,
    'taxes_id': [(5, 0, 0)],
    # Odoo chỉ tự đăng sản phẩm khi khóa đổi trạng thái đăng; khóa này đã đăng từ trước,
    # nên phải đăng sản phẩm ở đây, nếu không khách mở trang khóa sẽ bị lỗi 403.
    'is_published': True,
}
if san_pham:
    san_pham.write(gia_tri)
else:
    san_pham = env['product.template'].create(gia_tri)

# 3. Khóa học: ghi danh khi thanh toán, ai cũng xem được trang khóa
khoa = env['slide.channel'].with_context(active_test=False).search([('name', '=', TEN_KHOA)])
if len(khoa) != 1:
    raise SystemExit(f'Dừng lại: tìm thấy {len(khoa)} khóa tên "{TEN_KHOA}", cần đúng một khóa.')
khoa.write({
    'visibility': 'public',
    'enroll': 'payment',
    'product_id': san_pham.product_variant_id.id,
})


# 4. Tài khoản thử
def lay_hoac_tao_nguoi_dung(login, mat_khau, ten, nhom):
    nguoi_dung = env['res.users'].with_context(active_test=False).search([('login', '=', login)])
    if not nguoi_dung:
        nguoi_dung = env['res.users'].with_context(no_reset_password=True).create({
            'login': login, 'name': ten, 'password': mat_khau, 'group_ids': [(6, 0, nhom.ids)],
        })
    return nguoi_dung


ke_toan = lay_hoac_tao_nguoi_dung(*KE_TOAN, env.ref('base.group_user')
                                  | env.ref('account.group_account_invoice')
                                  | env.ref('sales_team.group_sale_salesman_all_leads'))
hoc_vien = lay_hoac_tao_nguoi_dung(*HOC_VIEN_MUA, env.ref('base.group_portal'))

env.cr.commit()
print(f'Khóa {khoa.id}: ghi danh "{khoa.enroll}", xem "{khoa.visibility}", '
      f'sản phẩm {san_pham.product_variant_id.id} giá {san_pham.list_price:,.0f} đ.')
print(f'Chuyển khoản: {chuyen_khoan.name} (id {chuyen_khoan.id}), tài khoản {tai_khoan.account_number}.')
print(f'Kế toán thử: {ke_toan.login} (id {ke_toan.id}). Học viên thử mua: {hoc_vien.login} (id {hoc_vien.id}).')
