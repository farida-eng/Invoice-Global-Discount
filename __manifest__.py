# -*- coding: utf-8 -*-
{
    'name': 'Invoice Global Discount',
    'summary': 'Adds a global discount percentage field to invoices.',
    'description': """
This module adds a global discount percentage field to the invoice header.
Applying a discount percentage automatically updates the discount on all invoice lines,
recalculating the untaxed, tax, and total amounts accordingly.
    """,
    'author': 'ENG/Farida',
    'category': 'Accounting/Accounting',
    'version': '17.0.1.0.0',
    'depends': [
        'account',
    ],
    'data': [
        'views/account_move_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': True,
    'license': 'LGPL-3',
}
