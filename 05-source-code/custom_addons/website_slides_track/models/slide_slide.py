from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class SlideSlide(models.Model):
    _inherit = 'slide.slide'

    track_ids = fields.Many2many(
        'slide.channel.track', 'slide_slide_channel_track_rel', 'slide_id', 'track_id',
        string='Tracks', domain="[('channel_id', '=', channel_id)]",
        help="Tracks this content belongs to. Leave empty when it is common to every track of the course.")

    @api.constrains('track_ids', 'channel_id')
    def _check_track_ids(self):
        for slide in self:
            if slide.track_ids.channel_id - slide.channel_id:
                raise ValidationError(_('The tracks of "%s" must belong to its own course.', slide.name))
