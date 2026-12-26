from odoo import models


class AccountMoveReversal(models.TransientModel):
    _inherit = 'account.move.reversal'

    def reverse_moves(self, is_modify=False):
        # "Reverse and Create Invoice" corrects an invoice: the customer keeps the course.
        if is_modify:
            self = self.with_context(keep_course_access=True)  # noqa: PLW0642
        return super().reverse_moves(is_modify=is_modify)
