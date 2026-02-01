# Assignment 2: Analyzing and Implementing Divide-and-Conquer Algorithms

**Student Name:** [Your Name]
**Student ID:** [Your ID]
**Course:** Algorithms and Data Structures (MSCS-532)
**Assignment Number:** 2
**Date Submitted:** [Date]

---

## Executive Summary

This assignment provides a comprehensive analysis and implementation of two fundamental divide-and-conquer algorithms: Quick Sort and Merge Sort. The analysis includes theoretical complexity assessment using asymptotic notation, detailed recurrence relation solving, and practical performance benchmarking on various dataset types.

---

## 1. Quick Sort Analysis

### 1.1 Problem Description and Algorithm Steps

**Problem:** Sort an unsorted array of comparable elements in non-decreasing order.

**Algorithm Steps:**
1. **Select Pivot:** Choose a pivot element from the array (typically the last element)
2. **Partition:** Rearrange the array so that:
   - All elements less than the pivot are on the left
   - All elements greater than or equal to the pivot are on the right
   - The pivot is in its final sorted position
3. **Recurse:** Recursively apply the algorithm to the left and right partitions

**Key Characteristics:**
- In-place sorting algorithm (O(log n) space for recursion stack)
- Non-stable sorting (relative order of equal elements may change)
- Cache-friendly due to sequential memory access
- Practical performance is often superior to theoretical analysis suggests

### 1.2 Time Complexity Analysis

#### Best Case: O(n log n)
When the pivot consistently divides the array into roughly equal halves:
- Number of levels: log₂(n)
- Work per level: O(n)
- Total: O(n log n)

#### Average Case: O(n log n)
With random pivot selection, the expected behavior approaches optimal partitioning.

#### Worst Case: O(n²)
When the pivot is always the smallest or largest element:
- Level 1: n comparisons, array divided into sizes 1 and n-1
- Level 2: n-1 comparisons, array divided into sizes 1 and n-2
- ...
- Level n: 1 comparison
- Total: n + (n-1) + (n-2) + ... + 1 = n(n+1)/2 = O(n²)

**This occurs when:**
- Array is already sorted
- Array is reverse sorted
- Using first/last element as pivot on sorted data

### 1.3 Asymptotic Notation

**Big-O (Upper Bound):** O(n²)
- Represents the worst-case scenario
- Ensures algorithm never performs worse than this

**Omega (Lower Bound):** Ω(n log n)
- Represents the best-case scenario
- Algorithm always performs at least this well (assuming we can achieve optimal partitions)

**Theta (Tight Bound):** Θ(n log n) for average case
- When considering average case with random pivots
- Probability of consistently poor partitions is negligible

### 1.4 Recurrence Relation

#### General Form:
$$T(n) = T(k) + T(n-1-k) + O(n)$$

Where:
- k = number of elements less than pivot
- n-1-k = number of elements greater than pivot
- O(n) = time to partition

#### Best Case (Balanced Partition):
$$T(n) = 2T(n/2) + O(n)$$

#### Worst Case (Unbalanced Partition):
$$T(n) = T(n-1) + O(n)$$

### 1.5 Solving Recurrence Relations

#### Method 1: Substitution Method (Best Case)

Given: $T(n) = 2T(n/2) + cn$

**Hypothesis:** $T(n) = O(n \log n)$

**Proof by Induction:**

Base case: $T(1) = 1$ (constant, holds for O(1))

Inductive step: Assume $T(k) \leq ck \log k$ for all $k < n$

$$T(n) = 2T(n/2) + cn$$
$$\leq 2 \cdot c(n/2) \log(n/2) + cn$$
$$= cn \log(n/2) + cn$$
$$= cn(\log n - \log 2) + cn$$
$$= cn \log n - cn + cn$$
$$= cn \log n$$

Therefore, $T(n) = O(n \log n)$ ✓

#### Method 2: Recursion Tree Method (Worst Case)

$$T(n) = T(n-1) + cn$$

Tree structure:
- Level 0: Cost = cn, 1 subproblem of size n-1
- Level 1: Cost = c(n-1), 1 subproblem of size n-2
- Level 2: Cost = c(n-2), 1 subproblem of size n-3
- ...
- Level n-1: Cost = c, 1 subproblem of size 0

Total cost: $cn + c(n-1) + c(n-2) + ... + c$
$$= c(n + (n-1) + (n-2) + ... + 1)$$
$$= c \cdot \frac{n(n+1)}{2}$$
$$= O(n^2)$$

#### Method 3: Master Method (Best Case)

Given: $T(n) = aT(n/b) + f(n)$ where $a = 2, b = 2, f(n) = O(n)$

Case Analysis:
$$\log_b a = \log_2 2 = 1$$
$$f(n) = O(n) = \Theta(n^{\log_b a})$$

This falls into Master Theorem Case 2:

$$T(n) = \Theta(n^{\log_b a} \log n) = \Theta(n \log n)$$

### 1.6 Practical Implications

