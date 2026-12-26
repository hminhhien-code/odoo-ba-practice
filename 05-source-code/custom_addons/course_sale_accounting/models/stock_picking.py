from odoo import models


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    def _action_done(self):
        result = super()._action_done()
        deliveries = self.filtered(lambda p: p.state == 'done' and p.picking_type_code == 'outgoing')
        deliveries.sudo().sale_id._invoice_delivered_goods()
        return result
