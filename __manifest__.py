{
    'name': 'Sibari Corporate Reports',
    'version': '1.0',
    'category': 'Productivity',
    'summary': 'Diseño corporativo SIBARI (Fuentes Custom + Auto Config)',
    'depends': ['base', 'web'],
    'data': [
        'views/report_templates.xml',
    ],
    'assets': {
        'web.report_assets_common': [
            'sibari_reports/static/src/scss/sibari_style.scss',
        ],
    },
    'post_init_hook': 'post_init_hook',
    'installable': True,
    'license': 'LGPL-3',
}