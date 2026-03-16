# Assignment 6 — Medians, Order Statistics & Elementary Data Structures

**Author:** Khizer Khan
**Email:** khizerkhan36@gmail.com
**Date:** March 2026

---

## Repository Structure

```
Assignment6/
├── part1_selection_algorithms.py    # Median of Medians + Randomized Quickselect
├── part2_data_structures.py         # Dynamic Array, Matrix, Stack, Queue, Linked Lists, Tree
├── empirical_analysis.png           # Auto-generated benchmark plot (4 distributions)
├── Assignment6_Report.docx          # Full written report with analysis and figures
└── README.md                        # This file
```

---

## Requirements

- **Python 3.8+**
- **matplotlib** (for Part 1 benchmark plots)

Install dependencies:

```bash
pip install matplotlib
```

---

## How to Run

### Part 1 — Selection Algorithms

```bash
python part1_selection_algorithms.py
```

This will:
1. Print the time/space complexity summary table.
2. Run correctness tests (9 test cases, all k-values verified).
3. Benchmark both algorithms across 4 distributions × 7 input sizes.
4. Save the benchmark plot as `empirical_analysis.png`.
5. Print a live demonstration on a small sample array.

**Expected output includes:**
- All tests: `PASS`
- Plot saved: `empirical_analysis.png`
- Sample output for array `[3, 6, 8, 10, 1, 2, 1]`

---

### Part 2 — Data Structures

```bash
python part2_data_structures.py
```

This will:
1. Print the complexity summary table for all 7 data structures.
2. Run live demonstrations for each structure showing all operations.
3. Include a practical example (balanced parentheses checker) for the Stack.

---

## Algorithm Summary

### Part 1: Selection Algorithms

| Algorithm | Best | Average | Worst | Space |
|-----------|------|---------|-------|-------|
| Median of Medians | O(n) | O(n) | **O(n)** | O(n) |
| Randomized Quickselect | O(n) | O(n) | O(n²)* | O(n) |

\* The O(n²) worst case for Quickselect occurs with negligible probability (exponentially small with random pivots).

**Key finding:** Randomized Quickselect is 5–8× faster in wall-clock time across all tested distributions, due to a much smaller constant factor. Use Median of Medians only when a strict worst-case O(n) guarantee is required (e.g., adversarial inputs or real-time constraints).

---

### Part 2: Data Structures

| Structure | Access | Search | Insert | Delete |
|-----------|--------|--------|--------|--------|
| Dynamic Array | O(1) | O(n) | O(1)†/O(n) | O(1)†/O(n) |
| Matrix | O(1) | O(mn) | O(n) | O(m) |
| Stack | O(n) | O(n) | O(1)† | O(1)† |
| Queue (circular) | O(n) | O(n) | O(1)† | O(1)† |
| Singly Linked List | O(n) | O(n) | O(1)/O(n) | O(1)/O(n) |
| Doubly Linked List | O(n) | O(n) | O(1)/O(n) | O(1)/O(n) |
| Rooted Tree | O(n) | O(n) | O(k) | O(n) |

† Amortised

---

## Design Highlights

- **Three-way partitioning** used in both selection algorithms for efficient handling of duplicate elements.
- **Circular buffer** used for the Queue to achieve O(1) amortised dequeue without shifting.
- **Sentinel nodes** used in the Doubly Linked List to eliminate boundary-condition special cases.
- **Left-Child / Right-Sibling (LC-RS)** representation for the Rooted Tree supports arbitrary node degrees with O(n) total space.
- All implementations include **edge case handling**: empty structures, single elements, all-equal arrays, negative values.

---

## Empirical Results Summary

Benchmarks run on input sizes 500 → 40,000, measuring minimum of 3 runs:

- Both algorithms exhibit **linear growth** in all distributions ✓
- Quickselect is consistently **5–8× faster** than Median of Medians
- Heavy-duplicate inputs: three-way partitioning gives QS a slight advantage
- Sorted/Reverse-sorted: MoM shows no degradation; QS benefits from large equal-to buckets

---

## References

1. Cormen et al., *Introduction to Algorithms* (4th ed.), MIT Press, 2022.
2. Blum et al., *Time bounds for selection*, JCSS, 1973.
3. Knuth, *The Art of Computer Programming, Vol. 3*, Addison-Wesley, 1997.
