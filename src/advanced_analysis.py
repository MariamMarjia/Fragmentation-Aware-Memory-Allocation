import csv
import os
import statistics
import matplotlib.pyplot as plt

INPUT_FILE = "results/results.csv"
OUTPUT_DIR = "results"

os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_results():
    with open(INPUT_FILE, "r", newline="") as file:
        return list(csv.DictReader(file))


def main():
    data = load_results()

    algorithms = ["First Fit", "Best Fit", "Worst Fit", "FAAF"]

    metrics = [
        "Memory Utilization (%)",
        "External Fragmentation (%)",
        "Allocation Success Rate (%)",
        "Average Search Operations"
    ]

    summary = []

    print("=" * 70)
    print("ADVANCED PERFORMANCE ANALYSIS")
    print("=" * 70)

    for algorithm in algorithms:
        rows = [
            row for row in data
            if row["Algorithm"] == algorithm
        ]

        result = {"Algorithm": algorithm}

        print("\nAlgorithm:", algorithm)

        for metric in metrics:
            values = [float(row[metric]) for row in rows]
            average = round(statistics.mean(values), 2)

            result[metric] = average
            print(metric + ":", average)

        summary.append(result)

    summary_file = os.path.join(
        OUTPUT_DIR, "average_summary.csv"
    )

    with open(summary_file, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["Algorithm"] + metrics
        )
        writer.writeheader()
        writer.writerows(summary)

    print("\n" + "=" * 70)
    print("FAAF VS BEST FIT")
    print("=" * 70)

    best_fit = next(
        row for row in summary
        if row["Algorithm"] == "Best Fit"
    )

    faaf = next(
        row for row in summary
        if row["Algorithm"] == "FAAF"
    )

    for metric in metrics:
        difference = round(
            faaf[metric] - best_fit[metric], 2
        )
        print(metric, "Difference:", difference)

    for metric in metrics:
        names = [row["Algorithm"] for row in summary]
        values = [row[metric] for row in summary]

        plt.figure(figsize=(9, 5))
        plt.bar(names, values)
        plt.title("Average " + metric)
        plt.xlabel("Allocation Algorithm")
        plt.ylabel(metric)
        plt.grid(axis="y", alpha=0.3)
        plt.tight_layout()

        filename = (
            metric.lower()
            .replace(" ", "_")
            .replace("(", "")
            .replace(")", "")
            + "_average.png"
        )

        plt.savefig(
            os.path.join(OUTPUT_DIR, filename),
            dpi=300
        )
        plt.close()

    print("\nAdvanced analysis completed!")
    print("Average summary saved.")
    print("Four comparison graphs generated.")


if __name__ == "__main__":
    main()
