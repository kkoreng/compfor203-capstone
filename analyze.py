import csv
from collections import defaultdict
from statistics import median


def main():
    groups = defaultdict(list)

    with open("results/benchmark.csv", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            key = (int(row["size"]), row["tree"])
            groups[key].append(row)

    with open("results/summary.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "size",
            "tree",
            "median_insert_time",
            "median_search_time",
            "median_average_steps"
        ])

        for (size, tree), rows in sorted(groups.items()):
            writer.writerow([
                size,
                tree,
                median(float(row["insert_time"]) for row in rows),
                median(float(row["search_time"]) for row in rows),
                median(float(row["average_steps"]) for row in rows)
            ])

    print("Analysis saved to results/summary.csv")


if __name__ == "__main__":
    main()