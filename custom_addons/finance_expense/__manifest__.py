
{
    'name': "finance_expense",
    'version': '1.0',
    'depends': ['base', 'real_estate'],
    'category': 'Estate',
    'author': 'Bao',
    'description': """
This is a module for managing real estate data
    - User
    - Real estate
    - ...
""",
    'data': [
        'security/finance_groups.xml',
        'security/ir.model.access.csv',
        'security/finance_rules.xml',
        # 'views/finance_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}