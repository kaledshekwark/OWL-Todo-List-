# -*- coding: utf-8 -*-
{
    'name' : 'OWL Tutorial',
    'version' : '17.0',
    'summary': 'OWL Tutorial',
    'sequence': -1,
    'description': """OWL Tutorial""",
    'category': 'Tutorial OWL',
    'author': 'khaled Alsheekh warak ',
        'depends': [
        'sale',
        'mail',
        'website_slides',
        'hr',
    ],
    'license': 'AGPL-3',

    'data': [
        'security/ir.model.access.csv',
        'views/todo_list.xml'
    ],
    'demo': [
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'assets': {
        'web.assets_backend': [
            'owl/static/src/components/*/*.js',
            'owl/static/src/components/*/*.xml',

        ],
    },
}