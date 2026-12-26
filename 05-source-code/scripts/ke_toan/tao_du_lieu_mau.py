# Tạo dữ liệu mẫu cho phần kế toán: sách, khóa học, tồn kho, tài khoản đăng nhập và các đơn hàng.
# dung.sh chạy file này bằng odoo-bin shell trên cơ sở dữ liệu mới.
#
# Giá, thuế suất, phí ship, phí cổng thanh toán, vốn góp và tài khoản kế toán đều là SỐ MẪU.
# Kế toán trưởng phải xác nhận trước khi dùng thật.
import os
import secrets
from pathlib import Path

from dateutil.relativedelta import relativedelta

from odoo import fields
from odoo.fields import Command

DB_CHO_PHEP = 'streamline_ke_toan'
GIA_KHOA_HOC = 499000
PHI_SHIP = 30000
PHI_CONG_THANH_TOAN = 10000
VON_GOP = 100000000
SO_LUONG_NHAP = 50
# Giá vốn mẫu của ba cuốn sách có sẵn trong streamline_ecommerce_theme.
GIA_VON = {
    'product_template_study_skills_books': 140000,
    'product_template_vocabulary_book': 90000,
    'product_template_bilingual_books': 115000,
}


def thue(env, loai, ty_le):
    return env['account.tax'].search([
        ('company_id', '=', env.company.id), ('type_tax_use', '=', loai),
        ('amount', '=', ty_le), ('amount_type', '=', 'percent'),
    ], limit=1, order='sequence, id')


def tao_san_pham(env):
    env.company.account_price_include = 'tax_included'
    nhom_sach = env.ref('course_sale_accounting.product_category_book')
    nhom_khoa = env.ref('course_sale_accounting.product_category_course')

    sach = env['product.product']
    for ma, gia_von in GIA_VON.items():
        san_pham = env.ref(f'streamline_ecommerce_theme.{ma}').product_variant_id
        san_pham.write({
            'is_storable': True,
            'categ_id': nhom_sach.id,
            'invoice_policy': 'delivery',
            'standard_price': gia_von,
            'taxes_id': [Command.set(thue(env, 'sale', 5).ids)],
            'supplier_taxes_id': [Command.set(thue(env, 'purchase', 5).ids)],
        })
        sach |= san_pham
    env.ref('website_sale_slides.default_product_course').is_published = False

    def khoa_hoc(ten, gia):
        san_pham = env['product.product'].create({
            'name': ten,
            'type': 'service',
            'service_tracking': 'course',
            'invoice_policy': 'order',
            'categ_id': nhom_khoa.id,
            'list_price': gia,
            'taxes_id': [Command.set(env.company.account_sale_tax_id.ids)],
            'is_published': True,
        })
        khoa = env['slide.channel'].create({
            'name': ten,
            'user_id': env.ref('base.user_admin').id,
            'enroll': 'payment',
            'product_id': san_pham.id,
            'visibility': 'connected',
            'is_published': True,
            'description': '<p>Khóa học mẫu để thử phần kế toán.</p>',
        })
        env['slide.slide'].create({
            'name': 'Bài 1: Giới thiệu',
            'channel_id': khoa.id,
            'slide_category': 'article',
            'html_content': '<section class="container py-4"><h2>Giới thiệu</h2><p>Bài học mẫu.</p></section>',
            'is_published': True,
        })
        return san_pham

    return sach, khoa_hoc('Tiếng Anh giao tiếp (khóa thu phí mẫu)', GIA_KHOA_HOC), \
        khoa_hoc('Phương pháp tự học (khóa miễn phí mẫu)', 0)


def cau_hinh_thanh_toan(env):
    ngan_hang = env['account.journal'].search([
        ('company_id', '=', env.company.id), ('type', '=', 'bank')], limit=1)
    demo = env['payment.provider'].search([('code', '=', 'demo')], limit=1)
    chuyen_khoan = env['payment.provider'].search([('custom_mode', '=', 'wire_transfer')], limit=1)
    cod = env['payment.provider'].search([('custom_mode', '=', 'cash_on_delivery')], limit=1)
    env['payment.provider'].search([('custom_mode', '=', 'pay_on_invoice')]).is_published = False
    demo.name = 'Thẻ (giả lập)'
    # Nút thanh toán nhanh trong giỏ hàng bỏ qua bước địa chỉ, nên đơn của khách vãng lai mang tên "Public user".
    demo.allow_express_checkout = False
    demo.with_context(active_test=False).payment_method_ids.name = 'Thẻ (giả lập)'
    for cong in demo | chuyen_khoan | cod:
        cong.write({'journal_id': ngan_hang.id, 'is_published': True})
    chuyen_khoan.pending_msg = (
        '<p>Tài khoản nhận tiền: TBD (số mẫu, chưa có tài khoản thật).</p>'
        '<p>Khóa học mở sau khi Streamline Store nhận được tiền.</p>')
    for phuong_thuc in cod.with_context(active_test=False).payment_method_ids:
        phuong_thuc.active = True
    van_chuyen = env['delivery.carrier'].search([], limit=1)
    van_chuyen.write({'fixed_price': PHI_SHIP, 'allow_cash_on_delivery': True, 'is_published': True})
    van_chuyen.product_id.taxes_id = [Command.set(thue(env, 'sale', 8).ids)]
    return ngan_hang, demo, chuyen_khoan, cod, van_chuyen


