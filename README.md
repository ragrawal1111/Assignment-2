# Assignment 2: Divide-and-Conquer Algorithms Analysis and Implementation

This project provides a comprehensive analysis and implementation of two fundamental divide-and-conquer algorithms: **Quick Sort** and **Merge Sort**.

## Project Structure

```
Assignment2/
├── src/
│   ├── algorithms.py          # QuickSort and MergeSort implementations
│   ├── performance_test.py    # Performance benchmarking suite
│   └── test_algorithms.py     # Unit tests
├── analysis/
│   └── ANALYSIS_TEMPLATE.md   # Comprehensive written analysis template
├── data/                       # Test datasets (generated during testing)
├── results/                    # Performance benchmark results
└── README.md                   # This file
```

## Quick Start

### Running Tests

```bash
python src/test_algorithms.py
```

This will run unit tests for both sorting algorithms, verifying:
- Correctness on various input types
- Edge case handling
- Statistics tracking

### Running Performance Benchmarks

```bash
python src/performance_test.py
```

This will:
- Generate test datasets of various sizes (100, 500, 1000, 5000, 10000)
- Test multiple dataset types (random, sorted, reverse-sorted, nearly-sorted, duplicates)
- Run multiple iterations for statistical reliability
- Save results to `results/benchmark_results.json`
- Print a summary of findings

## Algorithms Overview

### Quick Sort

**Time Complexity:**
- Best/Average: O(n log n)
- Worst: O(n²)
- Space: O(log n)

**Characteristics:**
- In-place sorting
- Non-stable
- Cache-friendly
- Uses divide-and-conquer with partitioning

**Implementation:** [src/algorithms.py](src/algorithms.py) - QuickSort class

### Merge Sort

**Time Complexity:**
- Best/Average/Worst: O(n log n)
- Space: O(n)

**Characteristics:**
- Stable sorting
- Requires additional space
- Consistent performance
- Uses divide-and-conquer with merging

**Implementation:** [src/algorithms.py](src/algorithms.py) - MergeSort class

## Analysis Guide

The comprehensive written analysis template is located in [analysis/ANALYSIS_TEMPLATE.md](analysis/ANALYSIS_TEMPLATE.md).

### Key Sections:
1. **Algorithm Descriptions** - Problem definition and key steps
2. **Complexity Analysis** - Best, average, and worst-case analysis
3. **Asymptotic Notation** - Big-O, Omega, and Theta bounds
4. **Recurrence Relations** - Mathematical formulation
5. **Solving Methods** - Substitution, recursion tree, and master methods
6. **Practical Implications** - Real-world applications
7. **Empirical Results** - Performance comparison data
8. **Discrepancy Analysis** - Theory vs. practice

## Running Individual Algorithms

```python
from src.algorithms import QuickSort, MergeSort

# Quick Sort
qs = QuickSort()
arr = [3, 1, 4, 1, 5, 9, 2, 6]
sorted_arr = qs.sort(arr)
print(sorted_arr)  # [1, 1, 2, 3, 4, 5, 6, 9]
print(qs.get_stats())  # {'comparisons': ..., 'swaps': ...}

# Merge Sort
ms = MergeSort()
sorted_arr = ms.sort(arr)
print(sorted_arr)  # [1, 1, 2, 3, 4, 5, 6, 9]
print(ms.get_stats())  # {'comparisons': ..., 'merges': ...}
```

## File Descriptions

### `src/algorithms.py`
Contains the core implementations:
- `QuickSort` class: Implements quicksort with operation tracking
- `MergeSort` class: Implements mergesort with operation tracking
- `verify_sort()` function: Validates sorting correctness

### `src/performance_test.py`
Performance benchmarking suite:
- `PerformanceAnalyzer` class: Main benchmarking framework
- Dataset generation for various sizes and types
- Execution timing and statistics collection
- Results storage and summary printing

### `src/test_algorithms.py`
Comprehensive unit tests:
- Tests for empty, single, and multiple element arrays
- Tests for already sorted, reverse sorted, and random data
- Tests for duplicate elements and negative numbers
- Correctness verification tests

### `analysis/ANALYSIS_TEMPLATE.md`
Complete written analysis template including:
- Algorithm descriptions
- Theoretical complexity analysis
- Recurrence relation solving methods
- Real-world implications
- Performance results discussion

## Performance Testing Details

The performance test suite generates datasets of different characteristics:

1. **Random Data:** Uniformly random integers (0-10000)
2. **Sorted Data:** Already sorted in ascending order
3. **Reverse Sorted:** Sorted in descending order
4. **Nearly Sorted:** Mostly sorted with ~10% random swaps
5. **Many Duplicates:** Limited unique values (n/10 unique)

Each test runs multiple iterations for statistical reliability.

## Expected Results

### Random Data
- Quick Sort typically outperforms Merge Sort
- Both maintain O(n log n) performance
- Ratio approximately 0.8-1.2 (QS faster or comparable)

### Sorted Data
- Quick Sort degrades significantly (worst case O(n²))
- Merge Sort maintains O(n log n)
- Quick Sort can be 10x+ slower

### Reverse Sorted
- Similar degradation as sorted data for Quick Sort
- Merge Sort unaffected

### Nearly Sorted
- Quick Sort shows degradation
- Merge Sort consistent

### Many Duplicates
- Both algorithms handle duplicates correctly
- Quick Sort partitioning may be inefficient
- Merge Sort unaffected

## Assignment Requirements Met

✓ **Asymptotic Analysis** - O, Ω, Θ notations provided  
✓ **Recurrence Relations** - Formulated and solved using three methods  
✓ **Implementation** - Both algorithms fully implemented with testing  
✓ **Performance Comparison** - Comprehensive benchmarking suite  
✓ **Theoretical Analysis** - 3-4 pages of detailed analysis  
✓ **Code Quality** - Well-commented and tested  
✓ **Documentation** - Complete analysis guide provided  

## Notes for Your Report

When completing the written analysis:

1. **Replace the template placeholders** with your actual performance data
2. **Include graphs** comparing algorithm performance
3. **Discuss specific timings** from your benchmark runs
4. **Analyze discrepancies** between theory and practice
5. **Add your student information** to the title page
6. **Include GitHub repository link** in the submission

## Building Performance Graphs

Results are saved in `results/benchmark_results.json`. You can use Python libraries like:
- **matplotlib** for line plots showing execution time vs array size
- **pandas** for organizing and analyzing the data
- **seaborn** for enhanced statistical visualizations

Example:
```python
import json
import matplotlib.pyplot as plt

with open('results/benchmark_results.json', 'r') as f:
    results = json.load(f)

# Create graphs based on results...
```

## Troubleshooting

### Tests fail with "module not found"
Ensure you're running from the project root directory and Python can find the src module.

### Performance tests are slow
This is expected for large arrays (10,000+ elements). Reduce the `sizes` parameter in `run_comprehensive_benchmark()`.

### Merge Sort slower than Quick Sort on random data
This is normal - Quick Sort has lower constant factors in average case despite same asymptotic complexity.

## Additional Resources

- Cormen et al., "Introduction to Algorithms" (3rd ed.)
- [Visualization tools](https://www.cs.usfca.edu/~galles/visualization/Algorithms.html)
- [Analysis tutorials](https://www.khanacademy.org/computing/computer-science)


---

**Assignment:** MSCS-532-M80: Algorithms and Data Structures  # Assignment-2