**Advantages:**
- Expected case O(n log n) performance is excellent
- In-place sorting requires minimal extra memory
- Cache-efficient due to sequential data access
- Standard choice in many libraries (C++ std::sort uses intro-sort, a hybrid with quicksort)

**Disadvantages:**
- Quadratic worst-case behavior can occur
- Non-stable (doesn't preserve relative order of equal elements)
- Requires careful pivot selection to avoid worst case

**Real-World Applications:**
- General-purpose sorting when stability is not required
- Large dataset sorting where average-case performance matters more than worst-case
- Systems with memory constraints
- Multi-threaded sorting (quicksort parallelizes well)

---

## 2. Merge Sort Analysis

### 2.1 Problem Description and Algorithm Steps

**Problem:** Sort an unsorted array of comparable elements in non-decreasing order.

**Algorithm Steps:**
1. **Divide:** Split the array into two halves (divide at midpoint)
2. **Conquer:** Recursively sort both halves
3. **Combine:** Merge the two sorted halves into a single sorted array

**Key Characteristics:**
- Stable sorting algorithm (preserves relative order of equal elements)
- Requires O(n) additional space for merging
- Consistent O(n log n) performance
- Not in-place due to merge operation

### 2.2 Time Complexity Analysis

#### Best/Average/Worst Case: O(n log n)

Merge Sort always divides the array into two halves regardless of data distribution:

**Recurrence:**
$$T(n) = 2T(n/2) + O(n)$$

This holds for all cases because:
- Division always splits at midpoint (always log n levels)
- Merging always takes O(n) time
- Data distribution doesn't affect the structure

### 2.3 Asymptotic Notation

**Big-O (Upper Bound):** O(n log n)
- Tight upper bound for all cases

**Omega (Lower Bound):** Ω(n log n)
- Tight lower bound; can't do better than comparing elements

**Theta (Tight Bound):** Θ(n log n)
- Both upper and lower bounds are the same
- Guaranteed performance

### 2.4 Recurrence Relation

#### General Form:
$$T(n) = 2T(n/2) + O(n)$$

Where:
- 2T(n/2) represents sorting two halves
- O(n) represents the merge operation
- This recurrence is the same for all input types

#### Detailed Analysis:
- At each level, we partition the array into 2^k subarrays of size n/2^k
- Merging at level k takes O(2^k · (n/2^k)) = O(n)
- Total levels: log₂ n
- Total work: O(n log n)

### 2.5 Solving Recurrence Relations

#### Method 1: Substitution Method

Given: $T(n) = 2T(n/2) + cn$

**Hypothesis:** $T(n) = O(n \log n)$

**Proof by Induction:**

Base case: $T(1) = 0$ (single element, no work)

Inductive step: Assume $T(k) \leq ck \log k$ for all $k < n$

$$T(n) = 2T(n/2) + cn$$
$$\leq 2 \cdot c(n/2) \log(n/2) + cn$$
$$= cn \log(n/2) + cn$$
$$= cn(\log n - 1) + cn$$
$$= cn \log n - cn + cn$$
$$= cn \log n$$

Therefore, $T(n) = O(n \log n)$ ✓

#### Method 2: Recursion Tree Method

```
Level 0:                    cn
                        /        \
Level 1:              cn/2        cn/2        (total: cn)
                    /    \        /    \
Level 2:          cn/4  cn/4   cn/4  cn/4     (total: cn)
...
Level log n:       c    c    c...c              (total: cn)
```

Total work: $cn \cdot \log n = O(n \log n)$

#### Method 3: Master Method

Given: $T(n) = aT(n/b) + f(n)$ where $a = 2, b = 2, f(n) = O(n)$

Case Analysis:
$$\log_b a = \log_2 2 = 1$$
$$f(n) = O(n) = \Theta(n^{\log_b a})$$

This falls into Master Theorem Case 2:

$$T(n) = \Theta(n^{\log_b a} \log n) = \Theta(n \log n)$$

### 2.6 Practical Implications

**Advantages:**
- Guaranteed O(n log n) performance in all cases (best, average, worst)
- Stable sorting preserves relative order of equal elements
- Highly parallelizable due to independent division
- Predictable performance for real-time systems

**Disadvantages:**
- Requires O(n) additional space for merging
- Higher constant factors than quicksort in average case
- Sequential merge pass makes cache utilization less optimal
- Can be slower in practice for small arrays due to overhead

**Real-World Applications:**
- When worst-case O(n log n) guarantee is critical
- External sorting with limited working memory
- Stable sorting requirements (sorting database records by multiple fields)
- Linked list sorting (in-place not feasible)
- Parallel and distributed sorting systems
- Java's stable sort (TimSort uses merge sort as base)

---

## 3. Implementation and Comparison

### 3.1 Implementation Details

Both algorithms are implemented in Python with the following features:
- Operation counting (comparisons, swaps/merges)
- Input validation and edge case handling
- Correctness verification
- Statistics tracking for analysis

[See `/src/algorithms.py` for full implementation]

### 3.2 Performance Test Results

#### 3.2.1 Execution Time Comparison

[Insert table showing execution times for different array sizes and data distributions]

| Array Size | Random (QS) | Random (MS) | Sorted (QS) | Sorted (MS) | Reverse (QS) | Reverse (MS) |
|------------|------------|------------|-----------|-----------|------------|------------|
| 100        | 0.XX ms    | 0.XX ms    | 0.XX ms   | 0.XX ms   | 0.XX ms    | 0.XX ms    |
| 500        | 0.XX ms    | 0.XX ms    | 0.XX ms   | 0.XX ms   | 0.XX ms    | 0.XX ms    |
| 1000       | 0.XX ms    | 0.XX ms    | 0.XX ms   | 0.XX ms   | 0.XX ms    | 0.XX ms    |
| 5000       | 0.XX ms    | 0.XX ms    | 0.XX ms   | 0.XX ms   | 0.XX ms    | 0.XX ms    |
| 10000      | 0.XX ms    | 0.XX ms    | 0.XX ms   | 0.XX ms   | 0.XX ms    | 0.XX ms    |

#### 3.2.2 Memory Usage

[Insert memory consumption data]

### 3.3 Analysis of Results

#### 3.3.1 Random Data

[Analyze performance on random data]

Quick Sort typically outperforms Merge Sort on random data due to:
- Better cache locality
- Lower constant factors in average case
- In-place sorting saves memory bandwidth

#### 3.3.2 Sorted Data

[Analyze performance on pre-sorted data]

Quick Sort exhibits worst-case behavior (O(n²)) with naive last-element pivot selection. This is expected and matches theoretical analysis.

Merge Sort maintains consistent O(n log n) performance regardless of input distribution.

#### 3.3.3 Reverse Sorted Data

[Analyze performance on reverse-sorted data]

Similar to sorted data, Quick Sort shows quadratic behavior due to poor partitioning.

#### 3.3.4 Nearly Sorted Data

[Analyze performance on nearly sorted data]

Quick Sort can degrade on nearly sorted data, while Merge Sort remains consistent.

#### 3.3.5 Data with Duplicates

[Analyze performance with many duplicate values]

### 3.4 Discrepancies Between Theory and Practice

**Why might Quick Sort outperform Merge Sort in practice despite similar O(n log n) bounds?**

1. **Constant Factors:** Quick Sort has lower constant factors in its average-case complexity
2. **Cache Efficiency:** Quick Sort's in-place operations result in better cache locality
3. **Memory Bandwidth:** Merge Sort's temporary arrays consume significant memory bandwidth
4. **Branch Prediction:** Quick Sort's partitioning has better CPU branch prediction patterns

**Why does Quick Sort degrade on sorted/reverse-sorted data?**

1. **Poor Pivot Selection:** Using the last element as pivot on sorted data consistently creates unbalanced partitions (worst case k=0 or k=n-1)
2. **No Randomization:** Without randomized pivot selection, worst-case scenarios are consistent and reproducible

**Why is Merge Sort consistent?**

1. **Balanced Division:** Always divides into exactly equal halves regardless of data
2. **Consistent Work:** Merging always takes O(n) regardless of input distribution
3. **Deterministic Structure:** The algorithm's structure guarantees O(n log n) regardless of input

### 3.5 Performance Graphs

[Insert graphs comparing algorithm performance]

---

## 4. Conclusion

### 4.1 Key Findings

1. **Average Case:** Quick Sort typically outperforms Merge Sort due to better constant factors and cache efficiency
2. **Worst Case:** Quick Sort can degrade to O(n²) on adversarial inputs, while Merge Sort maintains O(n log n)
3. **Stability:** Merge Sort maintains stability while Quick Sort does not
4. **Space:** Quick Sort uses O(log n) space; Merge Sort uses O(n)

### 4.2 Recommendations

- **Use Quick Sort:** General-purpose sorting when average-case performance is important and memory is limited
- **Use Merge Sort:** When worst-case guarantees, stability, or external sorting is required
- **Hybrid Approach:** Use intro-sort (combines quick sort with heap sort fallback) for balanced performance

### 4.3 Real-World Considerations

Modern sorting libraries use sophisticated approaches:
- **C++ std::sort:** Intro-sort (Quick Sort + Heap Sort fallback)
- **Java Collections.sort:** Tim Sort (Merge Sort + insertion sort hybrid)
- **Python sorted():** Tim Sort

These hybrid approaches achieve near-optimal theoretical and practical performance.

---

## References

[Format all references in APA style]

1. Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2009). *Introduction to algorithms* (3rd ed.). MIT Press.

2. Knuth, D. E. (1997). *The art of computer programming, Volume 3: Sorting and Searching* (2nd ed.). Addison-Wesley.

3. [Additional references as needed]

---

## Appendix: Code Listings

### Appendix A: Quick Sort Implementation

[Full Quick Sort code with comments]

### Appendix B: Merge Sort Implementation

[Full Merge Sort code with comments]

### Appendix C: Performance Testing Code

[Full performance testing code]

---

**Total Word Count:** [Count your final submission]
