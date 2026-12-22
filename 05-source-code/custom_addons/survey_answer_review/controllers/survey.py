from odoo import http
from odoo.fields import Command
from odoo.http import request

from odoo.addons.survey.controllers.main import Survey


class SurveyAnswerReview(Survey):

    @http.route()
    def survey_submit(self, survey_token, answer_token, **post):
        correct_answers, result = super().survey_submit(survey_token, answer_token, **post)
        if correct_answers:
            questions = request.env['survey.question'].sudo().browse(correct_answers)
            result['explanations'] = {
                question.id: request.env['ir.qweb']._render(
                    'survey_answer_review.question_explanation', {'question': question})
                for question in questions
                if question.explanation
            }
        return correct_answers, result

    @http.route('/survey/review/<string:survey_token>', type='http', auth='user', website=True, sitemap=False)
    def survey_review_wrong_answers(self, survey_token):
        """ Start an attempt holding only the questions the user last got wrong. """
        access_data = self._get_access_data(survey_token, False, ensure_token=False)
        if access_data['validity_code'] is not True:
            return self._redirect_with_error(access_data, access_data['validity_code'])

        survey_sudo = access_data['survey_sudo']
        review_survey_sudo = survey_sudo.review_survey_id
        if not review_survey_sudo:
            return request.redirect('/survey/start/%s' % survey_sudo.access_token)

        questions = review_survey_sudo._get_wrongly_answered_questions(request.env.user.partner_id)
        if not questions:
            return request.render('survey_answer_review.no_wrong_answer', {'survey': review_survey_sudo})

        answer_sudo = review_survey_sudo._create_answer(
            user=request.env.user,
            predefined_question_ids=[Command.set(questions.ids)],
        )
        return request.redirect('/survey/start/%s?answer_token=%s' % (
            review_survey_sudo.access_token, answer_sudo.access_token))
