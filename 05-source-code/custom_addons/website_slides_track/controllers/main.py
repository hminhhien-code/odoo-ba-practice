from werkzeug.exceptions import NotFound

from odoo import http
from odoo.http import request

from odoo.addons.website_slides.controllers.main import WebsiteSlides


class WebsiteSlidesTrack(WebsiteSlides):

    # TRACK UTILITIES
    # --------------------------------------------------

    def _get_session_track_key(self, channel):
        return f'slide_track_{channel.id}'

    def _get_member_of_channel(self, channel):
        if self.env.website.is_public_user():
            return self.env['slide.channel.partner']
        return self.env['slide.channel.partner'].sudo().search([
            ('channel_id', '=', channel.id),
            ('partner_id', '=', request.env.user.partner_id.id),
        ], limit=1)

    def _get_channel_track(self, channel):
        """Track the current visitor follows in `channel`: for an attendee the one of
        their membership (default track if none), else the one picked in this
        session, else the default one."""
        channel_sudo = channel.sudo()
        if not channel_sudo.track_ids:
            return request.env['slide.channel.track']
        if membership := self._get_member_of_channel(channel_sudo):
            return membership._get_track()
        session_track_id = request.session.get(self._get_session_track_key(channel_sudo))
        session_track = channel_sudo.track_ids.filtered(lambda track: track.id == session_track_id)
        return session_track or channel_sudo._get_default_track()

    # CHANNEL CONTENT
    # --------------------------------------------------

    def _get_channel_slides_base_domain(self, channel):
        base_domain = super()._get_channel_slides_base_domain(channel)
        if track := self._get_channel_track(channel):
            base_domain &= channel._get_track_slide_domain(track)
        return base_domain

    def _get_slide_detail(self, slide):
        track = self._get_channel_track(slide.channel_id)
        if not track:
            return super()._get_slide_detail(slide)
        values = super()._get_slide_detail(slide.with_context(slide_track_id=track.id))
        # previous / next follow the contents of the track, not of the whole course
        track_slides = [track_slide for data in values['category_data'] for track_slide in data['slides']]
        if slide in track_slides:
            index = track_slides.index(slide)
            values['previous_slide'] = track_slides[index - 1] if index > 0 else None
            values['next_slide'] = track_slides[index + 1] if index < len(track_slides) - 1 else None
        return values

    @http.route()
    def channel(self, channel=False, channel_id=False, **kw):
        record = channel or request.env['slide.channel'].sudo().browse(channel_id).exists()
        track = self._get_channel_track(record) if record else request.env['slide.channel.track']
        if track:
            request.update_context(slide_track_id=track.id)
            if channel:
                channel = channel.with_context(slide_track_id=track.id)
        response = super().channel(channel=channel, channel_id=channel_id, **kw)
        if track and getattr(response, 'qcontext', None) is not None:
            response.qcontext.update({
                'channel_track': track,
                'channel_tracks': track.channel_id.track_ids,
            })
        return response

    # TRACK SELECTION
    # --------------------------------------------------

    @http.route('/slides/<int:channel_id>/track/<int:track_id>', type='http', auth='public',
                website=True, methods=['POST'], sitemap=False)
    def slide_channel_set_track(self, channel_id, track_id, **kw):
        track = request.env['slide.channel.track'].sudo().browse(track_id).exists()
        if not track or track.channel_id.id != channel_id:
            raise NotFound()
        request.session[self._get_session_track_key(track.channel_id)] = track.id
        if membership := self._get_member_of_channel(track.channel_id):
            membership.track_id = track
            membership._recompute_completion()
        return request.redirect(track.channel_id.website_url)

    @http.route()
    def slide_channel_join(self, channel_id):
        result = super().slide_channel_join(channel_id)
        if not isinstance(result, dict):
            channel = request.env['slide.channel'].sudo().browse(channel_id)
            session_track_id = request.session.get(self._get_session_track_key(channel))
            session_track = channel.track_ids.filtered(lambda track: track.id == session_track_id)
            if session_track and (membership := self._get_member_of_channel(channel)):
                membership.track_id = session_track
                membership._recompute_completion()
        return result
