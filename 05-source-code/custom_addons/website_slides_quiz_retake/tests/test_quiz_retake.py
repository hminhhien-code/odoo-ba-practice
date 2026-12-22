from odoo.fields import Command
from odoo.tests import HttpCase, new_test_user, tagged


@tagged('post_install', '-at_install')
class TestQuizRetake(HttpCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.learner = new_test_user(cls.env, 'quiz_retake_learner', groups='base.group_portal')
        cls.channel = cls.env['slide.channel'].create({
            'name': 'English',
            'channel_type': 'training',
            'enroll': 'public',
            'visibility': 'public',
            'is_published': True,
        })
        cls.slide, _other_slide = cls.env['slide.slide'].create([{
            'name': 'Unit 1',
            'channel_id': cls.channel.id,
            'slide_category': 'article',
            'html_content': '<p>Hello</p>',
            'is_published': True,
            'question_ids': [Command.create({
                'question': 'Are you a student?',
                'answer_ids': [
                    Command.create({'text_value': 'Yes, I am.', 'is_correct': True}),
                    Command.create({'text_value': 'Yes, I amn\'t.'}),
                ],
            })],
        }, {
            # a second content keeps the course unfinished, so that the karma of
            # finishing the course does not mix with the karma of the quiz
            'name': 'Unit 2',
            'channel_id': cls.channel.id,
            'slide_category': 'article',
            'html_content': '<p>Good morning</p>',
            'is_published': True,
        }])
        cls.right, cls.wrong = cls.slide.question_ids.answer_ids
        cls.channel.with_user(cls.learner)._action_add_members(cls.learner.partner_id)

    def _karma(self):
        self.env.invalidate_all()
        return self.learner.karma

    def _membership(self):
        self.env.invalidate_all()
        return self.env['slide.slide.partner'].search([
            ('slide_id', '=', self.slide.id), ('partner_id', '=', self.learner.partner_id.id)])

    def _submit(self, answer):
        return self.make_jsonrpc_request('/slides/slide/quiz/submit', {
            'slide_id': self.slide.id, 'answer_ids': answer.ids})

    def test_retake_cannot_farm_karma(self):
        self.authenticate(self.learner.login, self.learner.login)
        karma_start = self._karma()

        self.assertFalse(self._submit(self.wrong)['completed'])
        self.assertTrue(self._submit(self.right)['completed'])
        self.assertEqual(self._karma(), karma_start + self.slide.quiz_second_attempt_reward)

        # what the Retake quiz button calls
        self.make_jsonrpc_request('/slides/slide/set_uncompleted', {'slide_id': self.slide.id})
        self.assertFalse(self._membership().completed)
        self.assertEqual(self._membership().quiz_attempts_count, 2, 'attempts are kept')
        self.assertEqual(self._karma(), karma_start, 'the karma of the quiz is taken back')

        self.assertTrue(self._submit(self.right)['completed'])
        self.assertEqual(self._karma(), karma_start + self.slide.quiz_third_attempt_reward,
                         'passing again gives the reward of the next attempt')

    def _tour_retake(self, url):
        self.authenticate(self.learner.login, self.learner.login)
        self.assertTrue(self._submit(self.right)['completed'])
        self.start_tour(url, 'slides_quiz_retake', login=self.learner.login)
        self.assertFalse(self._membership().completed)

    def test_retake_button(self):
        self._tour_retake(f'/slides/slide/{self.slide.id}')

    def test_retake_button_fullscreen(self):
        self._tour_retake(f'/slides/slide/{self.slide.id}?fullscreen=1&quiz=1')
