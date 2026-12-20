# Fragmentation-Aware Adaptive Memory Allocation

## Project Overview

This project presents an experimental study of memory allocation strategies in Operating Systems. It compares traditional memory allocation algorithms and evaluates a proposed adaptive approach.

## Objectives

- Study traditional memory allocation algorithms.
- Implement First Fit, Best Fit, and Worst Fit.
- Develop Fragmentation-Aware Adaptive Fit (FAAF).
- Develop an improved hybrid version (FAAF-v2).
- Compare algorithms using multiple workloads.
- Analyze performance through metrics and graphs.

## Implemented Algorithms

### 1. First Fit
Selects the first available memory block that can satisfy the request.

### 2. Best Fit
Selects the smallest available block that can satisfy the request.

### 3. Worst Fit
Selects the largest available block that can satisfy the request.

### 4. FAAF
Evaluates candidate allocations based on estimated post-allocation fragmentation.

### 5. FAAF-v2
Uses a hybrid strategy:
- Best Fit when fragmentation is at least 50%.
- First Fit when fragmentation is below 50%.

## Experimental Setup

Six workloads were used:

1. Small Requests
2. Large Requests
3. Mixed Requests
4. Fragmentation Heavy
5. Memory Pressure
6. Random Requests

The random workload uses seed 42 for reproducibility.

A total of 30 experiments were performed using five algorithms across six workloads.

## Performance Metrics

- Memory Utilization
- External Fragmentation Indicator
- Allocation Success Rate
- Search Operations

## Experimental Results

| Algorithm | Utilization | Fragmentation | Success Rate | Avg. Search |
|---|---:|---:|---:|---:|
| First Fit | 63.86% | 61.64% | 88.29% | 3.19 |
| Best Fit | 69.81% | 57.52% | 89.68% | 5.67 |
| Worst Fit | 49.58% | 72.44% | 79.41% | 5.67 |
| FAAF | 69.81% | 57.52% | 89.68% | 5.67 |
| FAAF-v2 | 69.81% | 57.52% | 89.68% | 5.54 |

## Key Findings

- Best Fit achieved the highest average utilization among the traditional algorithms.
- First Fit required fewer search operations.
- FAAF produced the same results as Best Fit.
- FAAF-v2 reduced total search operations from 247 to 243 compared with Best Fit.
- The search-cost improvement was modest.

## Project Structure

- `src/` - Python source files
- `results/` - CSV results and graphs
- `report/` - Technical report
- `screenshots/` - Project screenshots
- `README.md` - Project documentation
- `requirements.txt` - Required Python libraries
  

## Installation

```bash
py -m pip install -r requirements.txt


## Project Demonstration Video

Our final project demonstration video is available below.

[Download OS Project Final Video](https://github.com/MariamMarjia/Fragmentation-Aware-Memory-Allocation/raw/refs/heads/main/Demo%20video/OS-Project_Video.mp4)
