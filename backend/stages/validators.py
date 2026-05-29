def validate_schema(schema):

    errors = []

    # -----------------------------------
    # REQUIRED FIELDS
    # -----------------------------------

    required_fields = [
        "app_name",
        "pages",
        "database",
        "apis",
        "auth"
    ]

    for field in required_fields:

        if field not in schema:

            errors.append(
                f"Missing field: {field}"
            )

    # -----------------------------------
    # DATABASE VALIDATION
    # -----------------------------------

    if "database" in schema:

        if "tables" not in schema["database"]:

            errors.append(
                "Database tables missing"
            )

    # -----------------------------------
    # AUTH VALIDATION
    # -----------------------------------

    if "auth" in schema:

        if "roles" not in schema["auth"]:

            errors.append(
                "Roles missing"
            )

    # -----------------------------------
    # CROSS-LAYER VALIDATION
    # -----------------------------------

    pages = schema.get("pages", [])

    apis = schema.get("apis", [])

    database = schema.get(
        "database",
        {}
    )

    tables = database.get(
        "tables",
        []
    )

    api_paths = [
        api["path"]
        for api in apis
    ]

    # CONTACTS CONSISTENCY

    if "contacts" in pages:

        if "contacts" not in tables:

            errors.append(
                "Contacts page exists but contacts table missing"
            )

        if "/api/contacts" not in api_paths:

            errors.append(
                "Contacts API missing"
            )

    # PAYMENTS CONSISTENCY

    if "billing" in pages:

        if "subscriptions" not in tables:

            errors.append(
                "Subscriptions table missing"
            )

        if "/api/payments" not in api_paths:

            errors.append(
                "Payments API missing"
            )

    return (
        len(errors) == 0,
        errors
    )