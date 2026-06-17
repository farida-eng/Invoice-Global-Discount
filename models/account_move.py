# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, fields, api

class AccountMove(models.Model):
    """Inherited account.move to add global discount functionality."""
    _inherit = 'account.move'

    discount = fields.Float(
        string='Discount (%)',
        digits='Discount',
        default=0.0,
        help='Global discount percentage to be applied to all product lines of this invoice.'
    )

    @api.onchange('discount')
    def _onchange_discount(self) -> None:
        """Apply the global discount to all product lines when modified in the UI."""
        for move in self:
            for line in move.invoice_line_ids:
                line.discount = move.discount

    @api.model_create_multi
    def create(self, vals_list: list) -> models.Model:
        """Override create to propagate global discount to lines."""
        moves = super(AccountMove, self).create(vals_list)
        for move in moves:
            if move.discount:
                for line in move.invoice_line_ids:
                    if not line.discount:
                        line.discount = move.discount
        return moves

    def write(self, vals: dict) -> bool:
        """Override write to propagate global discount if changed."""
        res = super(AccountMove, self).write(vals)
        if 'discount' in vals:
            for move in self:
                for line in move.invoice_line_ids:
                    line.discount = move.discount
        return res
