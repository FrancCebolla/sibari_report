from odoo import api, SUPERUSER_ID

def post_init_hook(env):
    env = api.Environment(env.cr, SUPERUSER_ID, {})
    # Buscar nuestro nuevo layout
    layout = env.ref('sibari_reports.external_layout_sibari', raise_if_not_found=False)
    if layout:
        companies = env['res.company'].search([])
        for company in companies:
            # Asignar el layout
            company.external_report_layout_id = layout.id
            # Forzar colores corporativos (Negro para textos principales)
            company.primary_color = '#000000'
            company.secondary_color = '#666666'