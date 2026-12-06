from bst import BinarySearchTree
import main

def test_insert():
    tree = BinarySearchTree()

    for value in [10, 5, 15]:
        tree.insert(value)

    assert tree.root.value == 10
    assert tree.root.left.value == 5
    assert tree.root.right.value == 15

def test_search():
    tree = main.build_tree([10, 5, 15])

    assert tree.search(5) == (True, 2)
    assert tree.search(20) == (False, 2)

def test_balanced_order():
    values = list(range(1, 8))

    assert main.balanced_order(values) == [4, 2, 1, 3, 6, 5, 7]

def test_balanced_benchmark():
    values = list(range(1, 8))

    result = main.benchmark(
        "Balanced",
        main.balanced_order(values),
        values
    )

    assert result["average_steps"] == 17 / 7

def test_skewed_benchmark():
    values = list(range(1, 8))

    result = main.benchmark(
        "Skewed",
        values,
        values
    )

    assert result["average_steps"] == 4.0