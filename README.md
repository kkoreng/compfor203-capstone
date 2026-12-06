# Binary Search Tree Performance Analysis

COMPFOR 203 - Capstone Project

## Overview

This project compares the performance of binary search trees constructed using three different insertion orders: balanced, random, and sorted (skewed).

## Experimental Setup

- Tree sizes: 255, 1,023, 4,095, and 16,383 nodes
- Search queries: 10,000 per trial
- Trials: 5 per configuration
- Total benchmark runs: 60
- Metrics: insertion time, search time, and average search steps

## Environment

```bash
mamba env create -f environment.yml
mamba activate compfor203-capstone
```

## Testing

```bash
python -m pytest -v
```

## Running Locally

Small benchmark:

```bash
python main.py --small
```

Full benchmark:

```bash
python main.py
```

## Running on Great Lakes

```bash
mkdir -p logs
sbatch pilot_job.sh
sbatch run_job.sh
```

## Results

- [Benchmark results](results/benchmark.csv)
- [Pilot results](results/pilot.csv)
- [Resource usage](results/resource_usage.txt)
- [SLURM accounting](results/slurm_accounting.txt)

The full benchmark was completed on Great Lakes using one CPU core and 1 GB of allocated memory.

| Resource | Usage |
|---|---:|
| Job ID | 370852 |
| Wall-clock time | 61 seconds |
| CPU efficiency | 100% |
| Memory used | 9.87 MB |
