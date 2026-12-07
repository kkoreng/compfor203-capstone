# Binary Search Tree Performance Analysis

``📍 University of Michigan`` ``💻 COMPFOR 203 - Capstone Project``

## Overview

This project compares the insertion and search performance of binary search trees constructed using balanced, random, and sorted insertion orders.

## Experimental Setup

- Tree sizes: 255, 1,023, 4,095, and 16,383 nodes
- Search queries: 10,000 per trial
- Trials: 5 per configuration
- Metrics: insertion time, search time, and average search steps
- Platform: Great Lakes HPC (1 CPU, 1 GB memory)
- Partition: standard
- Pilot Job ID: 370851
- Benchmark Job ID: 370852

## Running the Project

Load the Mamba module and create the environment:

```bash
module load mamba/py3.12
mamba env create -f environment.yml
mamba activate compfor203-capstone
```

Run tests:

```bash
python -m pytest -v
```

Submit SLURM jobs on Great Lakes:

```bash
mkdir -p logs
sbatch pilot_job.sh
sbatch run_job.sh
```

## Analysis and Results

Generate the median results and performance graphs:

```bash
python analyze.py
python graph.py
```
### Key Results

Performance comparison at 16,383 nodes (median of 5 trials):

| Metric | Balanced | Random | Skewed |
|---|---:|---:|---:|
| Insertion Time (s) | 0.0136 | 0.0185 | 5.8592 |
| Search Time (s) | 0.0083 | 0.0105 | 4.5428 |
| Average Search Steps | 13.01 | 17.41 | 8188.79 |

#### Performance Comparison (Skewed vs. Balanced)

- Insertion Time: 5.859205 / 0.013612 ≈ 430×
- Search Time: 4.542771 / 0.008266 ≈ 550×
- Average Search Steps: 8188.7871 / 13.0075 ≈ 630×

Balanced and random BSTs show relatively similar performance,
while skewed BSTs scale poorly as the tree size increases.

### Data

- [Pilot data](results/pilot.csv)
- [Benchmark data](results/benchmark.csv)
- [Summary](results/summary.csv)
- [SLURM resource usage](results/resource_usage.txt)
- [SLURM accounting](results/slurm_accounting.txt)

### Graphs

- [Insertion Time](results/figures/insertion_time.png)
- [Search Time](results/figures/search_time.png)
- [Average Search Steps](results/figures/average_search_steps.png)

## AI Usage

AI assistance was used during code development, debugging, testing, benchmark setup, analysis, and README drafting.
