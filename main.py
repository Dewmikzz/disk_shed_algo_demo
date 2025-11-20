"""
Main demonstration script for Disk Scheduling Algorithms
This script demonstrates various disk scheduling algorithms with detailed explanations.
"""

from disk_scheduling import FCFS, SSTF, SCAN, CSCAN, LOOK, CLOOK
from comparison import compare_algorithms, visualize_seek_sequence


def demo_with_example():
    """Demonstrate algorithms with a predefined example"""
    
    print("\n" + "="*70)
    print("DISK SCHEDULING ALGORITHMS - LEARNING DEMONSTRATION")
    print("="*70)
    print("\nThis program demonstrates various disk scheduling algorithms used in")
    print("operating systems to optimize disk I/O operations.")
    print("\n" + "="*70)
    
    # Example 1: Simple demonstration
    print("\n" + "="*70)
    print("EXAMPLE 1: Simple Request Sequence")
    print("="*70)
    
    requests1 = [98, 183, 37, 122, 14, 124, 65, 67]
    initial_head1 = 53
    
    print(f"\nScenario:")
    print(f"  - Disk tracks: 0 to 199")
    print(f"  - Initial head position: {initial_head1}")
    print(f"  - Request queue: {requests1}")
    
    # Run individual algorithms with explanations
    print("\n" + "-"*70)
    print("INDIVIDUAL ALGORITHM EXECUTION (Detailed Step-by-Step)")
    print("-"*70)
    
    fcfs = FCFS(requests1, initial_head1)
    fcfs.schedule()
    fcfs.print_results()
    
    sstf = SSTF(requests1, initial_head1)
    sstf.schedule()
    sstf.print_results()
    
    scan = SCAN(requests1, initial_head1, direction="right")
    scan.schedule()
    scan.print_results()
    
    cscan = CSCAN(requests1, initial_head1, direction="right")
    cscan.schedule()
    cscan.print_results()
    
    look = LOOK(requests1, initial_head1, direction="right")
    look.schedule()
    look.print_results()
    
    clook = CLOOK(requests1, initial_head1, direction="right")
    clook.schedule()
    clook.print_results()
    
    # Comparison
    print("\n" + "-"*70)
    print("COMPARISON OF ALL ALGORITHMS")
    print("-"*70)
    compare_algorithms(requests1, initial_head1)
    
    # Visualization
    visualize_seek_sequence("SSTF (Best for this example)", sstf.seek_sequence, initial_head1)


def demo_interactive():
    """Interactive demo where user can input their own requests"""
    
    print("\n" + "="*70)
    print("INTERACTIVE DISK SCHEDULING DEMO")
    print("="*70)
    
    try:
        # Get user input
        print("\nEnter disk requests (comma-separated numbers, e.g., 98,183,37,122,14):")
        user_input = input("Requests: ").strip()
        requests = [int(x.strip()) for x in user_input.split(',')]
        
        print("\nEnter initial head position (e.g., 53):")
        initial_head = int(input("Initial Head: ").strip())
        
        print("\nEnter disk size (default 200, meaning tracks 0-199):")
        disk_size_input = input("Disk Size (press Enter for default 200): ").strip()
        disk_size = int(disk_size_input) if disk_size_input else 200
        
        # Validate inputs
        if any(r < 0 or r >= disk_size for r in requests):
            print(f"[WARNING] Some requests are outside valid range [0, {disk_size-1}]")
        
        if initial_head < 0 or initial_head >= disk_size:
            print(f"[WARNING] Initial head position outside valid range [0, {disk_size-1}]")
        
        # Run comparison
        compare_algorithms(requests, initial_head, disk_size)
        
    except ValueError as e:
        print(f"\n[ERROR] Invalid input. Please enter numbers only.")
        print(f"   Details: {e}")
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user.")
    except Exception as e:
        print(f"\n[ERROR] Unexpected error: {e}")


def demo_multiple_scenarios():
    """Demonstrate with multiple different scenarios"""
    
    scenarios = [
        {
            "name": "Random Distribution",
            "requests": [98, 183, 37, 122, 14, 124, 65, 67],
            "initial_head": 53,
            "description": "Requests scattered across the disk"
        },
        {
            "name": "Concentrated Requests",
            "requests": [45, 46, 47, 48, 49, 50, 51],
            "initial_head": 44,
            "description": "Requests close together"
        },
        {
            "name": "Wide Distribution",
            "requests": [0, 50, 100, 150, 199],
            "initial_head": 75,
            "description": "Requests spread across entire disk"
        },
        {
            "name": "Sequential Pattern",
            "requests": [10, 30, 50, 70, 90, 110, 130],
            "initial_head": 5,
            "description": "Requests in increasing order"
        }
    ]
    
    print("\n" + "="*70)
    print("MULTIPLE SCENARIOS COMPARISON")
    print("="*70)
    
    for i, scenario in enumerate(scenarios, 1):
        print(f"\n{'='*70}")
        print(f"SCENARIO {i}: {scenario['name']}")
        print(f"Description: {scenario['description']}")
        print('='*70)
        
        results = compare_algorithms(
            scenario['requests'], 
            scenario['initial_head']
        )
        
        # Quick summary for this scenario
                print(f"\n[SUMMARY] Quick Summary for {scenario['name']}:")
        sorted_results = sorted(results.items(), key=lambda x: x[1]['total_seek_time'])
        for rank, (name, result) in enumerate(sorted_results[:3], 1):
            print(f"   {rank}. {name}: {result['total_seek_time']} seeks")


def main():
    """Main menu"""
    
    print("\n" + "="*70)
    print("DISK SCHEDULING ALGORITHMS - LEARNING TOOL")
    print("="*70)
    print("\nThis program helps you understand different disk scheduling algorithms")
    print("used in operating systems. It shows step-by-step execution and compares")
    print("their performance.")
    
    while True:
        print("\n" + "-"*70)
        print("MAIN MENU")
        print("-"*70)
        print("1. Run predefined example (with detailed explanations)")
        print("2. Run multiple scenarios comparison")
        print("3. Interactive mode (enter your own requests)")
        print("4. Exit")
        print("-"*70)
        
        try:
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == '1':
                demo_with_example()
            elif choice == '2':
                demo_multiple_scenarios()
            elif choice == '3':
                demo_interactive()
            elif choice == '4':
                print("\nThank you for using the Disk Scheduling Algorithms tool!")
                break
            else:
                print("[ERROR] Invalid choice. Please enter 1, 2, 3, or 4.")
        
        except KeyboardInterrupt:
            print("\n\nProgram interrupted by user. Goodbye!")
            break
        except Exception as e:
            print(f"\n[ERROR] An error occurred: {e}")


if __name__ == "__main__":
    main()

