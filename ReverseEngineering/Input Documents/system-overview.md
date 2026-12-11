# System overview: Odoo Community 20.0

**Odoo** is an open-source suite of business apps, often called an ERP (Enterprise Resource Planning) system. The source code analysed in this workspace (`../Source code/`) is the free **Community edition, version 20.0**.

## What it does

Odoo is a set of web-based business apps that work either on their own or together as one integrated system. The main apps are:

- **Sales and customers:** CRM, sales, point of sale, eCommerce
- **Finance:** invoicing, accounting, payments
- **Operations:** inventory and warehouse, purchasing, manufacturing, project management
- **People:** employees, leave, expenses, attendance, recruitment
- **Marketing and web:** website builder, events, email and SMS marketing
- **Country rules:** local tax and accounting rules for many countries (the `l10n_*` modules), part of about 650 modules in total

The apps share one database, so data flows between them without re-entry. For example, a confirmed sales order can create a delivery in Inventory and then an invoice in Accounting.

## Who it is for

- **Businesses:** mainly small and mid-sized companies that want one integrated system instead of separate tools. A company installs only the apps it needs and adds more as it grows.
- **Staff who use it daily:** salespeople, accountants, warehouse staff, HR officers and managers. Each works in their own app, and security groups control what each role can see and do.
- **Administrators:** they configure the system, including users, access rights, workflows and scheduled jobs.
- **Developers and Odoo partners:** they customize it by writing modules that extend existing ones. Odoo is built so that a new module can change any app without editing that app's code.

**Community vs. Enterprise:** this source code is the free, open-source edition. Odoo also sells a paid Enterprise edition with extra apps and features; that code is not part of this repository.

## Why it suits reverse engineering for business analysis

Each module maps cleanly to a business area. In the code, an analyst can trace:

- the data entities (models and fields)
- the business rules and statuses (Python methods and constraints)
- the screens (XML views)
- the roles and permissions (each module's `security/` folder)

This gives material for requirements, entity diagrams, user stories and process flows.
