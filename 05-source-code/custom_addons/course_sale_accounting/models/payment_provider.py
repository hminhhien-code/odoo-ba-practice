from odoo import api, models

from odoo.addons.payment import utils as payment_utils


class PaymentProvider(models.Model):
    _inherit = 'payment.provider'

    def _get_code(self):
        if self.code == 'custom' and self.custom_mode == 'cash_on_delivery':
            return self.custom_mode
        return super()._get_code()

    @api.model
    def _find_available_providers(self, *args, sale_order_id=None, report=None, **kwargs):
        """Hide cash on delivery when the order has a paid course: the order is confirmed before the
        cash is collected, which would open the course before it is paid.
        """
        providers = super()._find_available_providers(
            *args, sale_order_id=sale_order_id, report=report, **kwargs)
        order = self.env['sale.order'].browse(sale_order_id).exists() if sale_order_id else None
        if order and order._has_paid_course():
            cod_providers = providers.filtered(lambda p: p.custom_mode == 'cash_on_delivery')
            payment_utils.add_to_report(
                report, cod_providers, available=False,
                reason=self.env._("Paid courses cannot be paid on delivery"))
            providers -= cod_providers
        return providers

    def _get_payment_method_outstanding_account_id(self, payment_method_id):
        """Staff confirm bank transfers and cash on delivery once the money is in the bank, so they are
        posted on the bank account. Odoo leaves them without account, which creates no entry.
        """
        if self.custom_mode in ('wire_transfer', 'cash_on_delivery'):
            return self.journal_id.default_account_id.id
        return super()._get_payment_method_outstanding_account_id(payment_method_id)

    @api.model
    def _setup_manual_payment_accounting(self):
        """Set the bank account on the providers that exist before this module."""
        providers = self.search([('custom_mode', 'in', ('wire_transfer', 'cash_on_delivery'))])
        for provider in providers.filtered('journal_id'):
            provider._ensure_payment_method_line()
            lines = provider.journal_id.inbound_payment_method_line_ids.filtered(
                lambda line: line.payment_provider_id == provider and not line.payment_account_id)
            lines.payment_account_id = provider.journal_id.default_account_id
