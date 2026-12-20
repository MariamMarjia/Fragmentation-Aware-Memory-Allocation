import copy


def calculate_fragmentation(blocks):

    total_free = sum(blocks)

    if total_free == 0:
        return 0.0

    largest_block = max(blocks, default=0)

    return (
        (total_free - largest_block) / total_free
    ) * 100


def adaptive_allocate(blocks, requests):

    free_blocks = copy.deepcopy(blocks)

    allocated = 0
    failed = 0
    search_operations = 0

    for request in requests:

        candidates = []

        for i, block in enumerate(free_blocks):

            search_operations += 1

            if block >= request:

                simulated = free_blocks.copy()

                remaining = simulated[i] - request

                if remaining == 0:
                    simulated.pop(i)
                else:
                    simulated[i] = remaining

                fragmentation = calculate_fragmentation(
                    simulated
                )

                candidates.append(
                    (fragmentation, remaining, i)
                )

        if candidates:

            best_candidate = min(candidates)

            selected_index = best_candidate[2]

            free_blocks[selected_index] -= request

            allocated += request

            if free_blocks[selected_index] == 0:
                free_blocks.pop(selected_index)

        else:
            failed += 1

    total_memory = sum(blocks)
    total_free = sum(free_blocks)

    utilization = (
        allocated / total_memory
    ) * 100 if total_memory else 0

    return {
        "Algorithm": "FAAF",
        "Allocated Memory": allocated,
        "Successful Allocations": len(requests) - failed,
        "Failed Allocations": failed,
        "External Fragmentation (%)": round(
            calculate_fragmentation(free_blocks), 2
        ),
        "Memory Utilization (%)": round(utilization, 2),
        "Search Operations": search_operations,
        "Total Free Memory": total_free,
        "Largest Free Block": max(free_blocks, default=0)
    }


if __name__ == "__main__":

    blocks = [100, 500, 200, 300, 600]
    requests = [212, 417, 112, 426, 95, 180]

    print(adaptive_allocate(blocks, requests))