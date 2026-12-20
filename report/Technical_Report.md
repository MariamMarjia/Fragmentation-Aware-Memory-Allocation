# Technical Project Report
## Fragmentation-Aware Adaptive Memory Allocation: An Optimization-Based Experimental Study

**Student Name:** Mariam Islam Marjia  
**Student ID:** 2131441042  

**Project domain:** Operating Systems  
**Implementation:** Python 3.14.10  
**Tools:** Visual Studio Code, Matplotlib, CSV  
**GitHub repository:** https://github.com/MariamMarjia/Fragmentation-Aware-Memory-Allocation

## 1. Introduction

Memory management is a core responsibility of an operating system. It allocates available memory to processes and attempts to use memory resources efficiently. The choice of allocation strategy affects memory utilization, allocation success, the distribution of free memory, and the amount of searching required to find a suitable block.

This project implements and experimentally compares First Fit, Best Fit, and Worst Fit. It also evaluates two adaptive approaches: Fragmentation-Aware Adaptive Fit (FAAF) and FAAF-v2. The study focuses on measured outcomes rather than assuming that a proposed strategy is better.

## 2. Problem Statement and Objectives

Traditional allocation strategies make different trade-offs. First Fit stops at the first suitable block, Best Fit searches for the smallest suitable block, and Worst Fit searches for the largest suitable block. Their relative performance depends on the workload.

The objectives are to:
- implement the three traditional allocation algorithms;
- design and evaluate FAAF and a hybrid FAAF-v2;
- generate six different memory-allocation workloads;
- measure memory utilization, allocation success, a free-block fragmentation indicator, and search operations; and
- compare the algorithms using CSV results and graphs.

## 3. Algorithms

### 3.1 First Fit
Scans free blocks in order and chooses the first block large enough for the request. It can perform fewer checks because it stops once a suitable block is found.

### 3.2 Best Fit
Scans the available blocks and chooses the smallest block that can satisfy the request. It may leave a smaller remainder in the selected block, but it generally checks all free blocks.

### 3.3 Worst Fit
Scans the available blocks and chooses the largest block that can satisfy the request. This strategy does not necessarily produce the best allocation outcome for every workload.

### 3.4 FAAF
For each suitable candidate, FAAF simulates the allocation, calculates the resulting fragmentation indicator, and chooses the candidate with the lowest indicator. Ties are resolved using the smaller remaining block. In the six tested workloads, FAAF produced the same results as Best Fit.

### 3.5 FAAF-v2
FAAF-v2 uses a threshold-based hybrid rule. If the current fragmentation indicator is at least 50%, it uses Best Fit; otherwise, it uses First Fit. The 50% threshold is an experimental choice and has not been proven optimal.

## 4. Experimental Methodology

The implementation was written in Python. Matplotlib was used to create charts and CSV files were used to store experiment results. Six workloads were used: Small Requests, Large Requests, Mixed Requests, Fragmentation Heavy, Memory Pressure, and Random Requests. The random workload used seed 42 for reproducibility.

Benchmark V2 compared five algorithms across six workloads, giving 30 algorithm-workload experiments.

### 4.1 Performance metrics

- **Memory utilization (%):** successfully allocated memory divided by total initial memory, multiplied by 100.
- **Allocation success rate (%):** successful requests divided by total requests, multiplied by 100.
- **Search operations:** number of free-block checks performed while processing requests.
- **Fragmentation indicator (%):** the project uses the following simplified measure of the remaining free-block distribution:

  `((Total Free Memory - Largest Free Block) / Total Free Memory) × 100`

  If no free memory remains, the indicator is set to zero. This is a project-specific indicator, not a complete measurement of all forms of external fragmentation.

## 5. Results and Analysis

The table reports the averages across the six workloads.

| Algorithm | Utilization | Fragmentation indicator | Success rate | Average search operations |
|---|---:|---:|---:|---:|
| First Fit | 63.86% | 61.64% | 88.29% | 3.19 |
| Best Fit | 69.81% | 57.52% | 89.68% | 5.67 |
| Worst Fit | 49.58% | 72.44% | 79.41% | 5.67 |
| FAAF | 69.81% | 57.52% | 89.68% | 5.67 |
| FAAF-v2 | 69.81% | 57.52% | 89.68% | 5.54 |

Best Fit achieved the highest average utilization and success rate among the traditional algorithms in these workloads. First Fit had the lowest average search cost. Worst Fit had the lowest average utilization and success rate in this experiment.

FAAF matched Best Fit on all reported average metrics. FAAF-v2 also matched Best Fit on utilization, fragmentation indicator, and success rate, while reducing average search operations from 5.67 to 5.54.

Across all six workloads, Best Fit performed 247 search operations and FAAF-v2 performed 243, a reduction of four checks (about 1.62%). This is a modest result, not evidence of a large or universal performance improvement. It should be interpreted only within the tested simulation and workloads.

## 6. Challenges Encountered

1. **Implementing consistent algorithms:** The allocation methods needed to return comparable metrics so their results could be evaluated fairly.
2. **Defining fragmentation:** A consistent measure was needed. The project therefore explicitly used a simplified free-block distribution indicator.
3. **Designing workloads:** Different request patterns were required to observe behaviour under small, large, mixed, and memory-pressure scenarios.
4. **Initial FAAF results:** FAAF produced the same results as Best Fit. This showed that the first proposed strategy did not demonstrate a distinct advantage in the tested cases.
5. **Developing FAAF-v2:** A threshold-based hybrid was introduced to use First Fit under lower measured fragmentation and Best Fit at or above the threshold.
6. **Result analysis:** CSV output and Matplotlib graphs were used to compare the five algorithms across the workloads.

## 7. Limitations and Future Work

The project is a simplified simulation, not a complete operating-system memory manager. It does not model process deallocation, dynamic coalescing, or the full lifecycle of memory regions. Only six workloads were tested, and the FAAF-v2 threshold was not tuned through a separate validation process. Search operations are counted as free-block checks; actual execution time and system-level overhead were not measured.

Future work could test more workloads and random seeds, tune the threshold using separate training and validation workloads, add deallocation and coalescing, and measure execution time in addition to search operations.

## 8. Conclusion

This project compared five memory allocation strategies across six workloads. In the tested scenarios, Best Fit provided the strongest average utilization and success rate among the traditional algorithms, while First Fit required the fewest average search operations. FAAF matched Best Fit. FAAF-v2 maintained the same average allocation metrics as Best Fit and reduced total search operations by four across the six workloads.

The results show a small search-cost reduction for FAAF-v2 in this experimental setup. More extensive evaluation is needed before claiming that the approach offers a consistent advantage for broader workloads.

## 9. Repository

**GitHub:** https://github.com/MariamMarjia/Fragmentation-Aware-Memory-Allocation
