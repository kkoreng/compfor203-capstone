import argparse
import csv
import random
import time
from pathlib import Path

from bst import BinarySearchTree


def balanced_order(values):
    if not values:
        return []

    mid = len(values) // 2

    return (
        [values[mid]]
        + balanced_order(values[:mid])
        + balanced_order(values[mid + 1:])
    )


def build_tree(values):
    tree = BinarySearchTree()

    for value in values:
        tree.insert(value)

    return tree


def benchmark(name, values, queries):
    start = time.perf_counter()

    tree = build_tree(values)

    insert_time = time.perf_counter() - start

    total_steps = 0

    start = time.perf_counter()

    for query in queries:
        found, steps = tree.search(query)
        assert found
        total_steps += steps

    search_time = time.perf_counter() - start

    return {
        "tree": name,
        "size": len(values),
        "queries": len(queries),
        "insert_time": insert_time,
        "search_time": search_time,
        "average_search_time": search_time / len(queries),
        "average_steps": total_steps / len(queries)
    }


def validate():
    values = list(range(1, 8))

    balanced = build_tree(balanced_order(values))
    skewed = build_tree(values)

    balanced_steps = 0
    skewed_steps = 0

    for value in values:
        found, steps = balanced.search(value)
        assert found
        balanced_steps += steps

        found, steps = skewed.search(value)
        assert found
        skewed_steps += steps

    assert balanced_steps == 17
    assert skewed_steps == 28

    print("Validation passed.")
    print(f"Balanced total steps: {balanced_steps}")
    print(f"Skewed total steps: {skewed_steps}")
    print()


def save_results(results, filename):
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(results[0].keys())
        )

        writer.writeheader()
        writer.writerows(results)

    print(f"Results saved to {filename}")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--small",
        action="store_true",
        help="Run a small benchmark"
    )

    args = parser.parse_args()

    if args.small:
        sizes = [127, 511]
        query_count = 1000
        trials = 1
        filename = "results/pilot.csv"
    else:
        sizes = [255, 1023, 4095, 16383]
        query_count = 10000
        trials = 5
        filename = "results/benchmark.csv"

    validate()

    results = []

    for n in sizes:
        values = list(range(n))

        balanced = balanced_order(values)
        skewed = values.copy()

        for trial in range(1, trials + 1):
            seed = 42 + trial - 1
            rng = random.Random(seed)

            shuffled = values.copy()
            rng.shuffle(shuffled)

            queries = rng.choices(
                values,
                k=query_count
            )

            trees = {
                "Balanced": balanced,
                "Random": shuffled,
                "Skewed": skewed
            }

            for name, order in trees.items():
                result = benchmark(
                    name,
                    order,
                    queries
                )

                result["trial"] = trial
                result["seed"] = seed

                results.append(result)

                print(f"Tree: {name}")
                print(f"Size: {n}")
                print(f"Trial: {trial}/{trials}")
                print(
                    f"Insert time: "
                    f"{result['insert_time']:.6f} s"
                )
                print(
                    f"Search time: "
                    f"{result['search_time']:.6f} s"
                )
                print(
                    f"Average steps: "
                    f"{result['average_steps']:.2f}"
                )
                print()

    save_results(results, filename)


if __name__ == "__main__":
    main()