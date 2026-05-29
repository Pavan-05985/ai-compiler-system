def design_system(intent):

    pages = []

    services = []

    roles = ["admin", "user"]

    features = intent["features"]

    # -----------------------------------
    # AUTH
    # -----------------------------------

    if "authentication" in features:

        pages.append("login")

        services.append(
            "auth_service"
        )

    # -----------------------------------
    # DASHBOARD
    # -----------------------------------

    if "dashboard" in features:

        pages.append(
            "dashboard"
        )

    # -----------------------------------
    # CONTACTS
    # -----------------------------------

    if "contacts" in features:

        pages.append(
            "contacts"
        )

        services.append(
            "contact_service"
        )

    # -----------------------------------
    # PAYMENTS
    # -----------------------------------

    if "payments" in features:

        pages.append(
            "billing"
        )

        services.append(
            "payment_service"
        )

    # -----------------------------------
    # ANALYTICS
    # -----------------------------------

    if "analytics" in features:

        pages.append(
            "analytics"
        )

    # -----------------------------------
    # PREMIUM SYSTEM
    # -----------------------------------

    premium_enabled = (
        "premium" in features
    )

    return {

        "app_name": f"{intent['app_type']} Platform",

        "app_type": intent["app_type"],

        "pages": pages,

        "roles": roles,

        "services": services,

        "premium_enabled": premium_enabled
    }