"""
Quick demo script to run a predefined example without interactive input
"""

from comparison import compare_algorithms

if __name__ == "__main__":
    # Example from the program
    requests = [98, 183, 37, 122, 14, 124, 65, 67]
    initial_head = 53
    
    print("\n" + "="*70)
    print("DISK SCHEDULING ALGORITHMS - AUTOMATED DEMO")
    print("="*70)
    print(f"\nDemonstrating with:")
    print(f"  Requests: {requests}")
    print(f"  Initial Head Position: {initial_head}")
    print(f"  Disk Size: 0 to 199")
    print("="*70)
    
    compare_algorithms(requests, initial_head)

