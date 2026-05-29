def generate_schema(prompt: str):
    return {
        "app_name": "CRM Demo",
        "pages": [
            "login",
            "dashboard",
            "contacts"
        ],
        "tables": [
            "users",
            "contacts"
        ],
        "apis": [
            "/login",
            "/contacts"
        ],
        "roles": [
            "admin",
            "user"
        ]
    }