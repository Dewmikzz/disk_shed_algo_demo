"""
Disk Scheduling Algorithms Implementation
This module implements various disk scheduling algorithms with detailed explanations.
"""

from typing import List, Tuple
import copy


class DiskScheduler:
    """Base class for disk scheduling algorithms"""
    
    def __init__(self, requests: List[int], initial_head: int, disk_size: int = 200):
        """
        Initialize the disk scheduler.
        
        Args:
            requests: List of disk track requests
            initial_head: Starting position of the disk head
            disk_size: Total number of disk tracks (default: 0-199)
        """
        self.requests = copy.deepcopy(requests)
        self.initial_head = initial_head
        self.disk_size = disk_size
        self.seek_sequence = []
        self.total_seek_time = 0
        self.algorithm_name = ""
        
    def calculate_seek_time(self, from_track: int, to_track: int) -> int:
        """Calculate seek time between two tracks"""
        return abs(from_track - to_track)
    
    def schedule(self):
        """Override this method in subclasses"""
        raise NotImplementedError("Subclass must implement schedule method")
    
    def print_results(self):
        """Print detailed results and explanation"""
        print("\n" + "="*70)
        print(f"{self.algorithm_name.upper()} ALGORITHM RESULTS")
        print("="*70)
        print(f"Initial Head Position: {self.initial_head}")
        print(f"Disk Requests: {self.requests}")
        print(f"\nSeek Sequence:")
        
        current = self.initial_head
        for i, track in enumerate(self.seek_sequence):
            seek_time = self.calculate_seek_time(current, track)
            print(f"  Step {i+1}: Move from {current:3d} -> {track:3d} (Seek Time: {seek_time})")
            current = track
        
        print(f"\nTotal Seek Time: {self.total_seek_time}")
        print(f"Average Seek Time: {self.total_seek_time / len(self.seek_sequence):.2f}" if self.seek_sequence else "N/A")
        print("="*70)


class FCFS(DiskScheduler):
    """
    First Come First Served (FCFS) Algorithm
    
    Explanation:
    - Simplest disk scheduling algorithm
    - Processes requests in the order they arrive
    - No optimization, just serves requests sequentially
    - Can have high seek times if requests are far apart
    """
    
    def __init__(self, requests: List[int], initial_head: int, disk_size: int = 200):
        super().__init__(requests, initial_head, disk_size)
        self.algorithm_name = "FCFS (First Come First Served)"
    
    def schedule(self):
        """Execute FCFS algorithm"""
        current_head = self.initial_head
        
        print(f"\n[*] {self.algorithm_name}")
        print("   Strategy: Process requests in the order they arrive")
        print(f"   Starting at track {current_head}\n")
        
        for i, request in enumerate(self.requests):
            seek_time = self.calculate_seek_time(current_head, request)
            self.seek_sequence.append(request)
            self.total_seek_time += seek_time
            
            print(f"   Request {i+1}: Move to track {request:3d} (Seek: {seek_time}, Total: {self.total_seek_time})")
            current_head = request
        
        return self.seek_sequence, self.total_seek_time


class SSTF(DiskScheduler):
    """
    Shortest Seek Time First (SSTF) Algorithm
    
    Explanation:
    - Selects the request closest to current head position
    - Minimizes immediate seek time
    - Can cause starvation for distant requests
    - Better than FCFS but not optimal overall
    """
    
    def __init__(self, requests: List[int], initial_head: int, disk_size: int = 200):
        super().__init__(requests, initial_head, disk_size)
        self.algorithm_name = "SSTF (Shortest Seek Time First)"
    
    def schedule(self):
        """Execute SSTF algorithm"""
        current_head = self.initial_head
        remaining_requests = self.requests.copy()
        
        print(f"\n[*] {self.algorithm_name}")
        print("   Strategy: Always select the request closest to current head position")
        print(f"   Starting at track {current_head}\n")
        
        step = 1
        while remaining_requests:
            # Find the closest request
            closest_request = min(remaining_requests, 
                                key=lambda x: abs(x - current_head))
            seek_time = self.calculate_seek_time(current_head, closest_request)
            
            self.seek_sequence.append(closest_request)
            self.total_seek_time += seek_time
            
            print(f"   Step {step}: Among {remaining_requests}, closest is {closest_request}")
            print(f"             Move {current_head} -> {closest_request} (Seek: {seek_time}, Total: {self.total_seek_time})")
            
            remaining_requests.remove(closest_request)
            current_head = closest_request
            step += 1
        
        return self.seek_sequence, self.total_seek_time


