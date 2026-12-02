from odoo import models

#precisa disso no odoo16 pra nao dar erro de campo invalido: phone_sanitized
class ResPartner(models.Model):
    _inherit = ['res.partner', 'mail.thread.phone']