# Đặt công ty ở Việt Nam và dùng VND trước khi cài kế toán. dung.sh chạy file này bằng odoo-bin shell.
vnd = env.ref('base.VND')
vnd.active = True
env.company.write({
    'name': 'Streamline Store (demo)',
    'country_id': env.ref('base.vn').id,
    'currency_id': vnd.id,
})
env.cr.commit()
