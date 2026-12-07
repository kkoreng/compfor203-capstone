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

## Running the Project

Create the environment:

```bash
mamba env create -f environment.yml
mamba activate compfor203-capstone
```

Run tests and benchmarks:

```bash
python -m pytest -v
python main.py --small
python main.py
```

On Great Lakes, load the Mamba module and activate the environment, then submit the jobs:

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

### Data

- [Benchmark data](results/benchmark.csv)
- [Summary](results/summary.csv)
- [SLURM resource usage](results/resource_usage.txt)

### Graphs

- [Insertion Time](results/figures/insertion_time.png)
- [Search Time](results/figures/search_time.png)
- [Average Search Steps](results/figures/average_search_steps.png)

The results show that the skewed BST requires substantially more time and search steps as the tree size increases.

## AI Usage

AI assistance was used during code development, debugging, testing, benchmark setup, analysis, and README drafting.
