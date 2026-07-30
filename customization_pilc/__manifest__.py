{
    'name': 'PiLC Customizations',
    'version': '1.0.0',
    'author': 'santiago.paya@gestecad.com',
    #'description': """ """,
    'installable': True,
    'application': False,
    'license': 'AGPL-3',
    'category': 'PiLC',
    'depends': ['base', 'accountant'],
    'data': [
        'data/base.report_paperformat_data_pilc.xml',
        'data/base.action_clean_es_address.xml',
        'views/account.journal_dashboard_kanban.xml',
    ],
}
