{
    'name': 'Sell Courses: No Cash on Delivery',
    'version': '1.0.0',
    'author': 'Streamline Store',
    'category': 'Website/eLearning',
    'summary': 'Hide cash on delivery when the cart holds a course',
    'description': """
Selling a course grants access when the sales order is confirmed. Cash on delivery
confirms the order as soon as the customer places it, so a cart holding a book (which
allows cash on delivery) and a course gave access to the course before anything was paid.

This module hides the cash on delivery providers when the order holds a course product:
the customer pays the course by another method (wire transfer), and access is granted
when the accountant confirms the order.
""",
    'depends': ['website_sale_slides'],
    'license': 'LGPL-3',
}
