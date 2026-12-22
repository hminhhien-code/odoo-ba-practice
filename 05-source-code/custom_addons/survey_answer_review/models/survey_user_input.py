from odoo import models


class SurveyUserInput(models.Model):
    _inherit = 'survey.user_input'

    def _get_question_results(self):
        """ Return whether each scored question was answered correctly. Questions left
        unanswered are wrong once the attempt is done, and ignored before. """
        self.ensure_one()
        lines_by_question = self.user_input_line_ids.grouped('question_id')
        results = {}
        for question in self.predefined_question_ids.filtered('is_scored_question'):
            lines = lines_by_question.get(question)
            if not lines:
                if self.state == 'done':
                    results[question] = False
            elif question.question_type == 'multiple_choice':
                results[question] = (
                    lines.suggested_answer_id == question.suggested_answer_ids.filtered('is_correct'))
            else:
                results[question] = lines[0].answer_is_correct
        return results