class SCAN(DiskScheduler):
    """
    SCAN Algorithm (Elevator Algorithm)
    
    Explanation:
    - Disk arm moves in one direction, servicing all requests
    - When it reaches one end, reverses direction
    - Similar to an elevator - goes up servicing requests, then down
    - Better performance than SSTF, prevents starvation
    """
    
    def __init__(self, requests: List[int], initial_head: int, disk_size: int = 200, direction: str = "right"):
        super().__init__(requests, initial_head, disk_size)
        self.direction = direction  # "left" or "right"
        self.algorithm_name = "SCAN (Elevator Algorithm)"
    
    def schedule(self):
        """Execute SCAN algorithm"""
        current_head = self.initial_head
        remaining_requests = self.requests.copy()
        
        print(f"\n[*] {self.algorithm_name}")
        print(f"   Strategy: Move in one direction (current: {self.direction}), service all requests")
        print(f"   When reaching end, reverse direction")
        print(f"   Starting at track {current_head}\n")
        
        # Determine initial direction
        if self.direction == "right":
            # Move towards higher track numbers
            direction_multiplier = 1
        else:
            # Move towards lower track numbers
            direction_multiplier = -1
        
        first_pass = True
        
        while remaining_requests:
            # Sort requests based on direction
            if direction_multiplier > 0:
                # Moving right - get requests >= current_head
                requests_ahead = [r for r in remaining_requests if r >= current_head]
                if requests_ahead:
                    next_request = min(requests_ahead)
                else:
                    # No requests ahead, move to end and reverse
                    seek_time = self.calculate_seek_time(current_head, self.disk_size - 1)
                    self.total_seek_time += seek_time
                    if first_pass or current_head != self.disk_size - 1:
                        print(f"   Step: Move to end {self.disk_size - 1} (Seek: {seek_time}, Total: {self.total_seek_time})")
                    current_head = self.disk_size - 1
                    direction_multiplier = -1
                    first_pass = False
                    continue
            else:
                # Moving left - get requests <= current_head
                requests_behind = [r for r in remaining_requests if r <= current_head]
                if requests_behind:
                    next_request = max(requests_behind)
                else:
                    # No requests behind, move to start and reverse
                    seek_time = self.calculate_seek_time(current_head, 0)
                    self.total_seek_time += seek_time
                    if first_pass or current_head != 0:
                        print(f"   Step: Move to start 0 (Seek: {seek_time}, Total: {self.total_seek_time})")
                    current_head = 0
                    direction_multiplier = 1
                    first_pass = False
                    continue
            
            seek_time = self.calculate_seek_time(current_head, next_request)
            self.seek_sequence.append(next_request)
            self.total_seek_time += seek_time
            
            print(f"   Step: Move {current_head} -> {next_request} (Seek: {seek_time}, Total: {self.total_seek_time}, Direction: {'->' if direction_multiplier > 0 else '<-'})")
            
            remaining_requests.remove(next_request)
            current_head = next_request
            first_pass = False
        
        return self.seek_sequence, self.total_seek_time


