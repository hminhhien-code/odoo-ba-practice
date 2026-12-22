from odoo import _, api, fields, models
from odoo.exceptions import ValidationError
from odoo.fields import Domain


class SlideChannel(models.Model):
    _inherit = 'slide.channel'

    track_ids = fields.One2many('slide.channel.track', 'channel_id', 'Tracks', copy=True)
    default_track_id = fields.Many2one(
        'slide.channel.track', 'Default Track', domain="[('channel_id', '=', id)]",
        help="Track shown to learners who have not picked one yet.")
    track_label = fields.Char(
        'Track Label', translate=True, default=lambda self: _('Track'),
        help='What a track is called on the course page, e.g. "Class" or "Level".')

    @api.constrains('default_track_id', 'track_ids')
    def _check_default_track_id(self):
        for channel in self:
            if channel.default_track_id and channel.default_track_id.channel_id != channel:
                raise ValidationError(_('The default track of "%s" must be one of its own tracks.', channel.name))

    def _get_default_track(self):
        self.ensure_one()
        return self.default_track_id or self.track_ids[:1]

    def _get_track_slide_domain(self, track):
        """Contents of `track`: those tagged with it and those tagged with no track."""
        return Domain('track_ids', '=', False) | Domain('track_ids', 'in', track.ids)

    def _get_track_content_slides(self, track):
        """Published lessons (no sections) of `track`, in course order."""
        self.ensure_one()
        return self.env['slide.slide'].sudo().search(
            Domain('channel_id', '=', self.id) & Domain('is_category', '=', False)
            & Domain('is_published', '=', True) & self._get_track_slide_domain(track),
            order='sequence, id',
        )

    def _get_categorized_slides(self, base_domain, order, force_void=True, limit=False, offset=False):
        category_data = super()._get_categorized_slides(
            base_domain, order, force_void=force_void, limit=limit, offset=offset)
        track = self.env['slide.channel.track'].browse(self.env.context.get('slide_track_id'))
        if not track:
            return category_data
        return [
            data for data in category_data
            if not data['category'] or not data['category'].track_ids or track in data['category'].track_ids
        ]

    def _compute_user_statistics(self):
        super()._compute_user_statistics()
        tracked_channels = self.filtered('track_ids')
        if not tracked_channels:
            return
        # the membership completion of a course with tracks counts the learner's track only
        memberships = self.env['slide.channel.partner'].sudo().search([
            ('channel_id', 'in', tracked_channels.ids),
            ('partner_id', '=', self.env.user.partner_id.id),
        ])
        completion_per_channel = {membership.channel_id.id: membership.completion for membership in memberships}
        for channel in tracked_channels:
            if not channel.completed:
                channel.completion = completion_per_channel.get(channel.id, 0)
