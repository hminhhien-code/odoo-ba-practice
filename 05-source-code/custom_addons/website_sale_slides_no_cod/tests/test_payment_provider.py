from odoo.fields import Command
from odoo.tests import tagged

from odoo.addons.delivery.tests.cash_on_delivery_common import CashOnDeliveryCommon


@tagged('post_install', '-at_install')
class TestCourseNoCashOnDelivery(CashOnDeliveryCommon):
    _test_user_groups = None

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.course_product = cls.env['product.product'].create({
            'name': 'Course Access',
            'type': 'service',
            'service_tracking': 'course',
            'invoice_policy': 'order',
            'list_price': 10000,
        })

    def _has_cod_provider(self, order):
        providers = self.env['payment.provider'].sudo()._find_available_providers(
            self.company.id, self.partner.id, order.amount_total, sale_order_id=order.id,
        )
        return self.cod_provider in providers

    def test_cod_available_without_course(self):
        self.assertTrue(self._has_cod_provider(self.sale_order))

    def test_cod_unavailable_with_course(self):
        self.sale_order.order_line = [Command.create({'product_id': self.course_product.id})]
        self.assertFalse(self._has_cod_provider(self.sale_order))

    def test_course_order_waits_for_confirmation(self):
        """A pending wire transfer leaves the order unconfirmed, so no access yet."""
        course = self.env['slide.channel'].create({
            'name': 'Paid course',
            'enroll': 'payment',
            'product_id': self.course_product.id,
            'is_published': True,
        })
        order = self._create_so(order_line=[Command.create({'product_id': self.course_product.id})])
        transaction = self._create_transaction(
            flow='direct', sale_order_ids=[Command.set(order.ids)], state='pending',
            amount=order.amount_total, currency_id=order.currency_id.id,
        )
        transaction._post_process()
        self.assertNotEqual(order.state, 'sale')
        self.assertNotIn(order.partner_id, course.partner_ids)

        order.action_confirm()
        self.assertIn(order.partner_id, course.partner_ids)
