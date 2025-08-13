from odoo import models, fields


class CrmLead(models.Model):
    _inherit = 'crm.lead'



    x_lead_category = fields.Selection([
        ('residential', 'Residential'),
        ('business', 'Business'),
        ('government', 'Government'),
    ], string='Lead Category', tracking=True)

    x_delivery_deadline = fields.Date(string='Processing Deadline', tracking=True)
    x_approved_by = fields.Many2one('res.users', string='Approved By', tracking=True)
    x_approved_date = fields.Date(string='Approval Date', index=True, tracking=True)
    x_duration_since_approved = fields.Float(string='Duration Since Approval (days)', compute='_compute_duration_since_approved')
    x_installation_required = fields.Boolean(string='Installation Required', tracking=True)
    x_installation_date = fields.Date(string='Installation Date', tracking=True)
    x_contract_reference = fields.Char(string='Contract Reference', tracking=True)
    x_support_required = fields.Boolean(string='Support Required', tracking=True)

    # Metodos computados
    def _compute_duration_since_approved(self):
        for record in self:
            if record.x_approved_by and record.x_approved_date:
                record.x_duration_since_approved = (fields.Date.today() - record.x_approved_date).days
            else:
                record.x_duration_since_approved = 0.0

    # Logica de negocio 
    def action_approve_lead(self):
        for record in self:
            record.x_approved_by = self.env.user
            record.x_approved_date = fields.Date.today()
