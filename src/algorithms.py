"""
Divide-and-Conquer Algorithms Implementation
Assignment 2: Analyzing and Implementing Divide-and-Conquer Algorithms

This module contains implementations of Quick Sort and Merge Sort algorithms.
"""

from typing import List, Tuple


class QuickSort:
    """
    Quick Sort Implementation using Divide-and-Conquer
    
    Time Complexity:
    - Best/Average Case: O(n log n)
    - Worst Case: O(n²)
    - Space Complexity: O(log n) - due to recursion stack
    """
    
    def __init__(self):
        """Initialize Quick Sort counter for operation tracking."""
        self.comparison_count = 0
        self.swap_count = 0
    
    def sort(self, arr: List[int]) -> List[int]:
        """
        Main entry point for Quick Sort.
        
        Args:
            arr: List of integers to sort
            
        Returns:
            Sorted list
        """
        self.comparison_count = 0
        self.swap_count = 0
        
        if len(arr) <= 1:
            return arr
        
        arr_copy = arr.copy()
        self._quick_sort_helper(arr_copy, 0, len(arr_copy) - 1)
        return arr_copy
    
    def _quick_sort_helper(self, arr: List[int], low: int, high: int) -> None:
        """
        Recursive helper function for Quick Sort.
        
        Args:
            arr: List being sorted
            low: Start index
            high: End index
        """
        if low < high:
            # Partition and get pivot index
            pivot_index = self._partition(arr, low, high)
            
            # Recursively sort left and right partitions
            self._quick_sort_helper(arr, low, pivot_index - 1)
            self._quick_sort_helper(arr, pivot_index + 1, high)
    
    def _partition(self, arr: List[int], low: int, high: int) -> int:
        """
        Partition function using the last element as pivot.
        
        Args:
            arr: List being partitioned
            low: Start index
            high: End index
            
        Returns:
            Index of the pivot after partitioning
        """
        pivot = arr[high]
        i = low - 1
        
        for j in range(low, high):
            self.comparison_count += 1
            if arr[j] < pivot:
                i += 1
                # Swap
                arr[i], arr[j] = arr[j], arr[i]
                self.swap_count += 1
        
        # Place pivot in correct position
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        self.swap_count += 1
        
        return i + 1
    
    def get_stats(self) -> dict:
        """Return operation statistics."""
        return {
            'comparisons': self.comparison_count,
            'swaps': self.swap_count
        }


class MergeSort:
    """
    Merge Sort Implementation using Divide-and-Conquer
    
    Time Complexity:
    - Best/Average/Worst Case: O(n log n)
    - Space Complexity: O(n) - requires additional space for merging
    """
    
    def __init__(self):
        """Initialize Merge Sort counter for operation tracking."""
        self.comparison_count = 0
        self.merge_count = 0
    
    def sort(self, arr: List[int]) -> List[int]:
        """
        Main entry point for Merge Sort.
        
        Args:
            arr: List of integers to sort
            
        Returns:
            Sorted list
        """
        self.comparison_count = 0
        self.merge_count = 0
        
        if len(arr) <= 1:
            return arr
        
        arr_copy = arr.copy()
        self._merge_sort_helper(arr_copy, 0, len(arr_copy) - 1)
        return arr_copy
    
    def _merge_sort_helper(self, arr: List[int], left: int, right: int) -> None:
        """
        Recursive helper function for Merge Sort.
        
        Args:
            arr: List being sorted
            left: Start index
            right: End index
        """
        if left < right:
            # Find the middle point
            mid = (left + right) // 2
            
            # Recursively sort left half
            self._merge_sort_helper(arr, left, mid)
            
            # Recursively sort right half
            self._merge_sort_helper(arr, mid + 1, right)
            
            # Merge the sorted halves
            self._merge(arr, left, mid, right)
    
    def _merge(self, arr: List[int], left: int, mid: int, right: int) -> None:
        """
        Merge two sorted subarrays.
        
        Args:
            arr: List containing both subarrays
            left: Start index of left subarray
            mid: End index of left subarray
            right: End index of right subarray
        """
        self.merge_count += 1
        
        # Create copies of the subarrays
        left_arr = arr[left:mid + 1]
        right_arr = arr[mid + 1:right + 1]
        
        i = j = 0
        k = left
        
        # Merge the subarrays back into arr
        while i < len(left_arr) and j < len(right_arr):
            self.comparison_count += 1
            if left_arr[i] <= right_arr[j]:
                arr[k] = left_arr[i]
                i += 1
            else:
                arr[k] = right_arr[j]
                j += 1
            k += 1
        
        # Copy remaining elements
        while i < len(left_arr):
            arr[k] = left_arr[i]
            i += 1
            k += 1
        
        while j < len(right_arr):
            arr[k] = right_arr[j]
            j += 1
            k += 1
    
    def get_stats(self) -> dict:
        """Return operation statistics."""
        return {
            'comparisons': self.comparison_count,
            'merges': self.merge_count
        }


def verify_sort(original: List[int], sorted_arr: List[int]) -> bool:
    """
    Verify that sorted_arr is a valid sorted version of original.
    
    Args:
        original: Original list
        sorted_arr: List that should be sorted version of original
        
    Returns:
        True if sorted_arr is correctly sorted version of original
    """
    if sorted(original) != sorted_arr:
        return False
    
    # Check that all elements are present
    if sorted(original) != sorted(sorted_arr):
        return False
    
    return True
