#!/bin/bash
#SBATCH --job-name=bst-pilot
#SBATCH --account=compfor203f26s001_class
#SBATCH --partition=standard
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:05:00
#SBATCH --output=logs/%x-%j.out
#SBATCH --error=logs/%x-%j.err

python main.py \
    --sizes 127 511 \
    --queries 1000 \
    --trials 1 \
    --output results/pilot.csv