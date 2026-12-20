import copy


FRAGMENTATION_THRESHOLD = 50.0


def calculate_fragmentation(blocks):
    total_free = sum(blocks)

    if total_free == 0:
        return 0.0

    largest_block = max(blocks, default=0)

    return ((total_free - largest_block) / total_free) * 100


def adaptive_allocate_v2(blocks, requests):
    free_blocks = copy.deepcopy(blocks)

    allocated = 0
    failed = 0
    search_operations = 0

    best_fit_decisions = 0
    first_fit_decisions = 0

    for request in requests:

        current_fragmentation = calculate_fragmentation(
            free_blocks
        )

        if current_fragmentation >= FRAGMENTATION_THRESHOLD:
            algorithm = "Best Fit"
            best_fit_decisions += 1
        else:
            algorithm = "First Fit"
            first_fit_decisions += 1

        selected_index = -1

        if algorithm == "First Fit":

            for i, block in enumerate(free_blocks):
                search_operations += 1

                if block >= request:
                    selected_index = i
                    break

        else:

            best_size = float("inf")

            for i, block in enumerate(free_blocks):
                search_operations += 1

                if block >= request and block < best_size:
                    best_size = block
                    selected_index = i

        if selected_index != -1:

            free_blocks[selected_index] -= request
            allocated += request

            if free_blocks[selected_index] == 0:
                free_blocks.pop(selected_index)

        else:
            failed += 1

    total_memory = sum(blocks)
    total_free = sum(free_blocks)

    utilization = (
        allocated / total_memory * 100
        if total_memory else 0
    )

    return {
        "Algorithm": "FAAF-v2",
        "Allocated Memory": allocated,
        "Successful Allocations": len(requests) - failed,
        "Failed Allocations": failed,
        "External Fragmentation (%)": round(
            calculate_fragmentation(free_blocks), 2
        ),
        "Memory Utilization (%)": round(utilization, 2),
        "Search Operations": search_operations,
        "Total Free Memory": total_free,
        "Largest Free Block": max(free_blocks, default=0),
        "Best Fit Decisions": best_fit_decisions,
        "First Fit Decisions": first_fit_decisions
    }


if __name__ == "__main__":

    blocks = [100, 500, 200, 300, 600]
    requests = [212, 417, 112, 426, 95, 180]

    result = adaptive_allocate_v2(blocks, requests)

    for key, value in result.items():
        print(f"{key}: {value}")
