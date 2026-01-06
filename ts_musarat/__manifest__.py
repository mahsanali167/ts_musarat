# -*- coding: utf-8 -*-
{
    'name': 'Contact Department Info',
    'version': '16.0.1.0.0',
    'category': 'Contacts',
    'summary': 'Add department information to contacts',
    'description': """
Contact Department Information
===============================

This module extends the contacts module to add:

* Department field (linked to HR departments)
* Contact person field
* Custom name field

Features
--------

* New notebook page in contact form
* Department information tracking
* Easy access to employee department data
    """,
    'author': 'Your Company',
    'website': 'https://www.yourcompany.com',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'contacts',
        'hr',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/contact_page.xml',

    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}