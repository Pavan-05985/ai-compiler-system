import time

from pipeline import run_pipeline

from dataset import (
    NORMAL_PROMPTS,
    EDGE_CASE_PROMPTS
)


def run_benchmarks():

    prompts = (
        NORMAL_PROMPTS +
        EDGE_CASE_PROMPTS
    )

    results = []

    total_latency = 0

    success_count = 0

    for prompt in prompts:

        start = time.time()

        result = run_pipeline(prompt)

        latency = round(
            time.time() - start,
            2
        )

        total_latency += latency

        success = (
            result["validation_passed"]
            and
            result["execution_status"]
            == "success"
        )

        if success:

            success_count += 1

        results.append({
            "prompt": prompt,
            "success": success,
            "latency": latency,
            "errors": result["errors"]
        })

    total = len(results)

    avg_latency = round(
        total_latency / total,
        2
    )

    success_rate = round(
        (success_count / total) * 100,
        2
    )

    return {
        "total_tests": total,
        "success_rate": success_rate,
        "average_latency": avg_latency,
        "results": results
    }


if __name__ == "__main__":

    benchmark_results = run_benchmarks()

    print(benchmark_results)