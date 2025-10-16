from odoo import models, fields, api

class BoldReportGroup(models.Model):
    _name = 'bold.report.group'
    _description = 'Bold Report Group'

    name = fields.Char(string='Group Name', required=True)
    config_ids = fields.One2many(
        'bold.report.config',
        'group_id',
        string='Report Configs'
    )
    allowed_user_ids = fields.Many2many(
        'res.users',
        'bold_report_group_user_rel',
        'group_id',
        'user_id',
        string='Allowed Users'
    )

    @api.model
    def create(self, vals): 
        record = super(BoldReportGroup, self).create(vals) 
        if self.env.user not in record.allowed_user_ids:
            record.allowed_user_ids = [(4, self.env.user.id)]

        return record
