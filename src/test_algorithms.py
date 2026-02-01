"""
Unit tests for sorting algorithms.
"""

import unittest
import random
from algorithms import QuickSort, MergeSort, verify_sort


class TestQuickSort(unittest.TestCase):
    """Test cases for Quick Sort implementation."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.qs = QuickSort()
    
    def test_empty_list(self):
        """Test sorting an empty list."""
        result = self.qs.sort([])
        self.assertEqual(result, [])
    
    def test_single_element(self):
        """Test sorting a single element."""
        result = self.qs.sort([5])
        self.assertEqual(result, [5])
    
    def test_two_elements(self):
        """Test sorting two elements."""
        result = self.qs.sort([2, 1])
        self.assertEqual(result, [1, 2])
    
    def test_already_sorted(self):
        """Test sorting an already sorted list."""
        arr = [1, 2, 3, 4, 5]
        result = self.qs.sort(arr)
        self.assertEqual(result, [1, 2, 3, 4, 5])
    
    def test_reverse_sorted(self):
        """Test sorting a reverse sorted list."""
        arr = [5, 4, 3, 2, 1]
        result = self.qs.sort(arr)
        self.assertEqual(result, [1, 2, 3, 4, 5])
    
    def test_random_list(self):
        """Test sorting a random list."""
        arr = [3, 1, 4, 1, 5, 9, 2, 6]
        result = self.qs.sort(arr)
        self.assertEqual(result, sorted(arr))
    
    def test_duplicates(self):
        """Test sorting with duplicate elements."""
        arr = [3, 1, 3, 1, 3]
        result = self.qs.sort(arr)
        self.assertEqual(result, [1, 1, 3, 3, 3])
    
    def test_negative_numbers(self):
        """Test sorting with negative numbers."""
        arr = [3, -1, 4, -5, 0, 2]
        result = self.qs.sort(arr)
        self.assertEqual(result, [-5, -1, 0, 2, 3, 4])
    
    def test_large_random_list(self):
        """Test sorting a large random list."""
        arr = [random.randint(-1000, 1000) for _ in range(1000)]
        result = self.qs.sort(arr)
        self.assertEqual(result, sorted(arr))
    
    def test_stats_tracking(self):
        """Test that stats are tracked correctly."""
        arr = [3, 1, 4, 1, 5]
        self.qs.sort(arr)
        stats = self.qs.get_stats()
        self.assertIn('comparisons', stats)
        self.assertIn('swaps', stats)
        self.assertGreaterEqual(stats['comparisons'], 0)
        self.assertGreaterEqual(stats['swaps'], 0)


class TestMergeSort(unittest.TestCase):
    """Test cases for Merge Sort implementation."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.ms = MergeSort()
    
    def test_empty_list(self):
        """Test sorting an empty list."""
        result = self.ms.sort([])
        self.assertEqual(result, [])
    
    def test_single_element(self):
        """Test sorting a single element."""
        result = self.ms.sort([5])
        self.assertEqual(result, [5])
    
    def test_two_elements(self):
        """Test sorting two elements."""
        result = self.ms.sort([2, 1])
        self.assertEqual(result, [1, 2])
    
    def test_already_sorted(self):
        """Test sorting an already sorted list."""
        arr = [1, 2, 3, 4, 5]
        result = self.ms.sort(arr)
        self.assertEqual(result, [1, 2, 3, 4, 5])
    
    def test_reverse_sorted(self):
        """Test sorting a reverse sorted list."""
        arr = [5, 4, 3, 2, 1]
        result = self.ms.sort(arr)
        self.assertEqual(result, [1, 2, 3, 4, 5])
    
    def test_random_list(self):
        """Test sorting a random list."""
        arr = [3, 1, 4, 1, 5, 9, 2, 6]
        result = self.ms.sort(arr)
        self.assertEqual(result, sorted(arr))
    
    def test_duplicates(self):
        """Test sorting with duplicate elements."""
        arr = [3, 1, 3, 1, 3]
        result = self.ms.sort(arr)
        self.assertEqual(result, [1, 1, 3, 3, 3])
    
    def test_negative_numbers(self):
        """Test sorting with negative numbers."""
        arr = [3, -1, 4, -5, 0, 2]
        result = self.ms.sort(arr)
        self.assertEqual(result, [-5, -1, 0, 2, 3, 4])
    
    def test_large_random_list(self):
        """Test sorting a large random list."""
        arr = [random.randint(-1000, 1000) for _ in range(1000)]
        result = self.ms.sort(arr)
        self.assertEqual(result, sorted(arr))
    
    def test_stats_tracking(self):
        """Test that stats are tracked correctly."""
        arr = [3, 1, 4, 1, 5]
        self.ms.sort(arr)
        stats = self.ms.get_stats()
        self.assertIn('comparisons', stats)
        self.assertIn('merges', stats)
        self.assertGreaterEqual(stats['comparisons'], 0)
        self.assertGreaterEqual(stats['merges'], 0)


class TestAlgorithmComparison(unittest.TestCase):
    """Test cases comparing both algorithms."""
    
    def test_same_results(self):
        """Test that both algorithms produce the same result."""
        qs = QuickSort()
        ms = MergeSort()
        
        arr = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
        qs_result = qs.sort(arr.copy())
        ms_result = ms.sort(arr.copy())
        
        self.assertEqual(qs_result, ms_result)
    
    def test_verify_sort_function(self):
        """Test the verify_sort helper function."""
        original = [3, 1, 4, 1, 5]
        sorted_arr = [1, 1, 3, 4, 5]
        
        self.assertTrue(verify_sort(original, sorted_arr))
    
    def test_verify_sort_wrong_result(self):
        """Test that verify_sort rejects incorrect results."""
        original = [3, 1, 4, 1, 5]
        wrong_arr = [1, 1, 3, 4, 6]  # Wrong element
        
        self.assertFalse(verify_sort(original, wrong_arr))


if __name__ == '__main__':
    unittest.main()
