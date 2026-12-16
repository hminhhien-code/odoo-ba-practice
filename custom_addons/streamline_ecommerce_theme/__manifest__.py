{
    'name': 'Streamline Store Theme',
    'version': '2.0.0',
    'author': 'Streamline Store',
    'category': 'Website/Website',
    'summary': 'Homepage, contact page, header, footer and sample catalog of Streamline Store',
    'depends': ['website_sale'],
    'data': [
        'data/website_menu_data.xml',
        'data/product_public_category_data.xml',
        'data/product_template_data.xml',
        'views/header_templates.xml',
        'views/homepage_templates.xml',
        'views/contactus_templates.xml',
        'views/footer_templates.xml',
    ],
    'assets': {
        'web._assets_primary_variables': [
            (
                'after',
                'website/static/src/scss/primary_variables.scss',
                'streamline_ecommerce_theme/static/src/scss/primary_variables.scss',
            ),
        ],
        'web.assets_frontend': [
            'streamline_ecommerce_theme/static/src/scss/variables.scss',
            'streamline_ecommerce_theme/static/src/scss/header.scss',
            'streamline_ecommerce_theme/static/src/scss/homepage.scss',
            'streamline_ecommerce_theme/static/src/scss/contactus.scss',
        ],
    },
    'license': 'LGPL-3',
}
