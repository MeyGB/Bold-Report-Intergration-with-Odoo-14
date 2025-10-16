from odoo import models, fields

class BoldReportServerSettings(models.Model):
    _name = 'bold.report.server.settings'
    _description = 'Bold Report Server Settings'

    report_server_url = fields.Char(string='Report Server URL')
    report_service_url = fields.Char(string='Report Service URL')
    report_server_token = fields.Char(string='Token')
