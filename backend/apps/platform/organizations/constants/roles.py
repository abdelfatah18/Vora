# D:\projects\Vora\backend\apps\platform\organizations\constants\roles.py

ROLE_CATALOG = [
    {
        "code": "owner",
        "name": "Owner",
        "description": (
            "Organization owner with full access "
            "to all business operations."
        ),
        "permissions": [
            # Organization
            "organization.view",
            "organization.update",
            "organization.manage_members",
            "organization.manage_roles",
            "organization.view_audit_logs",

            # Identity
            "identity.view_users",
            "identity.create_user",
            "identity.update_user",
            "identity.deactivate_user",

            # CRM
            "crm.view_customer",
            "crm.create_customer",
            "crm.update_customer",
            "crm.archive_customer",

            # Catalog
            "catalog.view_product",
            "catalog.create_product",
            "catalog.update_product",
            "catalog.archive_product",
            "catalog.manage_categories",
            "catalog.manage_units",
            "catalog.manage_taxes",

            # Inventory
            "inventory.view_stock",
            "inventory.view_movements",
            "inventory.create_adjustment",
            "inventory.approve_adjustment",
            "inventory.create_transfer",
            "inventory.approve_transfer",
            "inventory.receive_stock",
            "inventory.reserve_stock",

            # Sales
            "sales.view_quotation",
            "sales.create_quotation",
            "sales.update_quotation",
            "sales.submit_quotation",
            "sales.approve_quotation",
            "sales.cancel_quotation",
            "sales.view_order",
            "sales.create_order",
            "sales.update_order",
            "sales.confirm_order",
            "sales.cancel_order",
            "sales.view_delivery",
            "sales.create_delivery",
            "sales.confirm_delivery",
            "sales.cancel_delivery",

            # Purchasing
            "purchasing.view_supplier",
            "purchasing.create_supplier",
            "purchasing.update_supplier",
            "purchasing.archive_supplier",
            "purchasing.view_order",
            "purchasing.create_order",
            "purchasing.update_order",
            "purchasing.submit_order",
            "purchasing.approve_order",
            "purchasing.cancel_order",
            "purchasing.view_receipt",
            "purchasing.create_receipt",
            "purchasing.confirm_receipt",

            # Finance
            "finance.view_invoice",
            "finance.create_invoice",
            "finance.update_invoice",
            "finance.post_invoice",
            "finance.void_invoice",
            "finance.view_payment",
            "finance.create_payment",
            "finance.confirm_payment",
            "finance.void_payment",

            # Accounting
            "accounting.view_accounts",
            "accounting.manage_accounts",
            "accounting.view_journals",
            "accounting.create_journal",
            "accounting.post_journal",
            "accounting.void_journal",
            "accounting.view_reports",

            # Analytics
            "analytics.view_dashboard",
            "analytics.view_reports",
            "analytics.export_reports",

            # Platform
            "platform.import_data",
            "platform.export_data",
        ],
    },
    {
        "code": "admin",
        "name": "Admin",
        "description": (
            "Organization administrator responsible "
            "for system and operational management."
        ),
        "permissions": [
            "organization.view",
            "organization.update",
            "organization.manage_members",
            "organization.manage_roles",
            "organization.view_audit_logs",

            "identity.view_users",
            "identity.create_user",
            "identity.update_user",
            "identity.deactivate_user",

            "crm.view_customer",
            "crm.create_customer",
            "crm.update_customer",
            "crm.archive_customer",

            "catalog.view_product",
            "catalog.create_product",
            "catalog.update_product",
            "catalog.archive_product",
            "catalog.manage_categories",
            "catalog.manage_units",
            "catalog.manage_taxes",

            "inventory.view_stock",
            "inventory.view_movements",
            "inventory.create_adjustment",
            "inventory.approve_adjustment",
            "inventory.create_transfer",
            "inventory.approve_transfer",
            "inventory.receive_stock",
            "inventory.reserve_stock",

            "sales.view_quotation",
            "sales.create_quotation",
            "sales.update_quotation",
            "sales.submit_quotation",
            "sales.approve_quotation",
            "sales.cancel_quotation",
            "sales.view_order",
            "sales.create_order",
            "sales.update_order",
            "sales.confirm_order",
            "sales.cancel_order",
            "sales.view_delivery",
            "sales.create_delivery",
            "sales.confirm_delivery",
            "sales.cancel_delivery",

            "purchasing.view_supplier",
            "purchasing.create_supplier",
            "purchasing.update_supplier",
            "purchasing.archive_supplier",
            "purchasing.view_order",
            "purchasing.create_order",
            "purchasing.update_order",
            "purchasing.submit_order",
            "purchasing.approve_order",
            "purchasing.cancel_order",
            "purchasing.view_receipt",
            "purchasing.create_receipt",
            "purchasing.confirm_receipt",

            "analytics.view_dashboard",
            "analytics.view_reports",
            "analytics.export_reports",

            "platform.import_data",
            "platform.export_data",
        ],
    },
    {
        "code": "sales_manager",
        "name": "Sales Manager",
        "description": "Sales team manager.",
        "permissions": [
            "crm.view_customer",
            "crm.create_customer",
            "crm.update_customer",
            "crm.archive_customer",

            "sales.view_quotation",
            "sales.create_quotation",
            "sales.update_quotation",
            "sales.submit_quotation",
            "sales.approve_quotation",
            "sales.cancel_quotation",

            "sales.view_order",
            "sales.create_order",
            "sales.update_order",
            "sales.confirm_order",
            "sales.cancel_order",

            "sales.view_delivery",
            "sales.create_delivery",
            "sales.confirm_delivery",
            "sales.cancel_delivery",

            "analytics.view_dashboard",
            "analytics.view_reports",
        ],
    },
    {
        "code": "sales_employee",
        "name": "Sales Employee",
        "description": "Sales team employee.",
        "permissions": [
            "crm.view_customer",
            "crm.create_customer",
            "crm.update_customer",

            "sales.view_quotation",
            "sales.create_quotation",
            "sales.update_quotation",
            "sales.submit_quotation",

            "sales.view_order",
            "sales.create_order",
            "sales.update_order",

            "sales.view_delivery",

            "analytics.view_dashboard",
        ],
    },
    {
        "code": "accountant",
        "name": "Accountant",
        "description": "Accounting and finance employee.",
        "permissions": [
            "finance.view_invoice",
            "finance.create_invoice",
            "finance.update_invoice",
            "finance.post_invoice",
            "finance.view_payment",
            "finance.create_payment",
            "finance.confirm_payment",

            "accounting.view_accounts",
            "accounting.manage_accounts",
            "accounting.view_journals",
            "accounting.create_journal",
            "accounting.post_journal",
            "accounting.view_reports",

            "analytics.view_dashboard",
            "analytics.view_reports",
        ],
    },
    {
        "code": "warehouse_manager",
        "name": "Warehouse Manager",
        "description": "Warehouse team manager.",
        "permissions": [
            "inventory.view_stock",
            "inventory.view_movements",
            "inventory.create_adjustment",
            "inventory.approve_adjustment",
            "inventory.create_transfer",
            "inventory.approve_transfer",
            "inventory.receive_stock",
            "inventory.reserve_stock",

            "catalog.view_product",

            "analytics.view_dashboard",
            "analytics.view_reports",
        ],
    },
    {
        "code": "warehouse_employee",
        "name": "Warehouse Employee",
        "description": "Warehouse team employee.",
        "permissions": [
            "inventory.view_stock",
            "inventory.view_movements",
            "inventory.create_transfer",
            "inventory.receive_stock",
            "inventory.reserve_stock",

            "catalog.view_product",
        ],
    },
]