"""
Visualization script for benchmark results.
Generates charts comparing Quick Sort and Merge Sort performance.
"""

import json
import os
import matplotlib.pyplot as plt
import numpy as np
from typing import Dict


def load_results(filepath: str) -> Dict:
    """Load benchmark results from JSON."""
    with open(filepath, 'r') as f:
        return json.load(f)


def plot_performance_by_dataset_type(results: Dict):
    """Create subplots showing performance across dataset types."""
    dataset_types = ['random', 'sorted', 'reverse_sorted', 'nearly_sorted', 'duplicates']
    sizes = sorted([int(s) for s in results.keys()])
    
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    fig.suptitle('Algorithm Performance Comparison by Dataset Type', fontsize=16, fontweight='bold')
    
    axes = axes.flatten()
    
    for idx, dataset_type in enumerate(dataset_types):
        ax = axes[idx]
        
        qs_times = []
        ms_times = []
        
        for size in sizes:
            qs_avg = results[str(size)][dataset_type]['quicksort']['avg_time_ms']
            ms_avg = results[str(size)][dataset_type]['mergesort']['avg_time_ms']
            qs_times.append(qs_avg)
            ms_times.append(ms_avg)
        
        ax.plot(sizes, qs_times, marker='o', label='Quick Sort', linewidth=2)
        ax.plot(sizes, ms_times, marker='s', label='Merge Sort', linewidth=2)
        ax.set_xlabel('Array Size')
        ax.set_ylabel('Time (ms)')
        ax.set_title(dataset_type.replace('_', ' ').title())
        ax.legend()
        ax.grid(True, alpha=0.3)
        ax.set_yscale('log')
    
    # Remove extra subplot
    fig.delaxes(axes[5])
    
    plt.tight_layout()
    return fig


def plot_algorithm_comparison(results: Dict):
    """Create bar charts comparing algorithms across dataset types."""
    sizes = sorted([int(s) for s in results.keys()])
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Quick Sort vs Merge Sort: Comparative Analysis', fontsize=16, fontweight='bold')
    axes = axes.flatten()
    
    dataset_types = ['random', 'sorted', 'reverse_sorted', 'nearly_sorted', 'duplicates']
    
    for idx, size in enumerate(sizes):
        ax = axes[idx]
        
        qs_times = []
        ms_times = []
        labels = []
        
        for dataset_type in dataset_types:
            qs_avg = results[str(size)][dataset_type]['quicksort']['avg_time_ms']
            ms_avg = results[str(size)][dataset_type]['mergesort']['avg_time_ms']
            qs_times.append(qs_avg)
            ms_times.append(ms_avg)
            labels.append(dataset_type.replace('_', '\n').title())
        
        x = np.arange(len(labels))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, qs_times, width, label='Quick Sort', alpha=0.8)
        bars2 = ax.bar(x + width/2, ms_times, width, label='Merge Sort', alpha=0.8)
        
        ax.set_ylabel('Time (ms)')
        ax.set_title(f'Array Size: {size}')
        ax.set_xticks(x)
        ax.set_xticklabels(labels, fontsize=9)
        ax.legend()
        ax.set_yscale('log')
        ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    return fig


def plot_scalability(results: Dict):
    """Plot scalability: execution time vs array size."""
    dataset_types = ['random', 'sorted', 'reverse_sorted', 'nearly_sorted', 'duplicates']
    sizes = sorted([int(s) for s in results.keys()])
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle('Scalability Analysis', fontsize=16, fontweight='bold')
    
    # Quick Sort Scalability
    ax = axes[0]
    for dataset_type in dataset_types:
        times = []
        for size in sizes:
            times.append(results[str(size)][dataset_type]['quicksort']['avg_time_ms'])
        ax.plot(sizes, times, marker='o', label=dataset_type.replace('_', ' ').title(), linewidth=2)
    
    ax.set_xlabel('Array Size')
    ax.set_ylabel('Time (ms)')
    ax.set_title('Quick Sort Scalability')
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.set_yscale('log')
    
    # Merge Sort Scalability
    ax = axes[1]
    for dataset_type in dataset_types:
        times = []
        for size in sizes:
            times.append(results[str(size)][dataset_type]['mergesort']['avg_time_ms'])
        ax.plot(sizes, times, marker='s', label=dataset_type.replace('_', ' ').title(), linewidth=2)
    
    ax.set_xlabel('Array Size')
    ax.set_ylabel('Time (ms)')
    ax.set_title('Merge Sort Scalability')
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.set_yscale('log')
    
    plt.tight_layout()
    return fig


def plot_performance_ratio(results: Dict):
    """Plot the ratio of Merge Sort to Quick Sort performance."""
    dataset_types = ['random', 'sorted', 'reverse_sorted', 'nearly_sorted', 'duplicates']
    sizes = sorted([int(s) for s in results.keys()])
    
    fig, ax = plt.subplots(figsize=(12, 7))
    
    for dataset_type in dataset_types:
        ratios = []
        for size in sizes:
            qs_avg = results[str(size)][dataset_type]['quicksort']['avg_time_ms']
            ms_avg = results[str(size)][dataset_type]['mergesort']['avg_time_ms']
            # Avoid division by zero
            ratio = ms_avg / qs_avg if qs_avg > 0 else 0
            ratios.append(ratio)
        
        ax.plot(sizes, ratios, marker='o', label=dataset_type.replace('_', ' ').title(), linewidth=2)
    
    ax.axhline(y=1, color='red', linestyle='--', label='Equal Performance', linewidth=1)
    ax.set_xlabel('Array Size', fontsize=12)
    ax.set_ylabel('Merge Sort Time / Quick Sort Time', fontsize=12)
    ax.set_title('Performance Ratio Analysis\n(Higher = Quick Sort Better, Lower = Merge Sort Better)', 
                 fontsize=14, fontweight='bold')
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.set_yscale('log')
    
    plt.tight_layout()
    return fig


def main():
    """Generate all visualizations."""
    results_file = 'results/benchmark_results.json'
    
    if not os.path.exists(results_file):
        print(f"Error: {results_file} not found. Run performance_test.py first.")
        return
    
    print("Loading results...")
    results = load_results(results_file)
    
    print("Generating visualizations...")
    
    # Create visualizations
    fig1 = plot_performance_by_dataset_type(results)
    fig1.savefig('results/performance_by_dataset_type.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: performance_by_dataset_type.png")
    
    fig2 = plot_algorithm_comparison(results)
    fig2.savefig('results/algorithm_comparison.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: algorithm_comparison.png")
    
    fig3 = plot_scalability(results)
    fig3.savefig('results/scalability_analysis.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: scalability_analysis.png")
    
    fig4 = plot_performance_ratio(results)
    fig4.savefig('results/performance_ratio.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: performance_ratio.png")
    
    print("\nAll visualizations generated successfully!")
    print("Charts saved in: results/")


if __name__ == "__main__":
    main()
