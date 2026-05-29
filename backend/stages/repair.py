def repair_schema(schema, errors):

    # -----------------------------------
    # REQUIRED FIELDS
    # -----------------------------------

    if "app_name" not in schema:

        schema["app_name"] = (
            "Generated Application"
        )

    if "pages" not in schema:

        schema["pages"] = [
            "dashboard"
        ]

    if "database" not in schema:

        schema["database"] = {
            "tables": ["users"]
        }

    if "apis" not in schema:

        schema["apis"] = []

    if "auth" not in schema:

        schema["auth"] = {
            "roles": [
                "admin",
                "user"
            ]
        }

    # -----------------------------------
    # CROSS-LAYER REPAIR
    # -----------------------------------

    pages = schema["pages"]

    tables = schema[
        "database"
    ]["tables"]

    apis = schema["apis"]

    api_paths = [
        api["path"]
        for api in apis
    ]

    # CONTACTS REPAIR

    if "contacts" in pages:

        if "contacts" not in tables:

            tables.append(
                "contacts"
            )

        if "/api/contacts" not in api_paths:

            apis.append({
                "path": "/api/contacts",
                "method": "GET"
            })

    # PAYMENTS REPAIR

    if "billing" in pages:

        if "subscriptions" not in tables:

            tables.append(
                "subscriptions"
            )

        if "/api/payments" not in api_paths:

            apis.append({
                "path": "/api/payments",
                "method": "POST"
            })

    return schema