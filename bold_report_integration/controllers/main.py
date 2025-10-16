from odoo import http
from odoo.http import request

class CustomSalesReport(http.Controller):

    @http.route('/custom/sales/report', type='json', auth='user')
    def load_sales_report(self):
        user = request.env.user

        # Only show groups where the user is assigned
        groups = request.env['bold.report.group'].sudo().search([
            ('allowed_user_ids', 'in', [user.id])
        ])
        grouped_data = []

        for group in groups:
            # Only show configs assigned to the current user
            configs = request.env['bold.report.config'].sudo().search([
                ('group_id', '=', group.id),
                ('allowed_user_ids', 'in', [user.id])
            ])
            grouped_data.append({
                'group': group,
                'configs': configs
            })

        # Load server settings
        settings = request.env['bold.report.server.settings'].sudo().search([], limit=1)
        settings_json = {
            'report_server_url': settings.report_server_url if settings else '',
            'report_service_url': settings.report_service_url if settings else '',
            'report_server_token': settings.report_server_token if settings else '',
        }

        # Render template
        html = request.env['ir.ui.view']._render_template(
            'bold_report_integration.custom_sales_report_template',
            {'groups': grouped_data}
        )

        # Return JSON
        groups_json = [{
            'group': {'id': g['group'].id, 'name': g['group'].name},
            'configs': [
                {
                    'id': c.id,
                    'title': c.title,
                    'report_url': c.report_url,
                    'module': c.module
                }
                for c in g['configs']
            ]
        } for g in grouped_data]

        return {'html': html, 'groups': groups_json, 'settings': settings_json}
