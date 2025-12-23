{
    'name': "Todo App",
    'author': "Mohammed Hesham",
    'category': '',
    'version': '17.0.0.1.0',
    'depends': ['base', 'contacts', 'mail', 'account_accountant'],

    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'views/todo_menu.xml',
        'views/account_move.xml',
        'views/todo_view.xml',
        'wizard/assign_tasks_for_user_view.xml',
        'reports/tasks_report.xml',
    ],
    'application': True,
}
