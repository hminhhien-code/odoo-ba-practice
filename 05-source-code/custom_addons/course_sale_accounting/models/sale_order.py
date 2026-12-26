from dateutil.relativedelta import relativedelta

from odoo import api, fields, models

from odoo.addons.payment import utils as payment_utils


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    has_payment_to_confirm = fields.Boolean(compute='_compute_has_payment_to_confirm', compute_sudo=True)

    @api.depends('transaction_ids.state')
    def _compute_has_payment_to_confirm(self):
        for order in self:
            order.has_payment_to_confirm = bool(order.transaction_ids._filtered_awaiting_receipt())

    def action_confirm_payment_received(self):
        self.ensure_one()
        payment_utils.check_rights_on_recordset(self)
        self.sudo().transaction_ids._confirm_receipt()

    def _has_paid_course(self):
        self.ensure_one()
        return any(
            line.product_id.service_tracking == 'course' and not self.currency_id.is_zero(line.price_total)
            for line in self.order_line)

    def _force_lines_to_invoice_policy_order(self):
        """Keep the goods that are not delivered yet, and their delivery fee, out of the invoice
        created at payment: they are invoiced by `_invoice_delivered_goods`.
        """
        super()._force_lines_to_invoice_policy_order()
        for order in self:
            goods = order.order_line.filtered(lambda line: line.product_id.is_storable)
            undelivered = goods.filtered(
                lambda line: line.product_uom_id.compare(line.qty_delivered, line.product_uom_qty) < 0)
            for line in undelivered:
                line.qty_to_invoice = max(line.qty_delivered - line.qty_invoiced, 0)
            if undelivered and not any(goods.mapped('qty_delivered')):
                order.order_line.filtered('is_delivery').qty_to_invoice = 0

    def _invoice_delivered_goods(self):
        """Invoice the delivered goods of the orders paid online or on delivery, and match the
        invoice with the payment already received.
        """
        for order in self.filtered(lambda o: o.state == 'sale' and o.company_id.sale_automatic_invoice):
            order = order.with_company(order.company_id)
            transactions = order.transaction_ids.filtered(lambda tx: tx.state == 'done')
            transactions |= order.transaction_ids._filtered_awaiting_receipt()
            if not transactions:
                continue
            order._force_lines_to_invoice_policy_order()
            invoices = order.with_context(raise_if_nothing_to_invoice=False)._create_invoices(final=True)
            if not invoices:
                continue
            invoices.action_post()
            for transaction in transactions.with_context(payment_safe_write=True):
                transaction.invoice_ids |= invoices
            receivable_lines = (invoices | transactions.payment_id.move_id).line_ids.filtered(
                lambda line: line.account_id.account_type == 'asset_receivable' and not line.reconciled)
            for lines in receivable_lines.grouped('account_id').values():
                lines.reconcile()

    @api.model
    def _get_partners_with_paid_course(self, product, partners):
        """Return the partners who still have a paid, not refunded purchase of `product` within the
        access period.
        """
        months = self.env.company.course_revenue_months or 12
        lines = self.env['sale.order.line'].search([
            ('product_id', '=', product.id),
            ('order_id.partner_id', 'in', partners.ids),
            ('state', '=', 'sale'),
            ('qty_invoiced', '>', 0),
            ('order_id.date_order', '>', fields.Datetime.now() - relativedelta(months=months)),
        ])
        return lines.order_id.partner_id
