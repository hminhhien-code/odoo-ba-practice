from odoo import _, api, fields, models
from odoo.exceptions import ValidationError
from odoo.fields import Domain


class TrialBalance(models.TransientModel):
    _name = 'trial.balance'
    _description = "Trial Balance"

    company_id = fields.Many2one('res.company', required=True, default=lambda self: self.env.company)
    currency_id = fields.Many2one(related='company_id.currency_id')
    date_from = fields.Date(
        string="From", required=True,
        default=lambda self: fields.Date.start_of(fields.Date.context_today(self), 'month'))
    date_to = fields.Date(
        string="To", required=True,
        default=lambda self: fields.Date.end_of(fields.Date.context_today(self), 'month'))
    line_ids = fields.One2many('trial.balance.line', 'trial_balance_id')

    @api.constrains('date_from', 'date_to')
    def _check_dates(self):
        for wizard in self:
            if wizard.date_from > wizard.date_to:
                raise ValidationError(_("The start date must be before the end date."))

    def _prepare_lines(self):
        """Balances of the posted entries. Income and expense accounts restart at zero each fiscal
        year: the result of the previous years is added to the current year earnings account.
        """
        self.ensure_one()
        company = self.company_id
        items = self.env['account.move.line'].with_company(company)
        posted = Domain([('company_id', '=', company.id), ('parent_state', '=', 'posted')])
        year_start = company.compute_fiscalyear_dates(self.date_from)['date_from']
        profit_and_loss = Domain('account_id.internal_group', 'in', ('income', 'expense'))

        def read_group(domain, aggregates):
            return items._read_group(posted & domain, ['account_id'], aggregates)

        opening = dict(read_group(
            Domain('date', '<', self.date_from) & (~profit_and_loss | Domain('date', '>=', year_start)),
            ['balance:sum']))
        previous_result = items._read_group(
            posted & profit_and_loss & Domain('date', '<', year_start), [], ['balance:sum'])[0][0]
        if not company.currency_id.is_zero(previous_result or 0):
            earnings_account = company.get_unaffected_earnings_account()
            opening[earnings_account] = opening.get(earnings_account, 0) + previous_result
        movements = {
            account: (debit, credit) for account, debit, credit in read_group(
                Domain('date', '>=', self.date_from) & Domain('date', '<=', self.date_to),
                ['debit:sum', 'credit:sum'])
        }
        vals_list = []
        for account in self.env['account.account'].union([*opening, *movements]).with_company(company):
            opening_balance = opening.get(account, 0)
            debit, credit = movements.get(account, (0, 0))
            closing_balance = opening_balance + debit - credit
            if all(company.currency_id.is_zero(amount) for amount in (opening_balance, debit, credit)):
                continue
            vals_list.append({
                'trial_balance_id': self.id,
                'account_id': account.id,
                'code': account.code,
                'name': account.name,
                'opening_debit': max(opening_balance, 0),
                'opening_credit': max(-opening_balance, 0),
                'debit': debit,
                'credit': credit,
                'closing_debit': max(closing_balance, 0),
                'closing_credit': max(-closing_balance, 0),
            })
        return vals_list

    def action_open_lines(self):
        self.ensure_one()
        self.line_ids.unlink()
        self.env['trial.balance.line'].create(self._prepare_lines())
        lang = self.env['res.lang']._lang_get(self.env.user.lang)
        return {
            'type': 'ir.actions.act_window',
            'name': _(
                "Trial Balance %(date_from)s - %(date_to)s",
                date_from=self.date_from.strftime(lang.date_format),
                date_to=self.date_to.strftime(lang.date_format)),
            'res_model': 'trial.balance.line',
            'view_mode': 'list',
            'domain': [('trial_balance_id', '=', self.id)],
        }
