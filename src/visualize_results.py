import csv
import os
import matplotlib.pyplot as plt

os.makedirs("results", exist_ok=True)

with open("results/results.csv", "r") as file:
    data = list(csv.DictReader(file))

workloads = list(dict.fromkeys(
    row["Workload"] for row in data
))

algorithms = ["First Fit", "Best Fit", "Worst Fit", "FAAF"]

metrics = [
    ("Memory Utilization (%)", "Memory Utilization Comparison",
     "Utilization (%)", "utilization.png"),

    ("External Fragmentation (%)", "External Fragmentation Comparison",
     "Fragmentation (%)", "fragmentation.png"),

    ("Search Operations", "Search Operations Comparison",
     "Number of Searches", "search_operations.png")
]

for metric, title, ylabel, filename in metrics:

    plt.figure(figsize=(10, 6))

    for algorithm in algorithms:

        values = []

        for workload in workloads:

            matching = [
                row for row in data
                if row["Workload"] == workload
                and row["Algorithm"] == algorithm
            ]

            values.append(
                float(matching[0][metric])
                if matching else 0
            )

        plt.plot(
            workloads,
            values,
            marker="o",
            label=algorithm
        )

    plt.title(title)
    plt.xlabel("Workload")
    plt.ylabel(ylabel)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        os.path.join("results", filename),
        dpi=300
    )

    plt.close()

print("All comparison graphs generated successfully!")
print("Check the results folder.")