from collections import defaultdict

from odoo import fields, models


class SlideChannelPartner(models.Model):
    _inherit = 'slide.channel.partner'

    track_id = fields.Many2one(
        'slide.channel.track', 'Track', index='btree_not_null', ondelete='set null',
        domain="[('channel_id', '=', channel_id)]",
        help="Track picked by the attendee. Empty means the default track of the course.")

    def _get_track(self):
        self.ensure_one()
        if self.track_id and self.track_id.channel_id == self.channel_id:
            return self.track_id
        return self.channel_id._get_default_track()

    def _recompute_completion(self):
        super()._recompute_completion()
        if tracked := self.filtered(lambda m: m.channel_id.track_ids and m.member_status != 'invited'):
            tracked._recompute_track_completion()

    def _recompute_track_completion(self):
        """Count the progress of each attendee on the contents of their track only.

        A completed membership keeps its status (as in the standard course), but its
        figures follow the track, so that switching track shows the progress there.
        """
        done_per_member = defaultdict(set)
        # Group rather than fetch the records: `slide.slide._compute_user_membership_id` reads `vote`
        # and `completed` without sudo, and relies on them being in cache whenever `slide_id` is.
        for channel, partner, slides in self.env['slide.slide.partner'].sudo()._read_group([
            ('channel_id', 'in', self.channel_id.ids),
            ('partner_id', 'in', self.partner_id.ids),
            ('completed', '=', True),
        ], ['channel_id', 'partner_id'], ['slide_id:recordset']):
            done_per_member[channel.id, partner.id].update(slides.ids)

        track_slides_cache = {}
        completed_records = self.env['slide.channel.partner']
        for membership in self:
            track = membership._get_track()
            key = (membership.channel_id.id, track.id)
            if key not in track_slides_cache:
                track_slides_cache[key] = set(membership.channel_id._get_track_content_slides(track).ids)
            track_slide_ids = track_slides_cache[key]
            done_count = len(track_slide_ids & done_per_member[membership.channel_id.id, membership.partner_id.id])

            membership.completed_slides_count = done_count
            membership.completion = round(100.0 * done_count / (len(track_slide_ids) or 1))
            if membership.member_status == 'completed' or not membership.channel_id.active:
                continue
            if track_slide_ids and done_count >= len(track_slide_ids):
                membership.member_status = 'completed'
                completed_records += membership
            else:
                membership.member_status = 'ongoing' if done_count else 'joined'

        if completed_records:
            completed_records._post_completion_update_hook(completed=True)
            completed_records._send_completed_mail()
