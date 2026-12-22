from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class SurveySurvey(models.Model):
    _inherit = 'survey.survey'

    review_survey_id = fields.Many2one(
        'survey.survey', string='Review Wrong Answers In', copy=False, index='btree_not_null',
        domain=[('questions_selection', '=', 'random'), ('questions_layout', '=', 'page_per_question'), ('certification', '=', False)],
        help="Survey in which participants retake the questions they got wrong here. "
             "It can be this survey itself. Questions of two surveys are matched on their reference.")

    @api.constrains('review_survey_id', 'questions_selection', 'questions_layout', 'certification')
    def _check_review_survey(self):
        reviewing_surveys = self.sudo().search([('review_survey_id', 'in', self.ids)])
        for review_survey in self.sudo().review_survey_id | reviewing_surveys.review_survey_id:
            # The other modes ignore the questions preselected on the attempt, and
            # retaking only a few questions must not grant a certification.
            if (
                review_survey.questions_selection != 'random'
                or review_survey.questions_layout != 'page_per_question'
                or review_survey.certification
            ):
                raise ValidationError(_(
                    'Wrong answers cannot be reviewed in "%(survey)s": it must pick random questions, '
                    'show one question per page and not be a certification.', survey=review_survey.title))

    def _get_wrongly_answered_questions(self, partner):
        """ Return the questions of this review survey whose last answer by the partner
        is wrong, whichever survey reviewed here the question was answered in. """
        self.ensure_one()
        user_inputs = self.env['survey.user_input'].search([
            ('survey_id', 'in', self.search([('review_survey_id', '=', self.id)]).ids),
            ('partner_id', '=', partner.id),
            ('state', '!=', 'new'),
            ('test_entry', '=', False),
        ], order='start_datetime, id')

        question_by_reference = {
            question.reference: question for question in self.question_ids if question.reference
        }
        is_correct_by_question = {}
        for user_input in user_inputs:
            for question, is_correct in user_input._get_question_results().items():
                if question.survey_id != self:
                    question = question_by_reference.get(question.reference)
                if question:
                    is_correct_by_question[question] = is_correct
        return self.question_ids.filtered(lambda question: is_correct_by_question.get(question) is False)