class CSCAN(DiskScheduler):
    """
    C-SCAN (Circular SCAN) Algorithm
    
    Explanation:
    - Similar to SCAN but only services in one direction
    - When reaching end, jumps to the beginning without servicing
    - Treats disk as circular list
    - More uniform wait times than SCAN
    """
    
    def __init__(self, requests: List[int], initial_head: int, disk_size: int = 200, direction: str = "right"):
        super().__init__(requests, initial_head, disk_size)
        self.direction = direction
        self.algorithm_name = "C-SCAN (Circular SCAN)"
    
    def schedule(self):
        """Execute C-SCAN algorithm"""
        current_head = self.initial_head
        remaining_requests = self.requests.copy()
        
        print(f"\n[*] {self.algorithm_name}")
        print(f"   Strategy: Always move in one direction ({self.direction})")
        print(f"   When reaching end, jump to start and continue")
        print(f"   Starting at track {current_head}\n")
        
        if self.direction == "right":
            direction_multiplier = 1
        else:
            direction_multiplier = -1
        
        first_round = True
        
        while remaining_requests:
            if direction_multiplier > 0:
                # Moving right
                requests_ahead = [r for r in remaining_requests if r >= current_head]
                if requests_ahead:
                    next_request = min(requests_ahead)
                    seek_time = self.calculate_seek_time(current_head, next_request)
                    self.seek_sequence.append(next_request)
                    self.total_seek_time += seek_time
                    
                    print(f"   Step: Move {current_head} -> {next_request} (Seek: {seek_time}, Total: {self.total_seek_time})")
                    
                    remaining_requests.remove(next_request)
                    current_head = next_request
                else:
                    # Jump to start
                    if first_round:
                        seek_time = self.calculate_seek_time(current_head, self.disk_size - 1)
                        self.total_seek_time += seek_time
                        print(f"   Step: Move to end {self.disk_size - 1} (Seek: {seek_time}, Total: {self.total_seek_time})")
                        current_head = self.disk_size - 1
                        seek_time = self.calculate_seek_time(current_head, 0)
                        self.total_seek_time += seek_time
                        print(f"   Step: Jump to start 0 (Seek: {seek_time}, Total: {self.total_seek_time})")
                        current_head = 0
                        first_round = False
                    else:
                        break
            else:
                # Moving left (similar logic reversed)
                requests_behind = [r for r in remaining_requests if r <= current_head]
                if requests_behind:
                    next_request = max(requests_behind)
                    seek_time = self.calculate_seek_time(current_head, next_request)
                    self.seek_sequence.append(next_request)
                    self.total_seek_time += seek_time
                    
                    print(f"   Step: Move {current_head} -> {next_request} (Seek: {seek_time}, Total: {self.total_seek_time})")
                    
                    remaining_requests.remove(next_request)
                    current_head = next_request
                else:
                    # Jump to end
                    if first_round:
                        seek_time = self.calculate_seek_time(current_head, 0)
                        self.total_seek_time += seek_time
                        print(f"   Step: Move to start 0 (Seek: {seek_time}, Total: {self.total_seek_time})")
                        current_head = 0
                        seek_time = self.calculate_seek_time(current_head, self.disk_size - 1)
                        self.total_seek_time += seek_time
                        print(f"   Step: Jump to end {self.disk_size - 1} (Seek: {seek_time}, Total: {self.total_seek_time})")
                        current_head = self.disk_size - 1
                        first_round = False
                    else:
                        break
        
        return self.seek_sequence, self.total_seek_time


