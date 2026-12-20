import csv
import os

from memory_allocator import allocate_memory
from adaptive_allocator import adaptive_allocate
from adaptive_allocator_v2 import adaptive_allocate_v2
from workload_generator import generate_workloads


def run_benchmark():

    workloads = generate_workloads(seed=42)

    algorithms = [
        "First Fit",
        "Best Fit",
        "Worst Fit",
        "FAAF",
        "FAAF-v2"
    ]

    all_results = []

    print("=" * 85)
    print("BENCHMARK V2: FIVE ALLOCATION ALGORITHMS")
    print("=" * 85)

    for workload_name, data in workloads.items():

        print("\nWORKLOAD:", workload_name)
        print("-" * 85)

        for algorithm in algorithms:

            if algorithm == "FAAF-v2":
                result = adaptive_allocate_v2(
                    data["blocks"],
                    data["requests"]
                )

            elif algorithm == "FAAF":
                result = adaptive_allocate(
                    data["blocks"],
                    data["requests"]
                )

            else:
                result = allocate_memory(
                    data["blocks"],
                    data["requests"],
                    algorithm
                )

            total_requests = len(data["requests"])

            success = result["Successful Allocations"]

            result["Workload"] = workload_name

            result["Allocation Success Rate (%)"] = round(
                success / total_requests * 100, 2
            )

            result["Average Search Operations"] = round(
                result["Search Operations"] / total_requests, 2
            )

            result["Best Fit Decisions"] = result.get(
                "Best Fit Decisions", 0
            )

            result["First Fit Decisions"] = result.get(
                "First Fit Decisions", 0
            )

            all_results.append(result)

            print(
                f"{algorithm:10} | "
                f"Utilization: {result['Memory Utilization (%)']:6.2f}% | "
                f"Fragmentation: "
                f"{result['External Fragmentation (%)']:6.2f}% | "
                f"Success: "
                f"{result['Allocation Success Rate (%)']:6.2f}% | "
                f"Search: {result['Search Operations']}"
            )

    os.makedirs("results", exist_ok=True)

    fields = [
        "Workload",
        "Algorithm",
        "Allocated Memory",
        "Successful Allocations",
        "Failed Allocations",
        "External Fragmentation (%)",
        "Memory Utilization (%)",
        "Search Operations",
        "Total Free Memory",
        "Largest Free Block",
        "Allocation Success Rate (%)",
        "Average Search Operations",
        "Best Fit Decisions",
        "First Fit Decisions"
    ]

    output_file = "results/results_v2.csv"

    with open(output_file, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields,
            extrasaction="ignore"
        )

        writer.writeheader()
        writer.writerows(all_results)

    print("\n" + "=" * 85)
    print("BENCHMARK V2 COMPLETED")
    print("=" * 85)

    print("Total workloads:", len(workloads))
    print("Algorithms:", len(algorithms))
    print("Total experiments:", len(all_results))
    print("Results saved:", output_file)


if __name__ == "__main__":
    run_benchmark()
