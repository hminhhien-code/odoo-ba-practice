import json

from odoo.exceptions import ValidationError
from odoo.fields import Command
from odoo.tests import HttpCase, new_test_user, tagged


@tagged('post_install', '-at_install')
class TestAnswerReview(HttpCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.user = new_test_user(cls.env, 'review_user', groups='base.group_portal')
        cls.other_user = new_test_user(cls.env, 'other_review_user', groups='base.group_portal')
        cls.practice = cls._create_survey('Practice', scoring_type='scoring_with_answers_after_page')
        cls.practice.review_survey_id = cls.practice
        cls.exam = cls._create_survey(
            'Exam', scoring_type='scoring_with_answers', certification=True, review_survey_id=cls.practice.id)

    @classmethod
    def _create_survey(cls, title, **values):
        return cls.env['survey.survey'].create({
            'title': title,
            'access_mode': 'public',
            'users_login_required': True,
            'questions_layout': 'page_per_question',
            'questions_selection': 'random',
            'question_and_page_ids': [
                Command.create({
                    'title': 'Section', 'is_page': True, 'question_type': False,
                    'sequence': 0, 'random_questions_count': 3,
                }),
                *(Command.create({
                    'title': f'Question {number}',
                    'reference': f'Q{number}',
                    'explanation': f'Because <{number}>',
                    'question_type': 'simple_choice',
                    'sequence': number,
                    'suggested_answer_ids': [
                        Command.create({'value': 'Right', 'is_correct': True, 'answer_score': 1}),
                        Command.create({'value': 'Wrong'}),
                    ],
                }) for number in range(1, 4)),
            ],
            **values,
        })

    def _answer(self, survey, results, user=None, done=True):
        """ Take the survey; results maps a question number to whether it is answered correctly. """
        user_input = survey._create_answer(user=user or self.user)
        user_input._mark_in_progress()
        for number, is_correct in results.items():
            question = survey.question_ids.filtered(lambda q: q.reference == f'Q{number}')
            answer = question.suggested_answer_ids.filtered(lambda a: a.is_correct == is_correct)
            user_input._save_lines(question, str(answer.id))
        if done:
            user_input._mark_done()
        return user_input

    def _wrong_references(self, user=None):
        return self.practice._get_wrongly_answered_questions((user or self.user).partner_id).mapped('reference')

    def test_wrong_answers_are_gathered_from_both_surveys(self):
        self._answer(self.exam, {1: True, 2: False, 3: True})
        self._answer(self.practice, {1: False, 2: False, 3: True})
        questions = self.practice._get_wrongly_answered_questions(self.user.partner_id)
        self.assertEqual(questions.mapped('reference'), ['Q1', 'Q2'])
        self.assertEqual(questions.survey_id, self.practice)
        self.assertFalse(self._wrong_references(self.other_user))

    def test_last_answer_wins(self):
        self._answer(self.exam, {1: False, 2: False, 3: True})
        self._answer(self.practice, {1: True}, done=False)
        self.assertEqual(self._wrong_references(), ['Q2'])
        self._answer(self.practice, {1: False}, done=False)
        self.assertEqual(self._wrong_references(), ['Q1', 'Q2'])

    def test_unanswered_question_is_wrong_once_done(self):
        user_input = self._answer(self.exam, {1: True}, done=False)
        self.assertFalse(self._wrong_references())
        user_input._mark_done()
        self.assertEqual(self._wrong_references(), ['Q2', 'Q3'])

    def test_review_survey_cannot_be_a_certification(self):
        with self.assertRaises(ValidationError):
            self.practice.review_survey_id = self.exam
        with self.assertRaises(ValidationError):
            self.practice.certification = True
        with self.assertRaises(ValidationError):
            self.practice.questions_selection = 'all'

    def test_review_route(self):
        self.authenticate('review_user', 'review_user')
        url = f'/survey/review/{self.exam.access_token}'
        attempts = self.env['survey.user_input'].search_count([('survey_id', '=', self.practice.id)])
        self.assertIn('o_survey_no_wrong_answer', self.url_open(url).text)
        self.assertEqual(
            self.env['survey.user_input'].search_count([('survey_id', '=', self.practice.id)]), attempts)

        self._answer(self.exam, {1: True, 2: False, 3: True})
        self.url_open(url).raise_for_status()
        review = self.env['survey.user_input'].search(
            [('survey_id', '=', self.practice.id)], order='id desc', limit=1)
        self.assertEqual(review.partner_id, self.user.partner_id)
        self.assertEqual(review.predefined_question_ids.mapped('reference'), ['Q2'])

    def test_review_route_requires_login(self):
        response = self.url_open(f'/survey/review/{self.exam.access_token}', allow_redirects=False)
        self.assertEqual(response.status_code, 303)
        self.assertIn('/web/login', response.headers['Location'])

    def test_explanation_after_answer_only(self):
        self.authenticate('review_user', 'review_user')
        user_input = self._answer(self.practice, {}, done=False)
        question = user_input.predefined_question_ids[0]
        page = self.url_open(f'/survey/start/{self.practice.access_token}?answer_token={user_input.access_token}').text
        self.assertIn(question.title, page)
        self.assertNotIn('Because', page)
        correct_answers, result = self.make_jsonrpc_request(
            f'/survey/submit/{self.practice.access_token}/{user_input.access_token}',
            {'question_id': question.id, str(question.id): str(question.suggested_answer_ids[1].id)})
        self.assertEqual(list(correct_answers), [str(question.id)])
        self.assertIn('Because &lt;', result['explanations'][str(question.id)])

    def test_exam_does_not_reveal_explanations_before_the_end(self):
        self.authenticate('review_user', 'review_user')
        user_input = self._answer(self.exam, {}, done=False)
        print_url = f'/survey/print/{self.exam.access_token}?answer_token={user_input.access_token}'
        question = user_input.predefined_question_ids[0]
        result = self.make_jsonrpc_request(
            f'/survey/submit/{self.exam.access_token}/{user_input.access_token}',
            {'question_id': question.id, str(question.id): str(question.suggested_answer_ids[1].id)})
        self.assertNotIn('Because', json.dumps(result))
        self.assertNotIn('Because', self.url_open(print_url).text)
        user_input._mark_done()
        self.assertIn('Because', self.url_open(print_url).text)
