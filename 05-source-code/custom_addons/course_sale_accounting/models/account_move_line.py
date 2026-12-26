from dateutil.relativedelta import relativedelta

from odoo import models
from odoo.tools import date_utils


class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    def _compute_account_id(self):
        # EXTENDS account
        super()._compute_account_id()
        for line in self._filtered_course_lines():
            company = line.company_id
            if company.course_revenue_months and company.course_deferred_account_id:
                line.account_id = company.course_deferred_account_id

    def _filtered_course_lines(self):
        return self.filtered(
            lambda line: line.display_type == 'product'
            and line.move_id.is_sale_document(include_receipts=True)
            and line.product_id.service_tracking == 'course')

    def _filtered_deferred_course_lines(self):
        return self._filtered_course_lines().filtered(
            lambda line: line.account_id == line.company_id.course_deferred_account_id
            and not line.company_currency_id.is_zero(line.balance))

    def _get_course_revenue_account(self):
        self.ensure_one()
        accounts = self.with_company(self.company_id).product_id.product_tmpl_id.get_product_accounts(
            fiscal_pos=self.move_id.fiscal_position_id)
        return accounts['income']

    def _split_course_revenue(self, start_date, months):
        """Split the revenue of a course line over its access period, by number of days.

        :return: list of (entry date, amount), one per calendar month; the last one takes the
            rounding difference
        """
        self.ensure_one()
        currency = self.company_currency_id
        total = -self.balance
        end_date = start_date + relativedelta(months=months)
        total_days = (end_date - start_date).days
        amounts = []
        recognized = 0.0
        next_month = date_utils.start_of(start_date, 'month') + relativedelta(months=1)
        while True:
            boundary = min(next_month, end_date)
            to_date = total
            if boundary < end_date:
                to_date = currency.round(total * (boundary - start_date).days / total_days)
            amount = currency.round(to_date - recognized)
            if not currency.is_zero(amount):
                amounts.append((boundary - relativedelta(days=1), amount))
            recognized = to_date
            if boundary == end_date:
                return amounts
            next_month += relativedelta(months=1)
