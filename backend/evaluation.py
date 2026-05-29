RUN_HISTORY = []


def log_run(data):

    RUN_HISTORY.append({
        "success": data["metrics"]["success"],
        "latency": data["metrics"]["latency_seconds"],
        "repair_attempts": data["metrics"]["repair_attempts"]
    })


def get_metrics():

    total = len(RUN_HISTORY)

    if total == 0:

        return {
            "total_requests": 0,
            "success_rate": 0,
            "average_latency": 0
        }

    success_count = len([
        r for r in RUN_HISTORY
        if r["success"]
    ])

    avg_latency = round(
        sum(r["latency"] for r in RUN_HISTORY)
        / total,
        2
    )

    return {
        "total_requests": total,
        "success_rate": round(
            (success_count / total) * 100,
            2
        ),
        "average_latency": avg_latency
    }