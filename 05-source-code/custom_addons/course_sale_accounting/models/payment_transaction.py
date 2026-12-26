from odoo import _, models
from odoo.exceptions import UserError

from odoo.addons.payment_custom import const


class PaymentTransaction(models.Model):
    _inherit = 'payment.transaction'

    def _filtered_awaiting_receipt(self):
        """Transactions whose money is received outside Odoo and confirmed by staff."""
        return self.filtered(
            lambda tx: tx.state == 'pending'
            and tx.provider_id.custom_mode in ('wire_transfer', 'cash_on_delivery'))

    def _confirm_receipt(self):
        """Record that the money of these transactions was received in full."""
        # Nothing is sent to a payment provider here, so the update can be rolled back safely.
        transactions = self._filtered_awaiting_receipt().with_context(payment_safe_write=True)
        if not transactions:
            raise UserError(_("There is no bank transfer or cash on delivery payment to confirm."))
        for transaction in transactions:
            transaction._process({const.CUSTOM_STATE_DONE_KEY: True})
        transactions._post_process()
