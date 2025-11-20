"""
Comparison and Visualization Module for Disk Scheduling Algorithms
"""

from typing import List, Dict
from disk_scheduling import (
    FCFS, SSTF, SCAN, CSCAN, LOOK, CLOOK
)


def compare_algorithms(requests: List[int], initial_head: int, disk_size: int = 200):
    """
    Compare all disk scheduling algorithms and display results.
    
    Args:
        requests: List of disk track requests
        initial_head: Starting position of disk head
        disk_size: Total number of disk tracks
    """
    
    algorithms = {
        "FCFS": FCFS(requests, initial_head, disk_size),
        "SSTF": SSTF(requests, initial_head, disk_size),
        "SCAN": SCAN(requests, initial_head, disk_size, direction="right"),
        "C-SCAN": CSCAN(requests, initial_head, disk_size, direction="right"),
        "LOOK": LOOK(requests, initial_head, disk_size, direction="right"),
        "C-LOOK": CLOOK(requests, initial_head, disk_size, direction="right"),
    }
    
    results = {}
    
    print("\n" + "="*70)
    print("DISK SCHEDULING ALGORITHMS COMPARISON")
    print("="*70)
    print(f"Requests: {requests}")
    print(f"Initial Head Position: {initial_head}")
    print(f"Disk Size: 0 to {disk_size - 1}")
    print("="*70)
    
    # Run each algorithm
    for name, scheduler in algorithms.items():
        print(f"\n{'='*70}")
        print(f"Running {name} Algorithm...")
        print('='*70)
        scheduler.schedule()
        scheduler.print_results()
        results[name] = {
            'total_seek_time': scheduler.total_seek_time,
            'seek_sequence': scheduler.seek_sequence,
            'average_seek_time': scheduler.total_seek_time / len(scheduler.seek_sequence) if scheduler.seek_sequence else 0
        }
    
    # Display comparison table
    print("\n" + "="*70)
    print("COMPARISON SUMMARY")
    print("="*70)
    
    # Sort by total seek time
    sorted_results = sorted(results.items(), key=lambda x: x[1]['total_seek_time'])
    
    print(f"\n{'Algorithm':<12} {'Total Seek Time':<18} {'Avg Seek Time':<18} {'Rank':<8}")
    print("-" * 70)
    
    for rank, (name, result) in enumerate(sorted_results, 1):
        print(f"{name:<12} {result['total_seek_time']:<18} {result['average_seek_time']:<18.2f} {rank:<8}")
    
    # Best algorithm
    best_algorithm, best_result = sorted_results[0]
    print("\n" + "="*70)
    print(f"[BEST] BEST ALGORITHM: {best_algorithm}")
    print(f"   Total Seek Time: {best_result['total_seek_time']}")
    print(f"   Average Seek Time: {best_result['average_seek_time']:.2f}")
    print(f"   Seek Sequence: {' -> '.join(map(str, best_result['seek_sequence']))}")
    print("="*70)
    
    # Algorithm explanations
    print("\n" + "="*70)
    print("ALGORITHM CHARACTERISTICS")
    print("="*70)
    print("""
    FCFS (First Come First Served):
    • Simplest algorithm, no optimization
    • Processes requests in arrival order
    • Can have high seek times
    • No starvation (fair)
    
    SSTF (Shortest Seek Time First):
    • Greedy approach - always picks closest request
    • Better performance than FCFS
    • Can cause starvation for distant requests
    • Not always optimal
    
    SCAN (Elevator Algorithm):
    • Moves in one direction, services all requests
    • Reverses direction at disk ends
    • Prevents starvation
    • Better average response time than SSTF
    
    C-SCAN (Circular SCAN):
    • Moves in one direction only
    • Jumps back to start without servicing
    • More uniform wait times than SCAN
    • Good for systems with many requests
    
    LOOK:
    • Similar to SCAN but more efficient
    • Reverses when no more requests ahead
    • Doesn't waste time going to disk ends
    • Better than SCAN in most cases
    
    C-LOOK:
    • Combination of C-SCAN and LOOK
    • Jumps back to first request when done
    • Most efficient variant
    • Best for uniform request distribution
    """)
    print("="*70)
    
    return results


def visualize_seek_sequence(name: str, seek_sequence: List[int], initial_head: int, disk_size: int = 200):
    """
    Create a simple ASCII visualization of the seek sequence.
    
    Args:
        name: Algorithm name
        seek_sequence: List of tracks visited
        initial_head: Starting position
        disk_size: Total disk size
    """
    print(f"\n{'='*70}")
    print(f"VISUALIZATION: {name} Seek Sequence")
    print('='*70)
    
    # Scale visualization to fit in reasonable width
    display_width = 60
    scale = disk_size / display_width
    
    print(f"\nTrack positions (scaled from 0 to {disk_size - 1}):")
    print("-" * display_width)
    
    # Create a visual representation
    all_positions = [initial_head] + seek_sequence
    for i in range(len(all_positions) - 1):
        from_pos = int(all_positions[i] / scale)
        to_pos = int(all_positions[i + 1] / scale)
        
        line = [' '] * display_width
        
        # Mark positions
        if from_pos < display_width:
            line[from_pos] = '●'
        if to_pos < display_width:
            line[to_pos] = '●'
        
        # Draw movement
        if from_pos < to_pos:
            for j in range(from_pos + 1, min(to_pos, display_width)):
                line[j] = '>'
        elif from_pos > to_pos:
            for j in range(to_pos + 1, min(from_pos, display_width)):
                line[j] = '<'
        
        print(f"Step {i+1:2d}: Track {all_positions[i]:3d} -> {all_positions[i+1]:3d}  {''.join(line)}")
    
    print("-" * display_width)
    print("="*70)

