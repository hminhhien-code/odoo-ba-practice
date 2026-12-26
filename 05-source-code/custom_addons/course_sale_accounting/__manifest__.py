{
    'name': 'Course and Book Sales Accounting',
    'version': '1.0.0',
    'author': 'Streamline Store',
    'category': 'Accounting/Accounting',
    'summary': 'Post online book and course orders to the Vietnamese chart of accounts, from payment to refund',
    'description': """
Links the online course shop to Odoo Accounting on Community edition:

- the revenue of a paid course goes to unearned revenue and is recognized over the access period;
- books are invoiced when they are delivered, courses when they are paid;
- staff confirm bank transfers and cash on delivery from the sales order;
- paid courses cannot be paid cash on delivery;
- refunding a course is always in full, stops the revenue recognition and closes the access;
- payment gateway settlement and trial balance, which Community does not provide.
""",
    'depends': [
        'account_payment_custom',
        'l10n_vn',
        'stock_delivery',
        'website_sale_slides',
    ],
    'data': [
        'security/ir.access.csv',
        'data/account_payment_method_data.xml',
        'data/product_category_data.xml',
        'views/account_move_views.xml',
        'views/res_config_settings_views.xml',
        'views/sale_order_views.xml',
        'wizard/payment_settlement_views.xml',
        'wizard/trial_balance_views.xml',
    ],
    'post_init_hook': '_post_init_hook',
    'license': 'LGPL-3',
}
