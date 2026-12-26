from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    course_revenue_months = fields.Integer(related='company_id.course_revenue_months', readonly=False)
    course_deferred_account_id = fields.Many2one(
        related='company_id.course_deferred_account_id', readonly=False)
    course_revenue_journal_id = fields.Many2one(
        related='company_id.course_revenue_journal_id', readonly=False)
    sale_return_account_id = fields.Many2one(related='company_id.sale_return_account_id', readonly=False)
