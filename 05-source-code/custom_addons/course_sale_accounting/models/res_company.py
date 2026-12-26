from odoo import fields, models
from odoo.tools import LazyTranslate

_lt = LazyTranslate(__name__)

# Accounts opened under 511. Circular 99/2025/TT-BTC leaves level 2 of this account to the company.
BOOK_REVENUE_CODE = '5111'
BOOK_REVENUE_NAME = _lt("Book Revenue")
COURSE_REVENUE_CODE = '5113'
COURSE_REVENUE_NAME = _lt("Online Course Revenue")
COURSE_JOURNAL_NAME = _lt("Course Revenue Recognition")


class ResCompany(models.Model):
    _inherit = 'res.company'

    course_revenue_months = fields.Integer(
        string="Course Revenue Period", default=12,
        help="Number of months over which the revenue of a paid course is recognized. "
             "Set 0 to recognize it when the invoice is posted.")
    course_deferred_account_id = fields.Many2one(
        'account.account', string="Unearned Course Revenue Account", check_company=True,
        domain=[('account_type', 'in', ('liability_current', 'liability_non_current'))])
    course_revenue_journal_id = fields.Many2one(
        'account.journal', string="Course Revenue Journal", check_company=True,
        domain=[('type', '=', 'general')])
    sale_return_account_id = fields.Many2one(
        'account.account', string="Sales Returns Account", check_company=True,
        help="Account debited by customer credit notes. Leave empty to debit the revenue account.")

    def _get_course_revenue_journal(self):
        self.ensure_one()
        return self.course_revenue_journal_id or self.env['account.journal'].search([
            *self.env['account.journal']._check_company_domain(self),
            ('type', '=', 'general'),
        ], limit=1)

    def _setup_vn_course_accounting(self):
        """Set sample accounts on companies using the Vietnamese chart. The chief accountant must
        confirm them.
        """
        book_category = self.env.ref('course_sale_accounting.product_category_book')
        course_category = self.env.ref('course_sale_accounting.product_category_course')
        for company in self:
            chart = self.env['account.chart.template'].with_company(company)
            journal = self.env['account.journal'].create({
                'name': str(COURSE_JOURNAL_NAME),
                'code': 'DTKH',
                'type': 'general',
                'company_id': company.id,
            })
            self._translate_name(journal, COURSE_JOURNAL_NAME)
            company.write({
                'course_deferred_account_id': chart.ref('chart33871').id,
                'sale_return_account_id': chart.ref('chart5211').id,
                'course_revenue_journal_id': journal.id,
                'sale_automatic_invoice': True,
            })
            goods_account = chart.ref('chart1561')
            goods_account.account_stock_variation_id = chart.ref('chart632')
            book_category.with_company(company).write({
                'property_account_income_categ_id': company._get_or_create_revenue_account(
                    BOOK_REVENUE_CODE, BOOK_REVENUE_NAME).id,
                'property_account_expense_categ_id': chart.ref('chart632').id,
                'property_stock_valuation_account_id': goods_account.id,
                'property_valuation': 'real_time',
                'property_cost_method': 'average',
            })
            course_category.with_company(company).write({
                'property_account_income_categ_id': company._get_or_create_revenue_account(
                    COURSE_REVENUE_CODE, COURSE_REVENUE_NAME).id,
                'property_account_expense_categ_id': chart.ref('chart632').id,
            })

    def _get_or_create_revenue_account(self, code, name):
        self.ensure_one()
        accounts = self.env['account.account'].with_company(self)
        account = accounts.search([
            *accounts._check_company_domain(self), ('code', '=', code),
        ], limit=1)
        if not account:
            account = accounts.create({'code': code, 'name': str(name), 'account_type': 'income'})
            self._translate_name(account, name)
        return account

    def _translate_name(self, record, name):
        """Write the name of a record created by the setup in every installed language."""
        for code, _language in self.env['res.lang'].get_installed():
            record.with_context(lang=code).name = self.with_context(lang=code).env._(name)
