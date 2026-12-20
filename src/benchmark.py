import os
import csv

from memory_allocator import allocate_memory
from adaptive_allocator import adaptive_allocate
from workload_generator import generate_workloads


def run_benchmark():

    workloads = generate_workloads(seed=42)

    all_results = []

    for workload_name, data in workloads.items():

        print("\n" + "=" * 65)
        print("WORKLOAD:", workload_name)
        print("=" * 65)

        for algorithm in [
            "First Fit",
            "Best Fit",
            "Worst Fit",
            "FAAF"
        ]:

            if algorithm == "FAAF":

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

            all_results.append(result)

            print(f"\n{algorithm}")
            print("  Allocated Memory:",
                  result["Allocated Memory"])
            print("  Successful Allocations:", success)
            print("  Failed Allocations:",
                  result["Failed Allocations"])
            print("  Utilization:",
                  result["Memory Utilization (%)"], "%")
            print("  Fragmentation:",
                  result["External Fragmentation (%)"], "%")
            print("  Total Free Memory:",
                  result["Total Free Memory"])
            print("  Largest Free Block:",
                  result["Largest Free Block"])
            print("  Search Operations:",
                  result["Search Operations"])
            print("  Success Rate:",
                  result["Allocation Success Rate (%)"], "%")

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
        "Average Search Operations"
    ]

    with open(
        "results/results.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields,
            extrasaction="ignore"
        )

        writer.writeheader()
        writer.writerows(all_results)

    print("\n" + "=" * 65)
    print("ADVANCED BENCHMARK COMPLETED!")
    print("Total Workloads:", len(workloads))
    print("Total Experiments:", len(all_results))
    print("Saved: results/results.csv")
    print("=" * 65)


if __name__ == "__main__":
    run_benchmark()
