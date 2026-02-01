"""
Performance Testing and Comparison Module
Compares Quick Sort and Merge Sort on various datasets.
"""

import time
import random
import json
import os
from typing import List, Dict, Tuple
import sys

# Increase recursion limit for quicksort worst-case scenarios
sys.setrecursionlimit(50000)

# Add src directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from algorithms import QuickSort, MergeSort, verify_sort


class PerformanceAnalyzer:
    """Analyzes performance of sorting algorithms."""
    
    def __init__(self, output_dir: str = "results"):
        """Initialize the performance analyzer."""
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        self.results = {}
    
    def generate_datasets(self, sizes: List[int]) -> Dict[str, Dict[str, List[int]]]:
        """
        Generate test datasets of various sizes and types.
        
        Args:
            sizes: List of dataset sizes to generate
            
        Returns:
            Dictionary containing datasets organized by type and size
        """
        datasets = {}
        
        for size in sizes:
            datasets[size] = {
                'random': [random.randint(0, 10000) for _ in range(size)],
                'sorted': list(range(size)),
                'reverse_sorted': list(range(size, 0, -1)),
                'nearly_sorted': self._generate_nearly_sorted(size),
                'duplicates': self._generate_with_duplicates(size)
            }
        
        return datasets
    
    @staticmethod
    def _generate_nearly_sorted(size: int, percent_unsorted: float = 0.1) -> List[int]:
        """Generate a nearly sorted list."""
        arr = list(range(size))
        num_swaps = max(1, int(size * percent_unsorted))
        for _ in range(num_swaps):
            i, j = random.sample(range(size), 2)
            arr[i], arr[j] = arr[j], arr[i]
        return arr
    
    @staticmethod
    def _generate_with_duplicates(size: int, unique_count: int = None) -> List[int]:
        """Generate a list with many duplicates."""
        if unique_count is None:
            unique_count = max(1, size // 10)
        return [random.randint(0, unique_count - 1) for _ in range(size)]
    
    def benchmark_algorithm(self, algorithm_obj, arr: List[int], name: str) -> Dict:
        """
        Benchmark a single sorting algorithm on a dataset.
        
        Args:
            algorithm_obj: Instance of sorting algorithm
            arr: Array to sort
            name: Name of algorithm
            
        Returns:
            Dictionary with timing and statistics
        """
        arr_copy = arr.copy()
        
        # Measure execution time
        start_time = time.perf_counter()
        sorted_arr = algorithm_obj.sort(arr_copy)
        end_time = time.perf_counter()
        
        execution_time = (end_time - start_time) * 1000  # Convert to milliseconds
        
        # Verify correctness
        is_correct = verify_sort(arr, sorted_arr)
        
        # Get statistics
        stats = algorithm_obj.get_stats()
        
        return {
            'execution_time_ms': execution_time,
            'is_correct': is_correct,
            'operations': stats
        }
    
    def run_comprehensive_benchmark(self, sizes: List[int] = None, 
                                   dataset_types: List[str] = None,
                                   iterations: int = 3) -> None:
        """
        Run comprehensive benchmark comparing algorithms.
        
        Args:
            sizes: List of dataset sizes to test
            dataset_types: Types of datasets to test
            iterations: Number of iterations for each test
        """
        if sizes is None:
            sizes = [100, 500, 1000, 5000, 10000]
        
        if dataset_types is None:
            dataset_types = ['random', 'sorted', 'reverse_sorted', 'nearly_sorted', 'duplicates']
        
        print("Generating datasets...")
        datasets = self.generate_datasets(sizes)
        
        print("Running benchmarks...")
        results = {}
        
        for size in sizes:
            results[size] = {}
            print(f"\nTesting size: {size}")
            
            for dataset_type in dataset_types:
                print(f"  Dataset type: {dataset_type}")
                results[size][dataset_type] = {
                    'quicksort': {'times': [], 'stats': []},
                    'mergesort': {'times': [], 'stats': []}
                }
                
                # Run multiple iterations
                for iteration in range(iterations):
                    test_data = datasets[size][dataset_type].copy()
                    
                    # Benchmark Quick Sort
                    qs = QuickSort()
                    qs_result = self.benchmark_algorithm(qs, test_data, "QuickSort")
                    results[size][dataset_type]['quicksort']['times'].append(
                        qs_result['execution_time_ms']
                    )
                    results[size][dataset_type]['quicksort']['stats'].append(
                        qs_result['operations']
                    )
                    
                    # Benchmark Merge Sort
                    ms = MergeSort()
                    ms_result = self.benchmark_algorithm(ms, test_data, "MergeSort")
                    results[size][dataset_type]['mergesort']['times'].append(
                        ms_result['execution_time_ms']
                    )
                    results[size][dataset_type]['mergesort']['stats'].append(
                        ms_result['operations']
                    )
        
        self.results = results
        self._save_results(results)
        self._print_summary(results)
    
    def _save_results(self, results: Dict) -> None:
        """Save results to JSON file."""
        # Convert to serializable format
        serializable_results = {}
        
        for size, dataset_types in results.items():
            serializable_results[str(size)] = {}
            for dt, algorithms in dataset_types.items():
                serializable_results[str(size)][dt] = {
                    'quicksort': {
                        'avg_time_ms': sum(algorithms['quicksort']['times']) / len(algorithms['quicksort']['times']),
                        'times_ms': algorithms['quicksort']['times']
                    },
                    'mergesort': {
                        'avg_time_ms': sum(algorithms['mergesort']['times']) / len(algorithms['mergesort']['times']),
                        'times_ms': algorithms['mergesort']['times']
                    }
                }
        
        output_file = os.path.join(self.output_dir, 'benchmark_results.json')
        with open(output_file, 'w') as f:
            json.dump(serializable_results, f, indent=2)
        
        print(f"\nResults saved to {output_file}")
    
    def _print_summary(self, results: Dict) -> None:
        """Print summary of results."""
        print("\n" + "="*80)
        print("BENCHMARK SUMMARY")
        print("="*80)
        
        for size in sorted(results.keys()):
            print(f"\nArray Size: {size}")
            print("-" * 80)
            
            for dataset_type in sorted(results[size].keys()):
                print(f"  Dataset Type: {dataset_type}")
                
                qs_times = results[size][dataset_type]['quicksort']['times']
                ms_times = results[size][dataset_type]['mergesort']['times']
                
                qs_avg = sum(qs_times) / len(qs_times)
                ms_avg = sum(ms_times) / len(ms_times)
                
                print(f"    QuickSort avg: {qs_avg:.4f} ms")
                print(f"    MergeSort avg: {ms_avg:.4f} ms")
                
                if qs_avg > 0:
                    ratio = ms_avg / qs_avg
                    print(f"    Ratio (MS/QS): {ratio:.4f}")


def main():
    """Main function to run performance tests."""
    analyzer = PerformanceAnalyzer(output_dir="results")
    
    # Run comprehensive benchmark with smaller sizes to avoid worst-case quicksort
    print("Starting comprehensive benchmark...")
    analyzer.run_comprehensive_benchmark(
        sizes=[100, 500, 1000, 2000],
        dataset_types=['random', 'sorted', 'reverse_sorted', 'nearly_sorted', 'duplicates'],
        iterations=2
    )
    
    print("\nBenchmark complete!")


if __name__ == "__main__":
    main()
