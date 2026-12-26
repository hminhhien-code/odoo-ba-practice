from odoo import _, api, fields, models
from odoo.exceptions import UserError
from odoo.fields import Command


class PaymentSettlement(models.TransientModel):
    _name = 'payment.settlement'
    _description = "Payment Gateway Settlement"
    _check_company_auto = True

    company_id = fields.Many2one('res.company', required=True, default=lambda self: self.env.company)
    currency_id = fields.Many2one(related='company_id.currency_id')
    date = fields.Date(required=True, default=fields.Date.context_today)
    journal_id = fields.Many2one(
        'account.journal', string="Bank", required=True, check_company=True,
        domain=[('type', '=', 'bank')],
        default=lambda self: self.env['account.journal'].search([
            *self.env['account.journal']._check_company_domain(self.env.company), ('type', '=', 'bank'),
        ], limit=1))
    line_ids = fields.Many2many(
        'account.move.line', string="Payments", compute='_compute_line_ids', store=True, readonly=False,
        domain="[('company_id', '=', company_id), ('parent_state', '=', 'posted'),"
               " ('reconciled', '=', False), ('balance', '>', 0), ('payment_id.payment_transaction_id', '!=', False),"
               " ('account_id.account_type', '=', 'asset_current')]")
    amount_total = fields.Monetary(string="Collected by the Gateway", compute='_compute_amounts')
    fee = fields.Monetary(string="Gateway Fee")
    fee_account_id = fields.Many2one(
        'account.account', string="Fee Account", check_company=True,
        domain=[('internal_group', '=', 'expense')], default=lambda self: self._default_fee_account_id())
    amount_received = fields.Monetary(string="Received in Bank", compute='_compute_amounts')

    @api.model
    def _default_fee_account_id(self):
        return self.env['account.chart.template'].with_company(self.env.company).ref(
            'chart6417', raise_if_not_found=False)

    @api.depends('company_id')
    def _compute_line_ids(self):
        for settlement in self:
            settlement.line_ids = self.env['account.move.line'].search([
                ('company_id', '=', settlement.company_id.id),
                ('parent_state', '=', 'posted'),
                ('reconciled', '=', False),
                ('balance', '>', 0),
                ('payment_id.payment_transaction_id', '!=', False),
                ('account_id.account_type', '=', 'asset_current'),
            ])

    @api.depends('line_ids.amount_residual', 'fee')
    def _compute_amounts(self):
        for settlement in self:
            settlement.amount_total = sum(settlement.line_ids.mapped('amount_residual'))
            settlement.amount_received = settlement.amount_total - settlement.fee

    def action_settle(self):
        self.ensure_one()
        if not self.line_ids:
            raise UserError(_("Select at least one payment to settle."))
        if self.fee < 0 or self.fee > self.amount_total:
            raise UserError(_("The fee must be between 0 and the collected amount."))
        if self.fee and not self.fee_account_id:
            raise UserError(_("Select the account of the gateway fee."))
        label = _("Payment gateway settlement")
        line_vals = [{
            'name': label, 'account_id': self.journal_id.default_account_id.id,
            'balance': self.amount_received,
        }]
        if self.fee:
            line_vals.append({
                'name': _("Payment gateway fee"), 'account_id': self.fee_account_id.id, 'balance': self.fee,
            })
        lines_by_account = self.line_ids.grouped('account_id')
        line_vals += [{
            'name': label, 'account_id': account.id, 'balance': -sum(lines.mapped('amount_residual')),
        } for account, lines in lines_by_account.items()]
        move = self.env['account.move'].create({
            'move_type': 'entry',
            'date': self.date,
            'journal_id': self.journal_id.id,
            'ref': label,
            'line_ids': [Command.create(vals) for vals in line_vals],
        })
        move.action_post()
        for account, lines in lines_by_account.items():
            (lines | move.line_ids.filtered(lambda line: line.account_id == account)).reconcile()
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'res_id': move.id,
            'view_mode': 'form',
        }
