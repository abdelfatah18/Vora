"""
Default permission catalog for Vora.

Permission codes are stable identifiers used by:
- RBAC
- API permission checks
- application services
- AI tool authorization

Do not rename an existing permission code casually.
Changing a code can break authorization rules and integrations.
"""

PERMISSION_CATALOG = [
    # ============================================================
    # ORGANIZATION
    # ============================================================

    {
        "code": "organization.view",
        "name": "View Organization",
        "description": "Allows viewing organization information.",
        "module": "organization",
    },
    {
        "code": "organization.update",
        "name": "Update Organization",
        "description": "Allows updating organization information.",
        "module": "organization",
    },
    {
        "code": "organization.manage_members",
        "name": "Manage Organization Members",
        "description": "Allows inviting, activating, deactivating, and managing organization members.",
        "module": "organization",
    },
    {
        "code": "organization.manage_roles",
        "name": "Manage Organization Roles",
        "description": "Allows creating and managing organization roles and their permissions.",
        "module": "organization",
    },
    {
        "code": "organization.view_audit_logs",
        "name": "View Audit Logs",
        "description": "Allows viewing organization audit logs.",
        "module": "organization",
    },

    # ============================================================
    # IDENTITY
    # ============================================================

    {
        "code": "identity.view_users",
        "name": "View Users",
        "description": "Allows viewing users available to the organization.",
        "module": "identity",
    },
    {
        "code": "identity.create_user",
        "name": "Create User",
        "description": "Allows creating or inviting users.",
        "module": "identity",
    },
    {
        "code": "identity.update_user",
        "name": "Update User",
        "description": "Allows updating user information.",
        "module": "identity",
    },
    {
        "code": "identity.deactivate_user",
        "name": "Deactivate User",
        "description": "Allows deactivating a user.",
        "module": "identity",
    },

    # ============================================================
    # CRM
    # ============================================================

    {
        "code": "crm.view_customer",
        "name": "View Customers",
        "description": "Allows viewing customers.",
        "module": "crm",
    },
    {
        "code": "crm.create_customer",
        "name": "Create Customer",
        "description": "Allows creating customers.",
        "module": "crm",
    },
    {
        "code": "crm.update_customer",
        "name": "Update Customer",
        "description": "Allows updating customer information.",
        "module": "crm",
    },
    {
        "code": "crm.archive_customer",
        "name": "Archive Customer",
        "description": "Allows archiving customers.",
        "module": "crm",
    },

    # ============================================================
    # CATALOG
    # ============================================================

    {
        "code": "catalog.view_product",
        "name": "View Products",
        "description": "Allows viewing products.",
        "module": "catalog",
    },
    {
        "code": "catalog.create_product",
        "name": "Create Product",
        "description": "Allows creating products.",
        "module": "catalog",
    },
    {
        "code": "catalog.update_product",
        "name": "Update Product",
        "description": "Allows updating products.",
        "module": "catalog",
    },
    {
        "code": "catalog.archive_product",
        "name": "Archive Product",
        "description": "Allows archiving products.",
        "module": "catalog",
    },
    {
        "code": "catalog.manage_categories",
        "name": "Manage Categories",
        "description": "Allows managing product categories.",
        "module": "catalog",
    },
    {
        "code": "catalog.manage_units",
        "name": "Manage Units",
        "description": "Allows managing product units of measure.",
        "module": "catalog",
    },
    {
        "code": "catalog.manage_taxes",
        "name": "Manage Taxes",
        "description": "Allows managing product tax configurations.",
        "module": "catalog",
    },

    # ============================================================
    # INVENTORY
    # ============================================================

    {
        "code": "inventory.view_stock",
        "name": "View Stock",
        "description": "Allows viewing current stock quantities.",
        "module": "inventory",
    },
    {
        "code": "inventory.view_movements",
        "name": "View Stock Movements",
        "description": "Allows viewing inventory movement history.",
        "module": "inventory",
    },
    {
        "code": "inventory.create_adjustment",
        "name": "Create Stock Adjustment",
        "description": "Allows creating stock adjustment requests.",
        "module": "inventory",
    },
    {
        "code": "inventory.approve_adjustment",
        "name": "Approve Stock Adjustment",
        "description": "Allows approving stock adjustments.",
        "module": "inventory",
    },
    {
        "code": "inventory.create_transfer",
        "name": "Create Stock Transfer",
        "description": "Allows creating stock transfer requests.",
        "module": "inventory",
    },
    {
        "code": "inventory.approve_transfer",
        "name": "Approve Stock Transfer",
        "description": "Allows approving stock transfers.",
        "module": "inventory",
    },
    {
        "code": "inventory.receive_stock",
        "name": "Receive Stock",
        "description": "Allows receiving stock into inventory.",
        "module": "inventory",
    },
    {
        "code": "inventory.reserve_stock",
        "name": "Reserve Stock",
        "description": "Allows reserving stock for business transactions.",
        "module": "inventory",
    },

    # ============================================================
    # SALES
    # ============================================================

    {
        "code": "sales.view_quotation",
        "name": "View Quotations",
        "description": "Allows viewing sales quotations.",
        "module": "sales",
    },
    {
        "code": "sales.create_quotation",
        "name": "Create Quotation",
        "description": "Allows creating sales quotations.",
        "module": "sales",
    },
    {
        "code": "sales.update_quotation",
        "name": "Update Quotation",
        "description": "Allows updating sales quotations.",
        "module": "sales",
    },
    {
        "code": "sales.submit_quotation",
        "name": "Submit Quotation",
        "description": "Allows submitting quotations for approval or customer processing.",
        "module": "sales",
    },
    {
        "code": "sales.approve_quotation",
        "name": "Approve Quotation",
        "description": "Allows approving sales quotations.",
        "module": "sales",
    },
    {
        "code": "sales.cancel_quotation",
        "name": "Cancel Quotation",
        "description": "Allows cancelling sales quotations.",
        "module": "sales",
    },
    {
        "code": "sales.view_order",
        "name": "View Sales Orders",
        "description": "Allows viewing sales orders.",
        "module": "sales",
    },
    {
        "code": "sales.create_order",
        "name": "Create Sales Order",
        "description": "Allows creating sales orders.",
        "module": "sales",
    },
    {
        "code": "sales.update_order",
        "name": "Update Sales Order",
        "description": "Allows updating sales orders.",
        "module": "sales",
    },
    {
        "code": "sales.confirm_order",
        "name": "Confirm Sales Order",
        "description": "Allows confirming sales orders.",
        "module": "sales",
    },
    {
        "code": "sales.cancel_order",
        "name": "Cancel Sales Order",
        "description": "Allows cancelling sales orders.",
        "module": "sales",
    },
    {
        "code": "sales.view_delivery",
        "name": "View Deliveries",
        "description": "Allows viewing sales deliveries.",
        "module": "sales",
    },
    {
        "code": "sales.create_delivery",
        "name": "Create Delivery",
        "description": "Allows creating sales deliveries.",
        "module": "sales",
    },
    {
        "code": "sales.confirm_delivery",
        "name": "Confirm Delivery",
        "description": "Allows confirming sales deliveries.",
        "module": "sales",
    },
    {
        "code": "sales.cancel_delivery",
        "name": "Cancel Delivery",
        "description": "Allows cancelling sales deliveries.",
        "module": "sales",
    },

    # ============================================================
    # PURCHASING
    # ============================================================

    {
        "code": "purchasing.view_supplier",
        "name": "View Suppliers",
        "description": "Allows viewing suppliers.",
        "module": "purchasing",
    },
    {
        "code": "purchasing.create_supplier",
        "name": "Create Supplier",
        "description": "Allows creating suppliers.",
        "module": "purchasing",
    },
    {
        "code": "purchasing.update_supplier",
        "name": "Update Supplier",
        "description": "Allows updating supplier information.",
        "module": "purchasing",
    },
    {
        "code": "purchasing.archive_supplier",
        "name": "Archive Supplier",
        "description": "Allows archiving suppliers.",
        "module": "purchasing",
    },
    {
        "code": "purchasing.view_order",
        "name": "View Purchase Orders",
        "description": "Allows viewing purchase orders.",
        "module": "purchasing",
    },
    {
        "code": "purchasing.create_order",
        "name": "Create Purchase Order",
        "description": "Allows creating purchase orders.",
        "module": "purchasing",
    },
    {
        "code": "purchasing.update_order",
        "name": "Update Purchase Order",
        "description": "Allows updating purchase orders.",
        "module": "purchasing",
    },
    {
        "code": "purchasing.submit_order",
        "name": "Submit Purchase Order",
        "description": "Allows submitting purchase orders.",
        "module": "purchasing",
    },
    {
        "code": "purchasing.approve_order",
        "name": "Approve Purchase Order",
        "description": "Allows approving purchase orders.",
        "module": "purchasing",
    },
    {
        "code": "purchasing.cancel_order",
        "name": "Cancel Purchase Order",
        "description": "Allows cancelling purchase orders.",
        "module": "purchasing",
    },
    {
        "code": "purchasing.view_receipt",
        "name": "View Goods Receipts",
        "description": "Allows viewing goods receipts.",
        "module": "purchasing",
    },
    {
        "code": "purchasing.create_receipt",
        "name": "Create Goods Receipt",
        "description": "Allows creating goods receipts.",
        "module": "purchasing",
    },
    {
        "code": "purchasing.confirm_receipt",
        "name": "Confirm Goods Receipt",
        "description": "Allows confirming goods receipts.",
        "module": "purchasing",
    },

    # ============================================================
    # FINANCE
    # ============================================================

    {
        "code": "finance.view_invoice",
        "name": "View Invoices",
        "description": "Allows viewing invoices.",
        "module": "finance",
    },
    {
        "code": "finance.create_invoice",
        "name": "Create Invoice",
        "description": "Allows creating invoices.",
        "module": "finance",
    },
    {
        "code": "finance.update_invoice",
        "name": "Update Invoice",
        "description": "Allows updating invoices before posting.",
        "module": "finance",
    },
    {
        "code": "finance.post_invoice",
        "name": "Post Invoice",
        "description": "Allows posting invoices.",
        "module": "finance",
    },
    {
        "code": "finance.void_invoice",
        "name": "Void Invoice",
        "description": "Allows voiding invoices according to financial controls.",
        "module": "finance",
    },
    {
        "code": "finance.view_payment",
        "name": "View Payments",
        "description": "Allows viewing payments.",
        "module": "finance",
    },
    {
        "code": "finance.create_payment",
        "name": "Create Payment",
        "description": "Allows creating payments.",
        "module": "finance",
    },
    {
        "code": "finance.confirm_payment",
        "name": "Confirm Payment",
        "description": "Allows confirming payments.",
        "module": "finance",
    },
    {
        "code": "finance.void_payment",
        "name": "Void Payment",
        "description": "Allows voiding payments according to financial controls.",
        "module": "finance",
    },

    # ============================================================
    # ACCOUNTING
    # ============================================================

    {
        "code": "accounting.view_accounts",
        "name": "View Accounts",
        "description": "Allows viewing the chart of accounts.",
        "module": "accounting",
    },
    {
        "code": "accounting.manage_accounts",
        "name": "Manage Accounts",
        "description": "Allows managing the chart of accounts.",
        "module": "accounting",
    },
    {
        "code": "accounting.view_journals",
        "name": "View Journal Entries",
        "description": "Allows viewing accounting journal entries.",
        "module": "accounting",
    },
    {
        "code": "accounting.create_journal",
        "name": "Create Journal Entry",
        "description": "Allows creating accounting journal entries.",
        "module": "accounting",
    },
    {
        "code": "accounting.post_journal",
        "name": "Post Journal Entry",
        "description": "Allows posting accounting journal entries.",
        "module": "accounting",
    },
    {
        "code": "accounting.void_journal",
        "name": "Void Journal Entry",
        "description": "Allows voiding journal entries through controlled reversal procedures.",
        "module": "accounting",
    },
    {
        "code": "accounting.view_reports",
        "name": "View Accounting Reports",
        "description": "Allows viewing accounting reports.",
        "module": "accounting",
    },

    # ============================================================
    # ANALYTICS
    # ============================================================

    {
        "code": "analytics.view_dashboard",
        "name": "View Dashboard",
        "description": "Allows viewing business dashboards.",
        "module": "analytics",
    },
    {
        "code": "analytics.view_reports",
        "name": "View Reports",
        "description": "Allows viewing business reports.",
        "module": "analytics",
    },
    {
        "code": "analytics.export_reports",
        "name": "Export Reports",
        "description": "Allows exporting business reports.",
        "module": "analytics",
    },

    # ============================================================
    # PLATFORM
    # ============================================================

    {
        "code": "platform.import_data",
        "name": "Import Data",
        "description": "Allows importing supported business data.",
        "module": "platform",
    },
    {
        "code": "platform.export_data",
        "name": "Export Data",
        "description": "Allows exporting supported business data.",
        "module": "platform",
    },
]