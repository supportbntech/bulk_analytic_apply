from odoo import models, fields, api, _


class AccountMove(models.Model):
    _inherit = 'account.move'
    
    bulk_analytic = fields.Json(string='Default Analytic')
    analytic_precision = fields.Integer(
        store=False,
        default=lambda self: self.env['decimal.precision'].precision_get("Percentage Analytic"),
    )


class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    @api.depends('account_id', 'partner_id', 'product_id', 'move_id.bulk_analytic')
    def _compute_analytic_distribution(self):
        for line in self:
            if line.move_id.bulk_analytic:
                line.analytic_distribution = line.move_id.bulk_analytic
        super()._compute_analytic_distribution()
