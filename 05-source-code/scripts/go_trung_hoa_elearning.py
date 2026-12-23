# Gỡ trung hòa (neutralize) cho bản thử streamline_elearning, để bản thử gửi được email
# qua một hộp thư thử như Mailtrap.
#
# streamline_elearning được sao chép từ streamline_vn và Odoo đã trung hòa bản sao này:
# đặt cờ database.is_neutralized, bật hai view hiện dòng "Cơ sở dữ liệu được vô hiệu hóa để
# kiểm thử" (web.neutralize_banner, website.neutralize_ribbon), thêm máy chủ thư giả "neutralization - disable emails" để chặn mọi email, và tắt gần hết
# các tác vụ tự động (cron), trong đó có cron gửi hàng đợi email.
#
# Script làm:
# - xóa cờ database.is_neutralized và tắt hai view hiện dòng thông báo;
# - xóa máy chủ thư giả (máy chủ thư thật thì giữ nguyên);
# - bật/tắt từng cron theo đúng trạng thái của cron cùng mã trong streamline_vn. Cron chỉ có
#   ở bản thử (module cài sau khi sao chép) thì giữ nguyên, vì chúng không bị trung hòa.
#
# Script không đụng tới:
# - nhà cung cấp thanh toán: vẫn ở chế độ thử (is_live = False), không thu tiền thật;
# - robots.txt vẫn chặn máy tìm kiếm, phương thức giao hàng của bên ngoài vẫn tắt;
# - máy chủ thư Mailtrap: tự thêm trong Thiết lập > Thiết lập chung > Máy chủ gửi Email
#   (lệnh và thông số ở 05-source-code/scripts/README.md).
#
# Cần streamline_vn trên cùng máy chủ PostgreSQL để đọc trạng thái cron. Chạy từ thư mục
# "OdooCE20" (lệnh ở 05-source-code/scripts/README.md). Chạy lại được.
import odoo

DB_CHO_PHEP = 'streamline_elearning'
DB_GOC = 'streamline_vn'
TEN_MAY_CHU_GIA = 'neutralization - disable emails'
VIEW_THONG_BAO = ('web.neutralize_banner', 'website.neutralize_ribbon')


def trang_thai_cron_goc():
    """Trả về {mã cron: đang bật} của DB_GOC."""
    with odoo.sql_db.db_connect(DB_GOC).cursor() as cr:
        cr.execute("""
            SELECT d.module || '.' || d.name, c.active
              FROM ir_cron c
              JOIN ir_model_data d ON d.model = 'ir.cron' AND d.res_id = c.id
        """)
        return dict(cr.fetchall())


def chay(env):
    if env.cr.dbname != DB_CHO_PHEP:
        raise SystemExit(f'Dừng lại: script chỉ chạy trên {DB_CHO_PHEP}, không phải {env.cr.dbname}.')
    goc = trang_thai_cron_goc()

    tham_so = env['ir.config_parameter'].sudo()
    if tham_so.get_bool('database.is_neutralized'):
        tham_so.search([('key', '=', 'database.is_neutralized')]).unlink()
        print('Đã xóa cờ database.is_neutralized.')
    else:
        print('Cờ database.is_neutralized không còn.')

    cac_view = env['ir.ui.view'].sudo().with_context(active_test=False).search(
        [('key', 'in', VIEW_THONG_BAO), ('active', '=', True)])
    if cac_view:
        cac_view.active = False
        print(f'Đã tắt view thông báo: {", ".join(cac_view.mapped("key"))}.')

    may_chu_gia = env['ir.mail_server'].sudo().with_context(active_test=False).search(
        [('name', '=', TEN_MAY_CHU_GIA)])
    if may_chu_gia:
        may_chu_gia.unlink()
        print(f'Đã xóa máy chủ thư giả "{TEN_MAY_CHU_GIA}".')

    cac_cron = env['ir.cron'].sudo().with_context(active_test=False).search([])
    ma_cron = cac_cron.get_external_id()
    bat, tat, giu = [], [], []
    for cron in cac_cron:
        ma = ma_cron.get(cron.id)
        if ma not in goc:
            giu.append(cron)
        elif goc[ma] != cron.active:
            cron.active = goc[ma]
            (bat if goc[ma] else tat).append(cron)
    print(f'Cron: bật {len(bat)}, tắt {len(tat)}, giữ nguyên {len(giu)} (chỉ có ở bản thử).')
    for cron in bat:
        print(f'  + {cron.cron_name}')
    for cron in tat:
        print(f'  - {cron.cron_name}')
    print(f'Đang bật: {len(cac_cron.filtered("active"))}/{len(cac_cron)} cron.')

    cho_gui = env['mail.mail'].sudo().search_count([('state', '=', 'outgoing')])
    print(f'Email đang chờ gửi: {cho_gui}. Thêm máy chủ thư xong, cron gửi email sẽ gửi chúng.')
    may_chu = env['ir.mail_server'].sudo().search([])
    if not may_chu:
        print('Chưa có máy chủ thư đi: email sẽ nằm trong hàng đợi và báo lỗi cho tới khi thêm Mailtrap.')
    if not env.company.alias_domain_id and not tham_so.get_str('mail.default.from'):
        print('Chưa đặt Tên miền bí danh: email không có người gửi (thông báo huy hiệu, thứ hạng...) sẽ '
              'báo lỗi "You must either provide a sender address". Đặt trong Thiết lập > Thiết lập chung '
              '> Thảo luận > Tên miền bí danh, ví dụ streamline.vn.')
    env.cr.commit()
    print('Xong. Khởi động lại Odoo để dòng thông báo mất hẳn.')


chay(env)  # noqa: F821  (env do odoo-bin shell cung cấp)
