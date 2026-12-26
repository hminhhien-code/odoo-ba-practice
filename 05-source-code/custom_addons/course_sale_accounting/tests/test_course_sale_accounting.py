from odoo import fields
from odoo.exceptions import UserError
from odoo.fields import Command
from odoo.tests import tagged

from odoo.addons.account.tests.common import AccountTestInvoicingCommon


@tagged('post_install', '-at_install')
class TestCourseSaleAccounting(AccountTestInvoicingCommon):

    @classmethod
    @AccountTestInvoicingCommon.setup_chart_template('vn')
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.company._setup_vn_course_accounting()
        cls.env.user.group_ids += cls.env.ref('sales_team.group_sale_manager')
        cls.env.user.group_ids += cls.env.ref('stock.group_stock_manager')
        cls.env.user.group_ids += cls.env.ref('website_slides.group_website_slides_manager')
        cls.customer = cls.env['res.partner'].create({'name': 'Course accounting customer'})
        cls.book = cls.env['product.product'].create({
            'name': 'Accounting test book',
            'is_storable': True,
            'categ_id': cls.env.ref('course_sale_accounting.product_category_book').id,
            'list_price': 200000,
            'standard_price': 120000,
            'taxes_id': [Command.clear()],
        })
        cls.course_product = cls.env['product.product'].create({
            'name': 'Accounting test course',
            'type': 'service',
            'service_tracking': 'course',
            'categ_id': cls.env.ref('course_sale_accounting.product_category_course').id,
            'list_price': 1200000,
            'taxes_id': [Command.clear()],
        })
        cls.channel = cls.env['slide.channel'].create({
            'name': 'Accounting test course', 'enroll': 'payment', 'product_id': cls.course_product.id,
            'is_published': True,
        })
        cls.env['stock.quant']._update_available_quantity(
            cls.book, cls.env['stock.warehouse'].search([('company_id', '=', cls.company.id)], limit=1).lot_stock_id, 10)
        cls.providers = {}
        cls.bank_account = cls.company_data['default_journal_bank'].default_account_id
        for mode in ('demo', 'wire_transfer', 'cash_on_delivery'):
            method = cls.env['payment.method'].search([('code', '=', mode)], limit=1) \
                or cls.env.ref('payment.payment_method_unknown')
            cls.providers[mode] = cls.env['payment.provider'].create({
                'name': f'Test {mode}',
                'code': 'demo' if mode == 'demo' else 'custom',
                'custom_mode': False if mode == 'demo' else mode,
                'is_live': mode != 'demo',
                'company_id': cls.company.id,
                'payment_method_ids': [Command.set(method.ids)],
            })
            cls.providers[mode].journal_id = cls.company_data['default_journal_bank']

    def _create_order(self, *products):
        return self.env['sale.order'].create({
            'partner_id': self.customer.id,
            'order_line': [Command.create({'product_id': product.id}) for product in products],
        })

    def _create_transaction(self, order, mode, state='draft'):
        provider = self.providers[mode]
        return self.env['payment.transaction'].with_context(payment_safe_write=True).create({
            'provider_id': provider.id,
            'payment_method_id': provider.with_context(active_test=False).payment_method_ids[:1].id,
            'amount': order.amount_total,
            'currency_id': order.currency_id.id,
            'partner_id': order.partner_id.id,
            'reference': f'{order.name}-{mode}',
            'operation': 'online_direct',
            'sale_order_ids': [Command.set(order.ids)],
            'state': state,
        })

    def _pay_by_card(self, order):
        transaction = self._create_transaction(order, 'demo')
        transaction._set_done()
        transaction._post_process()
        return transaction

    def _deliver(self, order):
        for move in order.picking_ids.move_ids:
            move.quantity = move.product_uom_qty
            move.picked = True
        order.picking_ids._action_done()

    def _balance(self, code, moves=None):
        domain = [('company_id', '=', self.company.id), ('parent_state', '=', 'posted'), ('account_id.code', '=', code)]
        if moves is not None:
            domain.append(('move_id', 'in', moves.ids))
        return sum(self.env['account.move.line'].search(domain).mapped('balance'))

    def _refund(self, invoice, products):
        action = self.env['account.move.reversal'].with_context(
            active_model='account.move', active_ids=invoice.ids,
        ).create({'journal_id': invoice.journal_id.id}).reverse_moves()
        refund = self.env['account.move'].browse(action['res_id'])
        refund.invoice_line_ids.filtered(lambda line: line.product_id not in products).unlink()
        return refund

    def _is_member(self):
        return self.customer in self.channel.channel_partner_ids.partner_id

    def test_course_revenue_is_spread_over_the_access_period(self):
        order = self._create_order(self.course_product)
        self._pay_by_card(order)
        invoice = order.invoice_ids
        self.assertEqual(invoice.state, 'posted')
        self.assertEqual(self._balance('33871', invoice), -1200000)
        self.assertEqual(self._balance('5113', invoice), 0)
        self.assertFalse(self._balance('1311'))
        self.assertEqual(self._balance('1131'), 1200000)
        entries = invoice.course_revenue_move_ids
        self.assertIn(len(entries), (12, 13))
        revenue_lines = entries.line_ids.filtered(lambda line: line.account_id.code == '5113')
        self.assertEqual(sum(revenue_lines.mapped('balance')), -1200000)
        self.assertGreaterEqual(min(entries.mapped('date')), invoice.invoice_date)
        self.assertLess(max(entries.mapped('date')), fields.Date.add(invoice.invoice_date, years=1))
        self.assertTrue(self._is_member())

    def test_split_by_days(self):
        invoice = self.init_invoice('out_invoice', products=self.course_product, invoice_date='2026-01-16')
        amounts = invoice.invoice_line_ids._split_course_revenue(fields.Date.to_date('2026-01-16'), 12)
        self.assertEqual(len(amounts), 13)
        self.assertEqual(amounts[0], (fields.Date.to_date('2026-01-31'), round(1200000 * 16 / 365)))
        self.assertEqual(amounts[-1][0], fields.Date.to_date('2027-01-15'))
        self.assertEqual(sum(amount for _date, amount in amounts), 1200000)

    def test_course_revenue_at_once(self):
        self.company.course_revenue_months = 0
        order = self._create_order(self.course_product)
        self._pay_by_card(order)
        self.assertEqual(self._balance('5113'), -1200000)
        self.assertFalse(order.invoice_ids.course_revenue_move_ids)

    def test_mixed_order_invoices_books_at_delivery(self):
        order = self._create_order(self.book, self.course_product)
        self._pay_by_card(order)
        self.assertEqual(order.invoice_ids.invoice_line_ids.product_id, self.course_product)
        self.assertEqual(self._balance('1311'), -200000)
        self._deliver(order)
        self.assertEqual(len(order.invoice_ids), 2)
        self.assertEqual(self._balance('5111'), -200000)
        self.assertEqual(self._balance('632'), 120000)
        self.assertEqual(self._balance('156'), -120000)
        self.assertFalse(self._balance('1311'))
        self.assertEqual(set(order.invoice_ids.mapped('amount_residual')), {0.0})

    def test_refund_course_of_mixed_order(self):
        order = self._create_order(self.book, self.course_product)
        self._pay_by_card(order)
        self._deliver(order)
        invoice = order.invoice_ids.filtered(
            lambda move: self.course_product in move.invoice_line_ids.product_id)
        first_entry = invoice.course_revenue_move_ids.sorted('date')[0]
        first_entry.auto_post = 'no'
        first_entry.action_post()
        recognized = -self._balance('5113')
        self.assertGreater(recognized, 0)

        refund = self._refund(invoice, self.course_product)
        refund.action_post()

        self.assertFalse(self._balance('33871'))
        self.assertEqual(self._balance('521'), recognized)
        self.assertFalse(invoice.course_revenue_move_ids.filtered(lambda move: move.state == 'draft'))
        self.assertEqual(self._balance('5111'), -200000)
        self.assertFalse(self._is_member())
        with self.assertRaises(UserError):
            refund.button_draft()

    def test_partial_course_refund_is_refused(self):
        order = self._create_order(self.course_product)
        self._pay_by_card(order)
        refund = self._refund(order.invoice_ids, self.course_product)
        refund.invoice_line_ids.price_unit = 500000
        with self.assertRaises(UserError):
            refund.action_post()
        self.assertTrue(self._is_member())

    def test_course_is_refunded_once(self):
        order = self._create_order(self.course_product)
        self._pay_by_card(order)
        self._refund(order.invoice_ids, self.course_product).action_post()
        second = self._refund(order.invoice_ids.filtered(lambda m: m.move_type == 'out_invoice'), self.course_product)
        with self.assertRaises(UserError):
            second.action_post()

    def test_invoice_correction_keeps_access(self):
        order = self._create_order(self.course_product)
        self._pay_by_card(order)
        invoice = order.invoice_ids
        self.env['account.move.reversal'].with_context(
            active_model='account.move', active_ids=invoice.ids,
        ).create({'journal_id': invoice.journal_id.id}).modify_moves()
        self.assertTrue(self._is_member())
        self.assertFalse(self._balance('33871'))

    def test_bank_transfer_opens_course_once_received(self):
        order = self._create_order(self.course_product)
        transaction = self._create_transaction(order, 'wire_transfer')
        transaction._set_pending()
        transaction._post_process()
        self.assertTrue(order.has_payment_to_confirm)
        self.assertFalse(self._is_member())
        self.assertFalse(order.invoice_ids)

        order.action_confirm_payment_received()

        self.assertTrue(self._is_member())
        self.assertEqual(self._balance(self.bank_account.code), 1200000)
        self.assertFalse(self._balance('1311'))
        self.assertFalse(order.has_payment_to_confirm)

    def test_cash_on_delivery_books(self):
        order = self._create_order(self.book)
        transaction = self._create_transaction(order, 'cash_on_delivery')
        transaction._set_pending()
        transaction._post_process()
        self.assertEqual(order.state, 'sale')
        self._deliver(order)
        self.assertEqual(self._balance('1311'), 200000)

        order.action_confirm_payment_received()

        self.assertEqual(len(order.invoice_ids), 1)
        self.assertEqual(self._balance(self.bank_account.code), 200000)
        self.assertFalse(self._balance('1311'))

    def test_no_cash_on_delivery_for_paid_course(self):
        carrier = self.env['delivery.carrier'].create({
            'name': 'COD carrier', 'delivery_type': 'fixed', 'allow_cash_on_delivery': True,
            'product_id': self.env['product.product'].create({'name': 'Test fee', 'type': 'service'}).id,
        })
        cod = self.providers['cash_on_delivery']
        cod.is_published = True

        def available(*products):
            order = self._create_order(*products)
            order.carrier_id = carrier
            return self.env['payment.provider'].sudo()._find_available_providers(
                self.company.id, self.customer.id, order.amount_total,
                currency_id=order.currency_id.id, sale_order_id=order.id)

        self.assertIn(cod, available(self.book))
        self.assertNotIn(cod, available(self.book, self.course_product))
        self.course_product.list_price = 0
        self.assertIn(cod, available(self.book, self.course_product))

    def test_gateway_settlement(self):
        order = self._create_order(self.course_product)
        self._pay_by_card(order)
        settlement = self.env['payment.settlement'].create({
            'journal_id': self.company_data['default_journal_bank'].id, 'fee': 20000})
        self.assertEqual(settlement.amount_total, 1200000)
        settlement.action_settle()
        self.assertFalse(self._balance('1131'))
        self.assertEqual(self._balance('6417'), 20000)
        self.assertEqual(self._balance(self.bank_account.code), 1180000)
        self.assertFalse(self.env['payment.settlement'].create({}).line_ids)

    def test_trial_balance(self):
        self.init_invoice('out_invoice', products=self.book, invoice_date='2025-03-10', post=True)
        self.init_invoice('out_invoice', products=self.book, invoice_date='2026-02-10', post=True)
        self.init_invoice('out_invoice', products=self.book, invoice_date='2026-03-10', post=True)
        wizard = self.env['trial.balance'].create({'date_from': '2026-03-01', 'date_to': '2026-03-31'})
        wizard.action_open_lines()
        lines = {line.code: line for line in wizard.line_ids}
        self.assertEqual(lines['5111'].opening_credit, 200000)
        self.assertEqual(lines['5111'].credit, 200000)
        self.assertEqual(lines['5111'].closing_credit, 400000)
        self.assertEqual(lines['1311'].opening_debit, 400000)
        for side in ('opening', 'closing'):
            self.assertEqual(
                sum(wizard.line_ids.mapped(f'{side}_debit')), sum(wizard.line_ids.mapped(f'{side}_credit')))
        self.assertEqual(sum(wizard.line_ids.mapped('debit')), sum(wizard.line_ids.mapped('credit')))
