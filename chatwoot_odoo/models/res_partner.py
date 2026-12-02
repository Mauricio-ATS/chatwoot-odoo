from odoo import models, fields


class ResPartner(models.Model):
    _inherit = 'res.partner'

    phone_sanitized = fields.Char(
        string='Sanitized Phone',
        compute='_compute_phone_sanitized',
    )

    def _compute_phone_sanitized(self):
        for partner in self:
            partner.phone_sanitized = partner.phone_get_sanitized_number(
                partner.phone or partner.mobile
            )