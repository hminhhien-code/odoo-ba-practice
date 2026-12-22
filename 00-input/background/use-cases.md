# Use cases: Odoo Community 20.0

This catalog lists the main use cases of the 34 installable apps in `../Source code/`, grouped by business area. The apps were identified from each module's `__manifest__.py`. The use cases are at catalog level, based on what each app is known to do in Odoo; they have not yet been traced to the code one by one.

Smaller features, such as loyalty programs, timesheets, and the many supporting and country-specific modules, are included only where they are part of the main flows. Enterprise-only apps (such as full Accounting, Helpdesk and Studio) are not part of this source code and are not listed.

See also: [system-overview.md](system-overview.md).

## Administration (applies to all apps)

| App | Use case | Actors |
| --- | --- | --- |
| Base | Log in, including two-factor authentication, passkeys, Google sign-in (OAuth) or a company directory (LDAP) | All users |
| Base | Manage users, security groups and access rights | Administrator |
| Base | Manage several companies and switch between them | Administrator |
| Base | Install or remove apps, and configure each app's settings | Administrator |
| Base | Import and export data | Administrator, Power user |
| Base | Set up automation rules and scheduled actions | Administrator |
| Data Recycle | Clean up duplicate or stale records | Administrator |

## Sales

| App | Use case | Actors |
| --- | --- | --- |
| CRM | Capture leads manually, from email, from website forms or from live chat | Salesperson |
| CRM | Qualify a lead and convert it into an opportunity | Salesperson |
| CRM | Assign opportunities to sales teams and salespeople | Sales manager |
| CRM | Move opportunities through pipeline stages and plan follow-up activities | Salesperson |
| CRM | Mark an opportunity won or lost, and forecast expected revenue | Salesperson, Sales manager |
| Sales | Create a quotation, from a template or from scratch, and send it | Salesperson |
| Sales | Sign and pay a quotation online through the customer portal | Customer |
| Sales | Confirm a quotation as a sales order | Salesperson |
| Sales | Invoice an order, either on ordered or on delivered quantities | Salesperson |
| Sales | Manage price lists and discounts | Sales manager |
| Point of Sale | Open and close a session, with cash control | Cashier, Shop manager |
| Point of Sale | Record sales, take payments and handle refunds | Cashier |
| Restaurant | Manage floor plans and tables, send orders to the kitchen, and split bills | Waiter |
| eCommerce | Browse the product catalog, add products to a cart, check out and pay online | Website visitor, Customer |
| eCommerce | Track orders on the customer portal | Customer |
| Contacts | Manage customer and vendor records | All users |

## Finance

| App | Use case | Actors |
| --- | --- | --- |
| Invoicing | Create, post and send customer invoices, credit notes and debit notes | Accountant, Billing clerk |
| Invoicing | Record vendor bills | Accountant |
| Invoicing | Register payments, including online payments and printed checks | Accountant |
| Invoicing | Configure taxes, fiscal positions and payment terms | Accountant |
| Invoicing | Send and receive electronic invoices (e-invoicing, including the Peppol network) | Accountant |

## Supply chain

| App | Use case | Actors |
| --- | --- | --- |
| Purchase | Create a request for quotation, send it to a vendor and confirm it as a purchase order | Purchaser |
| Purchase | Check vendor bills against what was ordered and what was received | Purchaser, Accountant |
| Purchase | Manage vendor prices | Purchaser |
| Inventory | Receive goods, deliver goods and move stock between locations | Warehouse worker |
| Inventory | Manage several warehouses, storage locations and routes (such as dropshipping and make-to-order) | Inventory manager |
| Inventory | Track products by lot or serial number | Warehouse worker |
| Inventory | Replenish stock automatically with reordering rules | Inventory manager |
| Inventory | Count stock and adjust quantities, scrap damaged goods, and process returns | Warehouse worker, Inventory manager |
| Manufacturing | Define bills of materials and work centers | Production planner |
| Manufacturing | Create manufacturing orders, consume components and record finished products | Production planner, Operator |
| Manufacturing | Carry out work orders, and unbuild or scrap products | Operator |
| Repairs | Create repair orders, add the parts used, and invoice the repair | Technician |
| Maintenance | Register equipment | Maintenance team |
| Maintenance | Submit and handle corrective and preventive maintenance requests | Employee, Maintenance team |

## Services and productivity

| App | Use case | Actors |
| --- | --- | --- |
| Project | Create projects and tasks, then assign and track them through stages | Project manager, Team member |
| Project | Manage sub-tasks, deadlines and dependencies | Project manager, Team member |
| Project | Share a project with a customer on the portal and collect ratings | Project manager, Customer |
| To-Do | Keep a personal to-do list | All users |
| Discuss | Chat in channels and send direct messages | All users |
| Discuss | Follow records and see their message history and activities | All users |
| Calendar | Schedule meetings and sync them with Google or Outlook calendars | All users |

## Human resources

| App | Use case | Actors |
| --- | --- | --- |
| Employees | Keep the employee directory, departments and org chart | HR officer |
| Skills | Record employees' skills and certifications | HR officer, Manager |
| Time Off | Request leave | Employee |
| Time Off | Approve or refuse leave requests | Manager |
| Time Off | Manage leave allocations and accruals | HR officer |
| Attendances | Check in and out, including at a kiosk, and track overtime | Employee |
| Expenses | Submit expenses with receipts | Employee |
| Expenses | Approve and reimburse expenses | Manager, Accountant |
| Recruitment | Publish job positions and receive applications online | Recruiter, Applicant |
| Recruitment | Move applicants through stages and schedule interviews | Recruiter |
| Recruitment | Hire or refuse an applicant | Recruiter |
| Fleet | Manage vehicles, their contracts, odometer readings and services | Fleet manager |
| Lunch | Order lunch from vendors | Employee |
| Lunch | Manage vendors and each employee's lunch balance | Lunch manager |

## Marketing and website

| App | Use case | Actors |
| --- | --- | --- |
| Email Marketing | Manage mailing lists, design and send email campaigns, and track results | Marketer |
| SMS Marketing | Send SMS campaigns and track results | Marketer |
| Events | Create events and sell tickets or take registrations online | Event organizer, Attendee |
| Events | Check in attendees and sell exhibition booths | Event organizer |
| Surveys | Create surveys and quizzes, and collect answers | Marketer, Respondent |
| Surveys | Analyse results and issue certifications | Marketer |
| Marketing Card | Create promotional cards that people can share on social media | Marketer |
| Website | Build and publish web pages with a visual editor | Website editor |
| eLearning | Publish courses | Instructor |
| eLearning | Enroll in courses, take quizzes and earn certifications | Learner |
| Live Chat | Chat with website visitors, including through a chatbot | Operator, Visitor |
