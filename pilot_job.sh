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

set -e

module load mamba/py3.12
eval "$(mamba shell hook --shell bash)"
mamba activate compfor203-capstone

python main.py --small
