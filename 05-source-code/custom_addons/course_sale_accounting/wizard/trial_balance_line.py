from odoo import fields, models


class TrialBalanceLine(models.TransientModel):
    _name = 'trial.balance.line'
    _description = "Trial Balance Line"
    _order = 'code, id'

    trial_balance_id = fields.Many2one('trial.balance', required=True, ondelete='cascade', index=True)
    account_id = fields.Many2one('account.account', string="Account Record", required=True, ondelete='cascade')
    code = fields.Char(string="Account")
    name = fields.Char(string="Account Name")
    currency_id = fields.Many2one(related='trial_balance_id.currency_id')
    opening_debit = fields.Monetary(aggregator='sum')
    opening_credit = fields.Monetary(aggregator='sum')
    debit = fields.Monetary(string="Period Debit", aggregator='sum')
    credit = fields.Monetary(string="Period Credit", aggregator='sum')
    closing_debit = fields.Monetary(aggregator='sum')
    closing_credit = fields.Monetary(aggregator='sum')

    def action_open_journal_items(self):
        self.ensure_one()
        trial_balance = self.trial_balance_id
        return {
            'type': 'ir.actions.act_window',
            'name': self.account_id.display_name,
            'res_model': 'account.move.line',
            'view_mode': 'list,form',
            'domain': [
                ('account_id', '=', self.account_id.id),
                ('company_id', '=', trial_balance.company_id.id),
                ('parent_state', '=', 'posted'),
                ('date', '>=', trial_balance.date_from),
                ('date', '<=', trial_balance.date_to),
            ],
        }
