def extract_intent(prompt):

    prompt_lower = prompt.lower()

    features = []

    # -----------------------------------
    # FEATURE DETECTION
    # -----------------------------------

    if "login" in prompt_lower:
        features.append("authentication")

    if "dashboard" in prompt_lower:
        features.append("dashboard")

    if "contact" in prompt_lower:
        features.append("contacts")

    if "payment" in prompt_lower:
        features.append("payments")

    if "premium" in prompt_lower:
        features.append("premium")

    if "analytics" in prompt_lower:
        features.append("analytics")

    if "role" in prompt_lower:
        features.append("roles")

    # -----------------------------------
    # APP TYPE DETECTION
    # -----------------------------------

    if "crm" in prompt_lower:

        app_type = "CRM"

    elif "ecommerce" in prompt_lower:

        app_type = "Ecommerce"

    elif "school" in prompt_lower:

        app_type = "School Management"

    else:

        app_type = "Web Application"

    # -----------------------------------
    # CLARIFICATION SYSTEM
    # -----------------------------------

    clarification_needed = False

    clarification_questions = []

    if len(features) == 0:

        clarification_needed = True

        clarification_questions.append(
            "What features do you want?"
        )

    if "authentication" not in features:

        clarification_questions.append(
            "Do users need login/signup?"
        )

    return {
        "raw_prompt": prompt,
        "app_type": app_type,
        "features": features,
        "clarification_needed": clarification_needed,
        "clarification_questions": clarification_questions
    }