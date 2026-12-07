import csv
from pathlib import Path

import matplotlib.pyplot as plt


def main():
    with open("results/summary.csv", newline="") as file:
        rows = list(csv.DictReader(file))

    output = Path("results/figures")
    output.mkdir(parents=True, exist_ok=True)

    trees = {
        "Balanced": "#8DC6A5",
        "Random": "#91B6DF",
        "Skewed": "#EAB18F"
    }

    metrics = [
        ("median_insert_time", "Insertion Time", "Seconds"),
        ("median_search_time", "Search Time", "Seconds"),
        ("median_average_steps", "Average Search Steps", "Nodes Visited")
    ]

    for metric, title, ylabel in metrics:
        plt.figure(figsize=(7, 5))

        for tree, color in trees.items():
            data = [
                row for row in rows
                if row["tree"] == tree
            ]

            sizes = [int(row["size"]) for row in data]
            values = [float(row[metric]) for row in data]

            plt.plot(
                sizes,
                values,
                label=tree,
                color=color,
                marker="o",
                linewidth=2
            )

        plt.title(title)
        plt.xlabel("Tree Size")
        plt.ylabel(ylabel)

        plt.xscale("log")
        plt.yscale("log")

        plt.xticks(
            [255, 1023, 4095, 16383],
            ["255", "1,023", "4,095", "16,383"]
        )

        plt.legend()
        plt.grid(True, alpha=0.2)
        plt.tight_layout()

        filename = title.lower().replace(" ", "_")

        plt.savefig(output / f"{filename}.png", dpi=300)
        plt.close()

        print(f"Saved: {filename}.png")


if __name__ == "__main__":
    main()