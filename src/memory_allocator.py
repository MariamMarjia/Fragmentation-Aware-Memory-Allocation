import copy


def calculate_fragmentation(blocks):
    total_free = sum(blocks)

    if total_free == 0:
        return 0.0

    largest_block = max(blocks, default=0)

    return ((total_free - largest_block) / total_free) * 100


def allocate_memory(blocks, requests, algorithm):

    free_blocks = copy.deepcopy(blocks)

    allocated = 0
    failed = 0
    search_operations = 0

    for request in requests:

        selected_index = -1

        if algorithm == "First Fit":

            for i, block in enumerate(free_blocks):

                search_operations += 1

                if block >= request:
                    selected_index = i
                    break

        elif algorithm == "Best Fit":

            best_size = float("inf")

            for i, block in enumerate(free_blocks):

                search_operations += 1

                if block >= request and block < best_size:
                    best_size = block
                    selected_index = i

        elif algorithm == "Worst Fit":

            worst_size = -1

            for i, block in enumerate(free_blocks):

                search_operations += 1

                if block >= request and block > worst_size:
                    worst_size = block
                    selected_index = i

        else:
            raise ValueError("Unknown algorithm")

        if selected_index != -1:

            free_blocks[selected_index] -= request
            allocated += request

            if free_blocks[selected_index] == 0:
                free_blocks.pop(selected_index)

        else:
            failed += 1

    total_memory = sum(blocks)
    total_free = sum(free_blocks)

    fragmentation = calculate_fragmentation(free_blocks)

    utilization = (
        allocated / total_memory
    ) * 100 if total_memory else 0

    return {
        "Algorithm": algorithm,
        "Allocated Memory": allocated,
        "Successful Allocations": len(requests) - failed,
        "Failed Allocations": failed,
        "External Fragmentation (%)": round(fragmentation, 2),
        "Memory Utilization (%)": round(utilization, 2),
        "Search Operations": search_operations,
        "Total Free Memory": total_free,
        "Largest Free Block": max(free_blocks, default=0)
    }


if __name__ == "__main__":

    blocks = [100, 500, 200, 300, 600]
    requests = [212, 417, 112, 426, 95, 180]

    for algorithm in ["First Fit", "Best Fit", "Worst Fit"]:

        print(
            allocate_memory(blocks, requests, algorithm)
        )
