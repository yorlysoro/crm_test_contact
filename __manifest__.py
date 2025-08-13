{
    'name': 'CRM Test Contact',
    'version': '18.0.1.0.0',
    'summary': 'Extensión de CRM para contactos',
    'description': 'Módulo para extender funcionalidades de crm.lead.',
    'author': 'Yorlys Oropeza',
    'website': 'https://yorlysoro.github.io/yorlysoro/',
    'category': 'CRM',
    'depends': ['crm'],
    'data': [
        'security/ir.model.access.csv',
        'views/crm_order_view.xml',
    ],
    'demo': [
        'data/demo_data.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
