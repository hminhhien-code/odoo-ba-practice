from odoo.exceptions import ValidationError
from odoo.fields import Command, Domain
from odoo.tests import HttpCase, new_test_user, tagged


@tagged('post_install', '-at_install')
class TestSlideTrack(HttpCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.learner = new_test_user(cls.env, 'track_learner', groups='base.group_portal')
        cls.channel = cls.env['slide.channel'].create({
            'name': 'Driving theory',
            'channel_type': 'training',
            'enroll': 'public',
            'visibility': 'public',
            'is_published': True,
            'track_label': 'Class',
            'track_ids': [
                Command.create({'name': 'Class A', 'sequence': 1}),
                Command.create({'name': 'Class B', 'sequence': 2, 'description': 'Cars'}),
            ],
        })
        cls.track_a, cls.track_b = cls.channel.track_ids
        cls.channel.default_track_id = cls.track_b

        def slide(name, sequence, track=None, is_category=False):
            return cls.env['slide.slide'].create({
                'name': name,
                'channel_id': cls.channel.id,
                'sequence': sequence,
                'is_category': is_category,
                'slide_category': 'article',
                'html_content': f'<p>{name}</p>',
                'is_published': True,
                'track_ids': [Command.set(track.ids)] if track else [],
            })

        cls.section_common = slide('Common section', 1, is_category=True)
        cls.lesson_common = slide('Lesson common to all', 2)
        cls.section_a = slide('Section of class A', 3, cls.track_a, is_category=True)
        cls.lesson_a = slide('Lesson only for A', 4, cls.track_a)
        cls.section_b = slide('Section of class B', 5, cls.track_b, is_category=True)
        cls.lesson_b1 = slide('First lesson only for B', 6, cls.track_b)
        cls.lesson_b2 = slide('Second lesson only for B', 7, cls.track_b)

    def _join(self, user):
        self.channel.with_user(user)._action_add_members(user.partner_id)
        return self.env['slide.channel.partner'].search([
            ('channel_id', '=', self.channel.id), ('partner_id', '=', user.partner_id.id)])

    def test_categorized_slides_follow_track(self):
        domain = Domain('channel_id', '=', self.channel.id) & Domain('is_category', '=', False) \
            & self.channel._get_track_slide_domain(self.track_a)
        data = self.channel.with_context(slide_track_id=self.track_a.id)._get_categorized_slides(domain, 'sequence')
        categories = [entry['category'] for entry in data if entry['category']]
        self.assertEqual(categories, [self.section_common, self.section_a])
        slides = [slide for entry in data for slide in entry['slides']]
        self.assertEqual(slides, [self.lesson_common, self.lesson_a])
        # without a track every section stays
        data = self.channel._get_categorized_slides(domain, 'sequence')
        self.assertIn(self.section_b, [entry['category'] for entry in data])

    def test_completion_counts_the_track_only(self):
        membership = self._join(self.learner)
        self.assertFalse(membership.track_id)
        self.assertEqual(membership._get_track(), self.track_b, 'Default track is used')

        self.lesson_common.with_user(self.learner).action_mark_completed()
        self.assertEqual(membership.completed_slides_count, 1)
        self.assertEqual(membership.completion, 33)
        self.assertEqual(membership.member_status, 'ongoing')
        self.assertEqual(self.channel.with_user(self.learner).completion, 33)

        (self.lesson_b1 | self.lesson_b2).with_user(self.learner).action_mark_completed()
        self.assertEqual(membership.completion, 100)
        self.assertEqual(membership.member_status, 'completed', 'Track done means course done')

    def test_switching_track_recomputes_progress(self):
        membership = self._join(self.learner)
        self.lesson_common.with_user(self.learner).action_mark_completed()
        membership.track_id = self.track_a
        membership._recompute_completion()
        self.assertEqual(membership.completion, 50)
        self.lesson_a.with_user(self.learner).action_mark_completed()
        self.assertEqual(membership.member_status, 'completed')

    def test_tracks_belong_to_their_course(self):
        other = self.env['slide.channel'].create({
            'name': 'Other course', 'track_ids': [Command.create({'name': 'Other track'})]})
        with self.assertRaises(ValidationError):
            self.lesson_a.track_ids = [Command.link(other.track_ids.id)]
        with self.assertRaises(ValidationError):
            self.channel.default_track_id = other.track_ids

    def test_course_page_shows_and_switches_track(self):
        self.authenticate(None, None)
        page = self.url_open(self.channel.website_url).text
        self.assertIn('Class B', page)
        self.assertIn('First lesson only for B', page)
        self.assertNotIn('Lesson only for A', page)
        self.assertNotIn('Section of class A', page)
        self.assertIn('Lesson common to all', page)

        response = self.url_open(
            f'/slides/{self.channel.id}/track/{self.track_a.id}', data={'csrf_token': self.csrf_token()})
        self.assertEqual(response.status_code, 200)
        page = response.text
        self.assertIn('Lesson only for A', page)
        self.assertNotIn('First lesson only for B', page)

    def test_member_switch_is_saved_and_neighbours_follow_track(self):
        membership = self._join(self.learner)
        self.authenticate('track_learner', 'track_learner')
        self.url_open(f'/slides/{self.channel.id}/track/{self.track_a.id}', data={'csrf_token': self.csrf_token()})
        self.assertEqual(membership.track_id, self.track_a)

        page = self.url_open(f'/slides/slide/{self.lesson_common.id}').text
        self.assertIn(f'/slides/slide/{self.env["ir.http"]._slug(self.lesson_a)}', page)
        self.assertNotIn(f'/slides/slide/{self.env["ir.http"]._slug(self.lesson_b1)}', page)

    def test_member_opens_every_lesson_of_a_section(self):
        """ Opening an article completes it and recomputes the progress, which must not
        prevent the page from reading the completion of the other lessons. """
        membership = self._join(self.learner)
        self.authenticate('track_learner', 'track_learner')
        for lesson in (self.lesson_common, self.lesson_b1, self.lesson_b2):
            response = self.url_open(f'/slides/slide/{lesson.id}?fullscreen=1')
            self.assertEqual(response.status_code, 200, lesson.name)
        self.assertEqual(membership.completion, 100)
        self.assertEqual(membership.member_status, 'completed')

    def test_switch_to_track_of_another_course_is_refused(self):
        self.authenticate(None, None)
        other = self.env['slide.channel'].create({
            'name': 'Other course', 'track_ids': [Command.create({'name': 'Other track'})]})
        response = self.url_open(
            f'/slides/{self.channel.id}/track/{other.track_ids.id}', data={'csrf_token': self.csrf_token()})
        self.assertEqual(response.status_code, 404)
