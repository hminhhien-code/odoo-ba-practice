from odoo import api, models

from odoo.addons.payment import utils as payment_utils


class PaymentProvider(models.Model):
    _inherit = 'payment.provider'

    @api.model
    def _find_available_providers(self, company_id, partner_id, amount, *args, sale_order_id=None, report=None, **kwargs):
        available_providers = super()._find_available_providers(
            company_id, partner_id, amount, *args, sale_order_id=sale_order_id, report=report, **kwargs,
        )
        sale_order = sale_order_id and self.env['sale.order'].browse(sale_order_id).exists()
        if sale_order and any(product.service_tracking == 'course' for product in sale_order.order_line.product_id):
            cod_providers = available_providers.filtered(lambda p: p.custom_mode == 'cash_on_delivery')
            available_providers -= cod_providers
            payment_utils.add_to_report(
                report, cod_providers, available=False,
                reason=self.env._("Cash on delivery is not allowed for courses"),
            )
        return available_providers