def tao_tai_khoan(env):
    """Mật khẩu ngẫu nhiên, ghi vào file tai-khoan.txt ngoài git."""
    dong = ['Vai trò | Đăng nhập | Mật khẩu']

    def dat(user, vai_tro):
        mat_khau = secrets.token_urlsafe(9)
        user.password = mat_khau
        dong.append(f'{vai_tro} | {user.login} | {mat_khau}')

    env.ref('base.user_admin').lang = 'vi_VN'
    dat(env.ref('base.user_admin'), 'Quản trị')
    noi_bo = env.ref('base.group_user')
    tao = env['res.users'].with_context(no_reset_password=True).create
    dat(tao({
        'name': 'Kế toán (mẫu)', 'login': 'ketoan', 'lang': 'vi_VN', 'email': 'ketoan@example.com',
        'group_ids': [Command.set((noi_bo | env.ref('account.group_account_user')
                                   | env.ref('account.group_account_manager')).ids)],
    }), 'Kế toán')
    dat(tao({
        'name': 'Nhân viên đơn hàng (mẫu)', 'login': 'donhang', 'lang': 'vi_VN', 'email': 'donhang@example.com',
        'group_ids': [Command.set((noi_bo | env.ref('sales_team.group_sale_salesman_all_leads')
                                   | env.ref('stock.group_stock_user')
                                   | env.ref('account.group_account_invoice')).ids)],
    }), 'Nhân viên đơn hàng')
    khach = env['res.partner']
    for so in range(1, 7):
        user = tao({
            'name': f'Khách mẫu {so}', 'login': f'khach{so}', 'lang': 'vi_VN', 'karma': 3,
            'email': f'khach{so}@example.com',
            'group_ids': [Command.set(env.ref('base.group_portal').ids)],
        })
        user.partner_id.write({
            'phone': '0900000000', 'street': 'Địa chỉ mẫu', 'city': 'Thành phố Hồ Chí Minh',
            'state_id': env.ref('base.state_vn_VN-SG').id, 'zip': '700000',
            'country_id': env.ref('base.vn').id,
        })
        khach |= user.partner_id
        if so == 1:
            dat(user, 'Khách hàng')
    Path(os.environ['TAI_KHOAN_FILE']).write_text('\n'.join(dong) + '\n', encoding='utf-8')
    return khach


def nhap_hang(env, ngan_hang, sach):
    """Vốn góp, mua sách của nhà cung cấp, nhập kho, nhận hóa đơn và trả tiền."""
    env['account.move'].create({
        'move_type': 'entry',
        'ref': 'Vốn góp (số mẫu)',
        'date': fields.Date.today() - relativedelta(months=2, day=1),
        'line_ids': [
            Command.create({'account_id': ngan_hang.default_account_id.id, 'balance': VON_GOP}),
            Command.create({'account_id': env['account.chart.template'].ref('chart4111').id, 'balance': -VON_GOP}),
        ],
    }).action_post()
    don_mua = env['purchase.order'].create({
        'partner_id': env['res.partner'].create({'name': 'Nhà cung cấp sách (mẫu)', 'is_company': True}).id,
        'order_line': [Command.create({
            'product_id': cuon.id, 'product_qty': SO_LUONG_NHAP, 'price_unit': cuon.standard_price,
            'tax_ids': [Command.set(cuon.supplier_taxes_id.with_context(active_test=False).ids)],
        }) for cuon in sach],
    })
    don_mua.button_confirm()
    giao(don_mua.picking_ids)
    don_mua.action_create_invoice()
    hoa_don = don_mua.invoice_ids
    hoa_don.write({'invoice_date': fields.Date.today(), 'ref': 'HD-MAU-001'})
    hoa_don.action_post()
    tra_tien(env, hoa_don, ngan_hang)


def giao(phieu):
    for dong in phieu.move_ids:
        dong.quantity = dong.product_uom_qty
        dong.picked = True
    phieu._action_done()


def tra_tien(env, hoa_don, ngan_hang, ngay=None):
    chieu = 'outbound' if hoa_don.move_type in ('in_invoice', 'out_refund') else 'inbound'
    phuong_thuc = ngan_hang[f'{chieu}_payment_method_line_ids'].filtered(lambda m: m.code == 'manual')[:1]
    phuong_thuc.payment_account_id = phuong_thuc.payment_account_id or ngan_hang.default_account_id
    env['account.payment.register'].with_context(
        active_model='account.move', active_ids=hoa_don.ids,
    ).create({
        'journal_id': ngan_hang.id,
        'payment_method_line_id': phuong_thuc.id,
        'payment_date': ngay or fields.Date.today(),
    }).action_create_payments()


