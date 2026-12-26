from . import models, wizard


def _post_init_hook(env):
    env['res.company'].search([('chart_template', '=', 'vn')])._setup_vn_course_accounting()
    env['payment.provider']._setup_manual_payment_accounting()
