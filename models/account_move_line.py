# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, fields, api

class AccountMoveLine(models.Model):
    """Inherited account.move.line to handle default discount from header."""
    _inherit = 'account.move.line'

    @api.onchange('product_id')
    def _onchange_product_id_set_discount(self) -> None:
        """Automatically set the line discount to the invoice global discount when product changes."""
        if self.move_id.discount:
            self.discount = self.move_id.discount
