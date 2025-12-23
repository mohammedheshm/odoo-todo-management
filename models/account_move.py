from odoo import api, models, fields


class AccountMove(models.Model):
    _inherit = "account.move"

    def action_do_somthing(self):
        print("Do Something!")
