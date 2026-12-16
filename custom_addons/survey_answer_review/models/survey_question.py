from odoo import fields, models


class SurveyQuestion(models.Model):
    _inherit = 'survey.question'

    explanation = fields.Text(
        'Explanation', translate=True,
        help="Shown with the correct answer, once the participant has answered.")
    reference = fields.Char(
        'Reference', index='btree_not_null',
        help="Questions with the same reference in different surveys are the same question.")
