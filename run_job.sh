#!/bin/bash
#SBATCH --job-name=bst-benchmark
#SBATCH --account=compfor203f26s001_class
#SBATCH --partition=standard
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:10:00
#SBATCH --output=logs/%x-%j.out
#SBATCH --error=logs/%x-%j.err

python main.py \
    --sizes 255 1023 4095 16383 \
    --queries 10000 \
    --trials 5 \
    --output results/benchmark.csv