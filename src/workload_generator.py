import random


def generate_workloads(seed=42):
    """
    Generate reproducible memory allocation workloads.
    """

    rng = random.Random(seed)

    workloads = {
        "Small Requests": {
            "blocks": [100, 200, 300, 400, 500],
            "requests": [50, 70, 80, 90, 100]
        },

        "Large Requests": {
            "blocks": [300, 600, 800, 400, 700],
            "requests": [550, 350, 250, 650, 200]
        },

        "Mixed Requests": {
            "blocks": [100, 500, 200, 300, 600],
            "requests": [212, 417, 112, 426, 95, 180]
        },

        "Fragmentation Heavy": {
            "blocks": [120, 250, 180, 400, 300, 500],
            "requests": [115, 175, 245, 125, 295, 390]
        },

        "Memory Pressure": {
            "blocks": [200, 250, 300, 350, 400],
            "requests": [180, 220, 280, 320, 380, 150, 200]
        },

        "Random Requests": {
            "blocks": [
                rng.randint(150, 700)
                for _ in range(8)
            ],
            "requests": [
                rng.randint(50, 450)
                for _ in range(12)
            ]
        }
    }

    return workloads


if __name__ == "__main__":

    workloads = generate_workloads()

    print("=" * 55)
    print("MEMORY WORKLOAD GENERATOR")
    print("=" * 55)

    for name, data in workloads.items():

        print(f"\nWorkload: {name}")
        print("Memory Blocks:", data["blocks"])
        print("Process Requests:", data["requests"])
        print("Total Memory:", sum(data["blocks"]))
        print("Total Requested:", sum(data["requests"]))

    print("\nTotal Workloads:", len(workloads))
    print("Random Seed: 42")
    print("Workload generation completed!")
