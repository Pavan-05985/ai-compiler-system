import time

from stages.intent import extract_intent
from stages.design import design_system
from stages.schema import generate_schema
from stages.validators import validate_schema
from stages.repair import repair_schema

from runtime import generate_runtime_files

from evaluation import log_run


def run_pipeline(prompt):

    start_time = time.time()

    logs = []

    repair_attempts = 0

    # ---------------------------------
    # INTENT EXTRACTION
    # ---------------------------------

    logs.append("Intent Extraction")

    intent = extract_intent(prompt)

    # ---------------------------------
    # SYSTEM DESIGN
    # ---------------------------------

    logs.append("System Design")

    design = design_system(intent)

    # ---------------------------------
    # SCHEMA GENERATION
    # ---------------------------------

    logs.append("Schema Generation")

    schema = generate_schema(design)

    # ---------------------------------
    # VALIDATION ENGINE
    # ---------------------------------

    logs.append("Validation Engine")

    valid, errors = validate_schema(schema)

    # ---------------------------------
    # REPAIR ENGINE
    # ---------------------------------

    if not valid:

        repair_attempts += 1

        logs.append("Repair Engine")

        schema = repair_schema(
            schema,
            errors
        )

        valid, errors = validate_schema(
            schema
        )

    # ---------------------------------
    # RUNTIME EXECUTION
    # ---------------------------------

    logs.append("Runtime Generation")

    runtime_result = generate_runtime_files(
        schema
    )

    execution_status = runtime_result[
        "status"
    ]

    # ---------------------------------
    # METRICS
    # ---------------------------------

    latency = round(
        time.time() - start_time,
        2
    )

    success = (
        valid and
        execution_status == "success"
    )

    result = {
        "intent": intent,
        "design": design,
        "final_schema": schema,
        "validation_passed": valid,
        "execution_status": execution_status,
        "runtime": runtime_result,
        "errors": errors,
        "logs": logs,
        "metrics": {
            "latency_seconds": latency,
            "repair_attempts": repair_attempts,
            "success": success
        }
    }

    log_run(result)

    return result