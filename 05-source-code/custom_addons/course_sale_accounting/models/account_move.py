from collections import defaultdict

from odoo import _, api, fields, models
from odoo.exceptions import UserError
from odoo.fields import Command


class AccountMove(models.Model):
    _inherit = 'account.move'

    course_invoice_id = fields.Many2one(
        'account.move', string="Course Invoice", index='btree_not_null', readonly=True, copy=False,
        help="Customer invoice whose course revenue is recognized by this entry.")
    course_revenue_move_ids = fields.One2many(
        'account.move', 'course_invoice_id', string="Course Revenue Entries", readonly=True)
    course_revenue_move_count = fields.Integer(compute='_compute_course_revenue_move_count')

    @api.depends('course_revenue_move_ids')
    def _compute_course_revenue_move_count(self):
        for move in self:
            move.course_revenue_move_count = len(move.course_revenue_move_ids)

    def action_view_course_revenue_moves(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _("Course Revenue Entries"),
            'res_model': 'account.move',
            'view_mode': 'list,form',
            'views': [(self.env.ref('account.view_move_tree').id, 'list'), (False, 'form')],
            'domain': [('course_invoice_id', '=', self.id)],
            'context': {'create': False, 'default_move_type': 'entry'},
        }

    # === POSTING === #

    def _post(self, soft=True):
        self._check_course_refund()
        posted = super()._post(soft)
        posted.filtered(lambda m: m.move_type == 'out_invoice')._create_course_revenue_moves()
        refunds = posted.filtered(lambda m: m.move_type == 'out_refund' and m.reversed_entry_id)
        refunds._stop_course_revenue()
        if not self.env.context.get('keep_course_access'):
            refunds._close_refunded_course_access()
        return posted

    def button_draft(self):
        for move in self.filtered(lambda m: m.move_type in ('out_invoice', 'out_refund')):
            if move.course_revenue_move_ids.filtered(lambda m: m.state == 'posted'):
                raise UserError(_(
                    "Some course revenue of %s is already recognized. Refund it with a credit note "
                    "instead of resetting it to draft.", move.name))
            if move.reversed_entry_id and move.invoice_line_ids._filtered_deferred_course_lines():
                raise UserError(_(
                    "%s refunded a course and stopped its revenue. It cannot be reset to draft.", move.name))
            move.course_revenue_move_ids.unlink()
        return super().button_draft()

    # === DEFERRED REVENUE === #

    def _create_course_revenue_moves(self):
        """Create one entry per calendar month of the access period, moving the course revenue from
        unearned revenue to revenue. Future entries are posted by the standard auto-post cron.
        """
        vals_list = []
        for invoice in self:
            months = invoice.company_id.course_revenue_months
            lines = invoice.invoice_line_ids._filtered_deferred_course_lines()
            if not months or not lines or invoice.course_revenue_move_ids:
                continue
            amounts_by_date = defaultdict(list)
            for line in lines:
                for date, amount in line._split_course_revenue(invoice.invoice_date, months):
                    amounts_by_date[date].append((line, amount))
            for date, line_amounts in amounts_by_date.items():
                vals_list.append(invoice._prepare_course_revenue_move(date, [
                    vals for line, amount in line_amounts
                    for vals in invoice._prepare_course_revenue_lines(
                        line, line._get_course_revenue_account(), amount)
                ]))
        moves = self.create(vals_list)
        if moves:
            moves._post(soft=True)

    def _prepare_course_revenue_move(self, date, line_vals):
        self.ensure_one()
        return {
            'move_type': 'entry',
            'date': date,
            'journal_id': self.company_id._get_course_revenue_journal().id,
            'company_id': self.company_id.id,
            'ref': _("Course revenue of %s", self.name),
            'course_invoice_id': self.id,
            'line_ids': [Command.create(vals) for vals in line_vals],
        }

    def _prepare_course_revenue_lines(self, line, revenue_account, amount):
        """Move `amount` from unearned revenue to `revenue_account`, or back when it is negative."""
        common_vals = {
            'name': line.product_id.display_name,
            'partner_id': line.partner_id.id,
            'product_id': line.product_id.id,
        }
        return [
            {**common_vals, 'account_id': line.account_id.id, 'balance': amount},
            {**common_vals, 'account_id': revenue_account.id, 'balance': -amount},
        ]

    # === REFUND === #

    def _reverse_moves(self, default_values_list=None, cancel=False):
        # EXTENDS account
        reverse_moves = super()._reverse_moves(default_values_list, cancel=cancel)
        if not cancel:
            for refund in reverse_moves.filtered(lambda m: m.move_type == 'out_refund'):
                if return_account := refund.company_id.sale_return_account_id:
                    refund.invoice_line_ids.filtered(
                        lambda line: line.display_type == 'product'
                        and line.account_id.internal_group == 'income',
                    ).account_id = return_account
        return reverse_moves

    def _check_course_refund(self):
        """A course is refunded in full and once, on its own or with the rest of the order."""
        for refund in self.filtered(lambda m: m.move_type == 'out_refund' and m.reversed_entry_id):
            invoice = refund.reversed_entry_id
            other_refunds = invoice.reversal_move_ids.filtered(lambda m: m.state == 'posted') - refund
            refund_lines = refund.invoice_line_ids._filtered_course_lines()
            for product, lines in refund_lines.grouped('product_id').items():
                invoiced = sum(invoice.invoice_line_ids.filtered(
                    lambda line: line.product_id == product).mapped('price_total'))
                if refund.currency_id.compare_amounts(sum(lines.mapped('price_total')), invoiced):
                    raise UserError(_(
                        "A course can only be refunded in full: %(course)s was invoiced %(amount)s.",
                        course=product.display_name, amount=refund.currency_id.format(invoiced)))
                if product in other_refunds.invoice_line_ids.product_id:
                    raise UserError(_(
                        "%(course)s of invoice %(invoice)s is already refunded.",
                        course=product.display_name, invoice=invoice.name))

    def _stop_course_revenue(self):
        """Drop the entries not posted yet, and take back the revenue already recognized."""
        for refund in self:
            invoice = refund.reversed_entry_id
            lines = refund.invoice_line_ids._filtered_deferred_course_lines()
            if not lines or not invoice.course_revenue_move_ids:
                continue
            draft_moves = invoice.course_revenue_move_ids.filtered(lambda m: m.state == 'draft')
            posted_moves = invoice.course_revenue_move_ids.filtered(lambda m: m.state == 'posted')
            line_vals = []
            for product, product_lines in lines.grouped('product_id').items():
                line = product_lines[:1]
                recognized = sum(posted_moves.line_ids.filtered(
                    lambda aml: aml.product_id == product and aml.account_id == line.account_id,
                ).mapped('balance'))
                if not refund.company_currency_id.is_zero(recognized):
                    line_vals += refund._prepare_course_revenue_lines(
                        line,
                        refund.company_id.sale_return_account_id or line._get_course_revenue_account(),
                        -recognized)
            for move in draft_moves:
                refunded_lines = move.line_ids.filtered(lambda aml: aml.product_id in lines.product_id)
                if refunded_lines == move.line_ids:
                    move.unlink()
                else:
                    move.write({'line_ids': [Command.delete(line.id) for line in refunded_lines]})
            if line_vals:
                move = self.create({
                    **refund._prepare_course_revenue_move(refund.date, line_vals),
                    'ref': _("Recognized revenue taken back, refund %s", refund.name),
                    'course_invoice_id': invoice.id,
                })
                move._post(soft=False)

    def _close_refunded_course_access(self):
        for refund in self:
            products = refund.invoice_line_ids._filtered_course_lines().product_id
            for product in products:
                partners = refund.reversed_entry_id.invoice_line_ids.filtered(
                    lambda line: line.product_id == product).sudo().sale_line_ids.order_id.partner_id
                if not partners:
                    continue
                partners -= self.env['sale.order'].sudo().with_company(
                    refund.company_id)._get_partners_with_paid_course(product, partners)
                channels = self.env['slide.channel'].sudo().search([
                    ('product_id', '=', product.id), ('enroll', '=', 'payment')])
                if partners and channels:
                    channels._remove_membership(partners.ids)
                    refund.message_post(body=_(
                        "Access to %(courses)s closed for %(customers)s.",
                        courses=', '.join(channels.mapped('name')),
                        customers=', '.join(partners.mapped('name'))))
