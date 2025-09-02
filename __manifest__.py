{
    'name': 'Bulk Analytic Apply',
    'version': '1.0',
    'category': 'Accounting',
    'summary': 'Apply Analytic Account on all lines based on the parent record',
    'description': """
    """,
    'author': 'Slomax',
    'depends': ['base', 'account', 'analytic'],
    'data': [
        'views/account_move_views.xml',
    ],
    'installable': True,
    'auto_install': False,
    'application': False,
    'license': 'OPL-1',
}