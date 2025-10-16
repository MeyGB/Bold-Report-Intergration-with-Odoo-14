from odoo import models, fields, api

class BoldReportConfig(models.Model):
    _name = "bold.report.config"
    _description = "Bold Report Configuration"

    name = fields.Char(required=True)
    group_id = fields.Many2one('bold.report.group', string="Group")
    title = fields.Char(string="Report Title")
    report_url = fields.Char(string="Report URL")
    module = fields.Char(string="Module")

    allowed_user_ids = fields.Many2many(
        'res.users',
        'bold_report_config_user_rel',
        'config_id',
        'user_id',
        string="Allowed Users"
    )

    # allowed_group_ids = fields.Many2many(
    #     'res.groups',   # <-- Odoo security groups, not your custom groups
    #     'bold_report_config_group_rel',
    #     'config_id',
    #     'group_id',
    #     string="Allowed Security Groups"
    # )

    @api.model
    def create(self, vals):
        record = super(BoldReportConfig, self).create(vals)
        if self.env.user not in record.allowed_user_ids:
            record.allowed_user_ids = [(4, self.env.user.id)]
        return record