def dat_hang(env, khach, san_pham, van_chuyen=None):
    website = env['website'].search([], limit=1)
    don = env['sale.order'].create({
        'partner_id': khach.id,
        'website_id': website.id,
        'order_line': [Command.create({'product_id': sp.id}) for sp in san_pham],
    })
    if van_chuyen:
        don.set_delivery_line(van_chuyen, PHI_SHIP)
    return don


def giao_dich(env, don, cong):
    return env['payment.transaction'].with_context(payment_safe_write=True).create({
        'provider_id': cong.id,
        'payment_method_id': cong.with_context(active_test=False).payment_method_ids[:1].id,
        'amount': don.amount_total,
        'currency_id': don.currency_id.id,
        'partner_id': don.partner_id.id,
        'operation': 'online_direct',
        'sale_order_ids': [Command.set(don.ids)],
    })


def tra_the(env, don, cong):
    gd = giao_dich(env, don, cong)
    gd._set_done()
    gd._post_process()


def cho_thu_tien(env, don, cong):
    gd = giao_dich(env, don, cong)
    gd._set_pending()
    gd._post_process()


def hoan_tien(env, hoa_don, san_pham, ngan_hang):
    ket_qua = env['account.move.reversal'].with_context(
        active_model='account.move', active_ids=hoa_don.ids,
    ).create({'journal_id': hoa_don.journal_id.id, 'reason': 'Khách yêu cầu hoàn tiền (mẫu)'}).reverse_moves()
    hoan = env['account.move'].browse(ket_qua['res_id'])
    hoan.invoice_line_ids.filtered(lambda dong: dong.product_id != san_pham).unlink()
    hoan.action_post()
    tra_tien(env, hoan, ngan_hang)


def don_cu(env, khach, khoa_hoc, ngan_hang):
    """Đơn của tháng trước, để thấy phần doanh thu đã được phân bổ."""
    ngay = fields.Date.today() - relativedelta(months=1, day=10)
    don = dat_hang(env, khach, khoa_hoc)
    don.date_order = ngay
    don.action_confirm()
    hoa_don = don._create_invoices()
    hoa_don.invoice_date = ngay
    hoa_don.action_post()
    tra_tien(env, hoa_don, ngan_hang, ngay)
    return hoa_don


def chay(env):
    if env.cr.dbname != DB_CHO_PHEP:
        raise SystemExit(f'Dừng lại: script chỉ chạy trên {DB_CHO_PHEP}, không phải {env.cr.dbname}.')
    env = env(context=dict(env.context, lang='vi_VN', tracking_disable=True, skip_sale_auto_invoice_send=True))
    vi = env['res.lang']._activate_lang('vi_VN')
    env['website'].search([], limit=1).write({
        'name': 'Streamline Store (demo kế toán)', 'language_ids': [Command.link(vi.id)], 'default_lang_id': vi.id})
    env['website.menu'].search([('url', '=', '/slides')]).write({'name': 'Khóa học'})

    # Số điện thoại là số giả: không gửi SMS khi giao hàng.
    env.company.stock_text_confirmation = False

    sach, khoa_phi, khoa_mien_phi = tao_san_pham(env)
    ngan_hang, demo, chuyen_khoan, cod, van_chuyen = cau_hinh_thanh_toan(env)
    khach = tao_tai_khoan(env)
    nhap_hang(env, ngan_hang, sach)

    # 1. Đơn hỗn hợp trả thẻ, đã giao sách.
    don = dat_hang(env, khach[1], sach[0] | khoa_phi, van_chuyen)
    tra_the(env, don, demo)
    giao(don.picking_ids)
    # 2. Đơn sách COD, đã giao và đã nhận tiền từ đơn vị vận chuyển.
    don = dat_hang(env, khach[2], sach[1], van_chuyen)
    cho_thu_tien(env, don, cod)
    giao(don.picking_ids)
    don.action_confirm_payment_received()
    # 3. Khóa học trả bằng chuyển khoản, đang chờ nhân viên xác nhận nhận tiền.
    cho_thu_tien(env, dat_hang(env, khach[3], khoa_phi), chuyen_khoan)
    # 4. Khóa miễn phí: không thanh toán, không bút toán.
    dat_hang(env, khach[3], khoa_mien_phi).action_confirm()
    # 5. Khóa mua tháng trước, vẫn đang học.
    don_cu(env, khach[4], khoa_phi, ngan_hang)
    # 6. Khóa mua tháng trước, hôm nay hoàn tiền.
    hoan_tien(env, don_cu(env, khach[5], khoa_phi, ngan_hang), khoa_phi, ngan_hang)
    # 7. Cổng thanh toán chuyển tiền thẻ của đơn 1 về ngân hàng, đã trừ phí.
    env['payment.settlement'].create({'journal_id': ngan_hang.id, 'fee': PHI_CONG_THANH_TOAN}).action_settle()

    env['ir.qweb']._pregenerate_assets_bundles()
    env.cr.commit()
    print('Đã tạo dữ liệu mẫu cho phần kế toán.')


chay(env)  # noqa: F821  (env do odoo-bin shell cung cấp)
