"""
Assignment 6 – Part 1: Medians and Order Statistics
=====================================================
Implementations:
  1. Deterministic Selection (Median of Medians)  – O(n) worst-case
  2. Randomized Quickselect                        – O(n) expected

Author : Khizer Khan
Date   : March 2026
"""

import random
import time
import math
import statistics
import matplotlib
matplotlib.use("Agg")          # non-interactive backend for headless environments
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


# ─────────────────────────────────────────────────────────────────────────────
# UTILITY
# ─────────────────────────────────────────────────────────────────────────────

def insertion_sort(arr: list) -> list:
    """
    Sort a small list in-place using insertion sort.
    Used by Median of Medians for groups of ≤ 5 elements.
    Time Complexity : O(k^2) where k ≤ 5  →  O(1) constant per group
    Space Complexity: O(1)
    """
    arr = arr[:]
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def partition_around(arr: list, pivot: int) -> tuple:
    """
    Three-way partition of *arr* around *pivot* value (not index).

    Returns
    -------
    less    : list – elements < pivot
    equal   : list – elements == pivot
    greater : list – elements > pivot
    """
    less, equal, greater = [], [], []
    for x in arr:
        if x < pivot:
            less.append(x)
        elif x == pivot:
            equal.append(x)
        else:
            greater.append(x)
    return less, equal, greater


# ─────────────────────────────────────────────────────────────────────────────
# ALGORITHM 1 – DETERMINISTIC SELECTION (MEDIAN OF MEDIANS)
# ─────────────────────────────────────────────────────────────────────────────

