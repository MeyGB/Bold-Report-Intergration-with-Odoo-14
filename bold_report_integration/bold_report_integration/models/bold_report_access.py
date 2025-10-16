# models/bold_report_access.py
from odoo import models, fields

class BoldReportAccess(models.Model):
    _name = 'bold.report.access'
    _description = 'Bold Report Access Control'
    _rec_name = 'report_config_id'

    user_id = fields.Many2one('res.users', string='User',
                              help='Specific user allowed to view the report')
    group_id = fields.Many2one('res.groups', string='Group',
                               help='Specific group allowed to view the report')
    report_config_id = fields.Many2one('bold.report.config', string='Report', required=True, ondelete='cascade')
