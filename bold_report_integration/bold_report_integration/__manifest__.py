{
    'name': 'Bold Report Integration',
    'version': '14.0.1.0.0',
    'summary': 'Backend report page under Sales',
    'category': 'Sales',
    'depends': ['base', 'sale'],
    'images': ['static/description/bold.png'],
    'data': [
        'views/assets.xml',
        'views/menu.xml',
        'views/template.xml',
        'views/res_config_settings_view.xml',
        'views/bold_report_config_view.xml',
        'views/bold_report_group_view.xml',
        'security/ir.model.access.csv',
    ],
    'assets': {
        'web.assets_backend': [  
            'bold_report_integration/static/src/js/custom_report.js',
        ],
    },
    'installable': True,
    'application': False,
}
