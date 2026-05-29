def generate_schema(design):

    app_type = design["app_type"]

    tables = ["users"]

    # -----------------------------
    # APP TYPE TABLES
    # -----------------------------

    if app_type == "CRM":

        tables.extend([
            "contacts",
            "leads"
        ])

    elif app_type == "Ecommerce":

        tables.extend([
            "products",
            "orders",
            "customers"
        ])

    # -----------------------------
    # FEATURE TABLES
    # -----------------------------

    if "billing" in design["pages"]:

        tables.append(
            "subscriptions"
        )

    if "analytics" in design["pages"]:

        tables.append(
            "analytics"
        )

    # -----------------------------
    # API ROUTES
    # -----------------------------

    apis = [
        {
            "path": "/api/login",
            "method": "POST"
        },
        {
            "path": "/api/users",
            "method": "GET"
        }
    ]

    if "contacts" in design["pages"]:

        apis.append({
            "path": "/api/contacts",
            "method": "GET"
        })

    if "billing" in design["pages"]:

        apis.append({
            "path": "/api/payments",
            "method": "POST"
        })

    # -----------------------------
    # FINAL SCHEMA
    # -----------------------------

    schema = {

        "app_name": design["app_name"],

        "pages": design["pages"],

        "database": {
            "tables": tables
        },

        "apis": apis,

        "auth": {
            "roles": design["roles"]
        }
    }

    return schema