class LOOK(DiskScheduler):
    """
    LOOK Algorithm
    
    Explanation:
    - Similar to SCAN but doesn't go to the very end
    - Reverses direction when no more requests in current direction
    - More efficient than SCAN (less wasted movement)
    """
    
    def __init__(self, requests: List[int], initial_head: int, disk_size: int = 200, direction: str = "right"):
        super().__init__(requests, initial_head, disk_size)
        self.direction = direction
        self.algorithm_name = "LOOK"
    
    def schedule(self):
        """Execute LOOK algorithm"""
        current_head = self.initial_head
        remaining_requests = self.requests.copy()
        
        print(f"\n[*] {self.algorithm_name}")
        print(f"   Strategy: Move in one direction, reverse when no more requests ahead")
        print(f"   Unlike SCAN, doesn't go to disk ends unnecessarily")
        print(f"   Starting at track {current_head}\n")
        
        if self.direction == "right":
            direction_multiplier = 1
        else:
            direction_multiplier = -1
        
        while remaining_requests:
            if direction_multiplier > 0:
                # Moving right
                requests_ahead = [r for r in remaining_requests if r >= current_head]
                if requests_ahead:
                    next_request = min(requests_ahead)
                else:
                    # Reverse direction
                    direction_multiplier = -1
                    continue
            else:
                # Moving left
                requests_behind = [r for r in remaining_requests if r <= current_head]
                if requests_behind:
                    next_request = max(requests_behind)
                else:
                    # Reverse direction
                    direction_multiplier = 1
                    continue
            
            seek_time = self.calculate_seek_time(current_head, next_request)
            self.seek_sequence.append(next_request)
            self.total_seek_time += seek_time
            
            print(f"   Step: Move {current_head} -> {next_request} (Seek: {seek_time}, Total: {self.total_seek_time}, Direction: {'->' if direction_multiplier > 0 else '<-'})")
            
            remaining_requests.remove(next_request)
            current_head = next_request
        
        return self.seek_sequence, self.total_seek_time


class CLOOK(DiskScheduler):
    """
    C-LOOK Algorithm
    
    Explanation:
    - Combination of C-SCAN and LOOK
    - Moves in one direction, jumps back when no more requests
    - More efficient than C-SCAN
    """
    
    def __init__(self, requests: List[int], initial_head: int, disk_size: int = 200, direction: str = "right"):
        super().__init__(requests, initial_head, disk_size)
        self.direction = direction
        self.algorithm_name = "C-LOOK"
    
    def schedule(self):
        """Execute C-LOOK algorithm"""
        current_head = self.initial_head
        remaining_requests = self.requests.copy()
        
        print(f"\n[*] {self.algorithm_name}")
        print(f"   Strategy: Move in one direction, jump back to first request when done")
        print(f"   Combination of C-SCAN efficiency with LOOK optimization")
        print(f"   Starting at track {current_head}\n")
        
        if self.direction == "right":
            direction_multiplier = 1
        else:
            direction_multiplier = -1
        
        first_round = True
        
        while remaining_requests:
            if direction_multiplier > 0:
                # Moving right
                requests_ahead = [r for r in remaining_requests if r >= current_head]
                if requests_ahead:
                    next_request = min(requests_ahead)
                    seek_time = self.calculate_seek_time(current_head, next_request)
                    self.seek_sequence.append(next_request)
                    self.total_seek_time += seek_time
                    
                    print(f"   Step: Move {current_head} -> {next_request} (Seek: {seek_time}, Total: {self.total_seek_time})")
                    
                    remaining_requests.remove(next_request)
                    current_head = next_request
                else:
                    # Jump to first remaining request
                    if remaining_requests and first_round:
                        first_request = min(remaining_requests)
                        seek_time = self.calculate_seek_time(current_head, first_request)
                        self.total_seek_time += seek_time
                        print(f"   Step: Jump back to first request {first_request} (Seek: {seek_time}, Total: {self.total_seek_time})")
                        current_head = first_request
                        first_round = False
                    else:
                        break
            else:
                # Moving left (similar logic)
                requests_behind = [r for r in remaining_requests if r <= current_head]
                if requests_behind:
                    next_request = max(requests_behind)
                    seek_time = self.calculate_seek_time(current_head, next_request)
                    self.seek_sequence.append(next_request)
                    self.total_seek_time += seek_time
                    
                    print(f"   Step: Move {current_head} -> {next_request} (Seek: {seek_time}, Total: {self.total_seek_time})")
                    
                    remaining_requests.remove(next_request)
                    current_head = next_request
                else:
                    # Jump to last remaining request
                    if remaining_requests and first_round:
                        last_request = max(remaining_requests)
                        seek_time = self.calculate_seek_time(current_head, last_request)
                        self.total_seek_time += seek_time
                        print(f"   Step: Jump back to last request {last_request} (Seek: {seek_time}, Total: {self.total_seek_time})")
                        current_head = last_request
                        first_round = False
                    else:
                        break
        
        return self.seek_sequence, self.total_seek_time

