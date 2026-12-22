from odoo import fields, models


class SlideChannelTrack(models.Model):
    _name = 'slide.channel.track'
    _description = 'Course Track'
    _order = 'channel_id, sequence, id'

    name = fields.Char('Name', required=True, translate=True)
    description = fields.Char('Description', translate=True)
    sequence = fields.Integer('Sequence', default=10)
    channel_id = fields.Many2one('slide.channel', 'Course', required=True, index=True, ondelete='cascade')