def median_of_medians_select(arr: list, k: int) -> int:
    """
    Find the k-th smallest element (1-indexed) using the deterministic
    Median-of-Medians algorithm.

    Algorithm Overview
    ------------------
    1. Divide *arr* into groups of 5.
    2. Find the median of each group via insertion sort.
    3. Recursively find the median of those medians  →  'pivot'.
    4. Partition *arr* around *pivot*.
    5. Recurse into the appropriate partition.

    Time Complexity  : O(n) worst-case
    Space Complexity : O(n) due to list copying (can be made O(log n) with
                       in-place partitioning, but clarity is prioritised here)

    Parameters
    ----------
    arr : list of comparable elements
    k   : 1-indexed rank of the desired element

    Returns
    -------
    The k-th smallest element in *arr*.

    Raises
    ------
    ValueError if *k* is out of range.
    """
    n = len(arr)
    if not (1 <= k <= n):
        raise ValueError(f"k={k} is out of range [1, {n}]")

    # Base case – tiny arrays
    if n <= 5:
        return insertion_sort(arr)[k - 1]

    # Step 1 & 2 – Divide into groups of 5, sort each, take median
    groups = [arr[i:i + 5] for i in range(0, n, 5)]
    medians = [insertion_sort(g)[len(g) // 2] for g in groups]

    # Step 3 – Median of medians (recursive call)
    pivot = median_of_medians_select(medians, math.ceil(len(medians) / 2))

    # Step 4 – Three-way partition
    less, equal, greater = partition_around(arr, pivot)

    # Step 5 – Recurse
    len_less = len(less)
    len_equal = len(equal)

    if k <= len_less:
        return median_of_medians_select(less, k)
    elif k <= len_less + len_equal:
        return pivot
    else:
        return median_of_medians_select(greater, k - len_less - len_equal)


# ─────────────────────────────────────────────────────────────────────────────
# ALGORITHM 2 – RANDOMIZED QUICKSELECT
# ─────────────────────────────────────────────────────────────────────────────

def randomized_quickselect(arr: list, k: int) -> int:
    """
    Find the k-th smallest element (1-indexed) using Randomized Quickselect.

    Algorithm Overview
    ------------------
    1. Choose a pivot uniformly at random.
    2. Partition *arr* into elements < pivot, == pivot, > pivot.
    3. Recurse into the correct partition.

    Time Complexity  : O(n) expected  (O(n^2) worst-case, probability negligible)
    Space Complexity : O(n) due to list copying; recursion depth O(log n) expected

    Parameters
    ----------
    arr : list of comparable elements
    k   : 1-indexed rank of the desired element

    Returns
    -------
    The k-th smallest element in *arr*.

    Raises
    ------
    ValueError if *k* is out of range.
    """
    n = len(arr)
    if not (1 <= k <= n):
        raise ValueError(f"k={k} is out of range [1, {n}]")

    # Base case
    if n == 1:
        return arr[0]

    # Step 1 – Random pivot
    pivot = random.choice(arr)

    # Step 2 – Three-way partition
    less, equal, greater = partition_around(arr, pivot)

    len_less = len(less)
    len_equal = len(equal)

    # Step 3 – Recurse
    if k <= len_less:
        return randomized_quickselect(less, k)
    elif k <= len_less + len_equal:
        return pivot
    else:
        return randomized_quickselect(greater, k - len_less - len_equal)


# ─────────────────────────────────────────────────────────────────────────────
# CORRECTNESS VERIFICATION
# ─────────────────────────────────────────────────────────────────────────────

def verify_algorithms():
    """
    Run a suite of correctness tests against both selection algorithms.
    Tests cover: random arrays, duplicates, sorted, reverse-sorted, single
    element, and all-equal arrays.
    """
    print("=" * 60)
    print("CORRECTNESS VERIFICATION")
    print("=" * 60)

    test_cases = [
        # (description, array, k, expected)
        ("Random array",           [3, 1, 4, 1, 5, 9, 2, 6, 5, 3], 5,  3),
        ("All duplicates",         [7, 7, 7, 7, 7],                 3,  7),
        ("Sorted ascending",       list(range(1, 11)),              7,  7),
        ("Sorted descending",      list(range(10, 0, -1)),          3,  3),
        ("Single element",         [42],                            1,  42),
        ("Two elements",           [10, 20],                        1,  10),
        ("Large random",           random.sample(range(1000), 100), None, None),
        ("Negative numbers",       [-5, -1, -10, 0, 3],            2,  -5),
        ("Mixed duplicates",       [2, 3, 2, 1, 3, 4, 2],          4,  2),
    ]

    all_pass = True
    for desc, arr, k, expected in test_cases:
        if k is None:
            # Verify against sorted reference for all k
            sorted_arr = sorted(arr)
            for ki in range(1, len(arr) + 1):
                r1 = median_of_medians_select(arr[:], ki)
                r2 = randomized_quickselect(arr[:], ki)
                if r1 != sorted_arr[ki - 1] or r2 != sorted_arr[ki - 1]:
                    print(f"  FAIL [{desc}] k={ki}: MoM={r1}, QS={r2}, expected={sorted_arr[ki-1]}")
                    all_pass = False
            print(f"  PASS [{desc}] – all {len(arr)} ranks verified")
        else:
            r1 = median_of_medians_select(arr[:], k)
            r2 = randomized_quickselect(arr[:], k)
            ok = (r1 == expected and r2 == expected)
            status = "PASS" if ok else "FAIL"
            if not ok:
                all_pass = False
            print(f"  {status} [{desc}] k={k}: MoM={r1}, QS={r2}, expected={expected}")

    print()
    print("All tests passed!" if all_pass else "Some tests FAILED – review above.")
    print()
    return all_pass


# ─────────────────────────────────────────────────────────────────────────────
# EMPIRICAL ANALYSIS
# ─────────────────────────────────────────────────────────────────────────────

def time_algorithm(func, arr, k, repeats=3):
    """
    Return the minimum wall-clock time (seconds) over *repeats* runs.
    Using minimum rather than mean reduces noise from OS scheduling.
    """
    times = []
    for _ in range(repeats):
        arr_copy = arr[:]
        start = time.perf_counter()
        func(arr_copy, k)
        times.append(time.perf_counter() - start)
    return min(times)


def generate_inputs(n, distribution):
    """
    Generate an array of size *n* with the given *distribution*.

    Distributions
    -------------
    'random'         : uniform random integers in [0, 10*n)
    'sorted'         : 0, 1, 2, …, n-1
    'reverse_sorted' : n-1, n-2, …, 0
    'nearly_sorted'  : sorted array with 5 % random swaps
    'heavy_duplicates': only ~√n distinct values
    """
    if distribution == "random":
        return random.sample(range(10 * n), n)
    elif distribution == "sorted":
        return list(range(n))
    elif distribution == "reverse_sorted":
        return list(range(n - 1, -1, -1))
    elif distribution == "nearly_sorted":
        arr = list(range(n))
        swaps = max(1, n // 20)
        for _ in range(swaps):
            i, j = random.randint(0, n - 1), random.randint(0, n - 1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr
    elif distribution == "heavy_duplicates":
        distinct = max(1, int(math.sqrt(n)))
        return [random.randint(0, distinct) for _ in range(n)]
    else:
        raise ValueError(f"Unknown distribution: {distribution}")


def run_empirical_analysis():
    """
    Benchmark Median-of-Medians vs Randomized Quickselect across:
      - Multiple input sizes  (1 000 → 50 000)
      - Multiple distributions (random, sorted, reverse-sorted, heavy-dups)

    Produces and saves a 2×2 subplot figure as 'empirical_analysis.png'.
    """
    print("=" * 60)
    print("EMPIRICAL ANALYSIS  (this may take ~30 s)")
    print("=" * 60)

    sizes = [500, 1000, 2000, 5000, 10000, 20000, 40000]
    distributions = ["random", "sorted", "reverse_sorted", "heavy_duplicates"]
    dist_labels   = ["Random", "Sorted", "Reverse-Sorted", "Heavy Duplicates"]

    results = {d: {"mom": [], "qs": []} for d in distributions}

    for dist in distributions:
        print(f"  Distribution: {dist}")
        for n in sizes:
            arr = generate_inputs(n, dist)
            k = n // 2  # median query

            t_mom = time_algorithm(median_of_medians_select, arr, k)
            t_qs  = time_algorithm(randomized_quickselect,   arr, k)

            results[dist]["mom"].append(t_mom * 1000)   # convert to ms
            results[dist]["qs"].append(t_qs  * 1000)

            print(f"    n={n:>6}: MoM={t_mom*1000:6.2f} ms  |  QS={t_qs*1000:6.2f} ms")
        print()

    # ── Plot ──────────────────────────────────────────────────────────────────
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle(
        "Empirical Comparison: Median-of-Medians vs Randomized Quickselect\n"
        "(k = n/2, times in milliseconds)",
        fontsize=14, fontweight="bold"
    )

    colors = {"mom": "#E74C3C", "qs": "#2980B9"}

    for ax, dist, label in zip(axes.flat, distributions, dist_labels):
        ax.plot(sizes, results[dist]["mom"], "o-", color=colors["mom"],
                linewidth=2, markersize=5, label="Median of Medians")
        ax.plot(sizes, results[dist]["qs"],  "s--", color=colors["qs"],
                linewidth=2, markersize=5, label="Randomized Quickselect")
        ax.set_title(label, fontsize=12, fontweight="bold")
        ax.set_xlabel("Input Size (n)", fontsize=10)
        ax.set_ylabel("Time (ms)", fontsize=10)
        ax.legend(fontsize=9)
        ax.grid(True, alpha=0.3)
        ax.set_xlim(left=0)
        ax.set_ylim(bottom=0)

    plt.tight_layout()
    output_path = "/sessions/exciting-busy-goodall/empirical_analysis.png"
    plt.savefig(output_path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  Plot saved → {output_path}")
    print()
    return results, sizes


# ─────────────────────────────────────────────────────────────────────────────
# COMPLEXITY SUMMARY (printed to stdout)
# ─────────────────────────────────────────────────────────────────────────────

def print_complexity_summary():
    print("=" * 60)
    print("TIME & SPACE COMPLEXITY SUMMARY")
    print("=" * 60)
    summary = [
        ("Algorithm",           "Best",   "Average", "Worst",  "Space"),
        ("-" * 25,              "-" * 6,  "-" * 8,   "-" * 8,  "-" * 8),
        ("Median of Medians",   "O(n)",   "O(n)",    "O(n)",   "O(n)"),
        ("Randomized Quicksel", "O(n)",   "O(n)",    "O(n²)",  "O(n)"),
        ("Sorted (reference)",  "O(n lg n)", "O(n lg n)", "O(n lg n)", "O(1)"),
    ]
    fmt = "{:<26} {:<8} {:<10} {:<10} {:<8}"
    for row in summary:
        print(fmt.format(*row))
    print()


# ─────────────────────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    random.seed(42)

    print_complexity_summary()
    verify_algorithms()
    results, sizes = run_empirical_analysis()

    # ── Quick demonstration ───────────────────────────────────────────────────
    print("=" * 60)
    print("DEMONSTRATION")
    print("=" * 60)
    demo_arr = [3, 6, 8, 10, 1, 2, 1]
    print(f"Array : {demo_arr}")
    for k in range(1, len(demo_arr) + 1):
        mom_result = median_of_medians_select(demo_arr[:], k)
        qs_result  = randomized_quickselect(demo_arr[:], k)
        ref        = sorted(demo_arr)[k - 1]
        print(f"  k={k}: MoM={mom_result}  QS={qs_result}  (sorted[{k-1}]={ref})")
    print()
    print("Part 1 complete. See 'empirical_analysis.png' for plots.")
