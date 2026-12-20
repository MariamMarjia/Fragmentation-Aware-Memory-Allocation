import csv
import os
import statistics
import matplotlib.pyplot as plt

INPUT_FILE = "results/results_v2.csv"
OUTPUT_DIR = "results"

os.makedirs(OUTPUT_DIR, exist_ok=True)


def main():

    with open(INPUT_FILE, "r", newline="") as file:
        data = list(csv.DictReader(file))

    algorithms = [
        "First Fit",
        "Best Fit",
        "Worst Fit",
        "FAAF",
        "FAAF-v2"
    ]

    metrics = [
        "Memory Utilization (%)",
        "External Fragmentation (%)",
        "Allocation Success Rate (%)",
        "Average Search Operations"
    ]

    summary = []

    print("=" * 75)
    print("ADVANCED PERFORMANCE ANALYSIS V2")
    print("=" * 75)

    for algorithm in algorithms:

        rows = [
            row for row in data
            if row["Algorithm"] == algorithm
        ]

        result = {"Algorithm": algorithm}

        print("\nAlgorithm:", algorithm)

        for metric in metrics:

            values = [
                float(row[metric])
                for row in rows
            ]

            average = round(
                statistics.mean(values), 2
            )

            result[metric] = average

            print(metric + ":", average)

        summary.append(result)

    with open(
        "results/average_summary_v2.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["Algorithm"] + metrics
        )

        writer.writeheader()
        writer.writerows(summary)

    print("\n" + "=" * 75)
    print("FAAF-V2 VS BEST FIT")
    print("=" * 75)

    best_fit = next(
        row for row in summary
        if row["Algorithm"] == "Best Fit"
    )

    faaf_v2 = next(
        row for row in summary
        if row["Algorithm"] == "FAAF-v2"
    )

    for metric in metrics:

        difference = round(
            faaf_v2[metric] - best_fit[metric],
            2
        )

        print(metric, "Difference:", difference)

    for metric in metrics:

        names = [
            row["Algorithm"]
            for row in summary
        ]

        values = [
            row[metric]
            for row in summary
        ]

        plt.figure(figsize=(10, 5))

        plt.bar(names, values)

        plt.title("Average " + metric)
        plt.xlabel("Allocation Algorithm")
        plt.ylabel(metric)

        plt.grid(axis="y", alpha=0.3)
        plt.tight_layout()

        filename = (
            "v2_"
            + metric.lower()
            .replace(" ", "_")
            .replace("(", "")
            .replace(")", "")
            + ".png"
        )

        plt.savefig(
            os.path.join(OUTPUT_DIR, filename),
            dpi=300
        )

        plt.close()

    print("\nAdvanced V2 analysis completed!")
    print("Summary and four graphs saved.")


if __name__ == "__main__":
    main()
