# Disk Scheduling Algorithms - Learning Tool

A comprehensive Python project to understand and compare different disk scheduling algorithms used in operating systems.

## 📚 Overview

This project implements and demonstrates various disk scheduling algorithms with detailed step-by-step explanations. It's designed for learning purposes to help understand how operating systems optimize disk I/O operations.

## 🎯 Features

- **6 Disk Scheduling Algorithms Implemented:**
  - **FCFS** (First Come First Served)
  - **SSTF** (Shortest Seek Time First)
  - **SCAN** (Elevator Algorithm)
  - **C-SCAN** (Circular SCAN)
  - **LOOK**
  - **C-LOOK**

- **Educational Features:**
  - Detailed step-by-step execution explanations
  - Performance comparison between algorithms
  - Multiple demonstration scenarios
  - Interactive mode for custom input
  - ASCII visualizations of seek sequences

## 📋 Prerequisites

- Python 3.6 or higher
- No external dependencies required (uses only Python standard library)

## 🚀 Quick Start

1. **Clone or download this project**

2. **Run the main program:**
   ```bash
   python main.py
   ```

3. **Choose from the menu:**
   - Option 1: Run predefined example with detailed explanations
   - Option 2: Compare multiple scenarios
   - Option 3: Interactive mode (enter your own requests)

## 📖 Understanding the Algorithms

### FCFS (First Come First Served)
- **Strategy:** Processes requests in the order they arrive
- **Pros:** Simple, fair (no starvation)
- **Cons:** No optimization, can have high seek times
- **Use Case:** Baseline algorithm, simple systems

### SSTF (Shortest Seek Time First)
- **Strategy:** Always selects the request closest to current head position
- **Pros:** Better performance than FCFS, minimizes immediate seek time
- **Cons:** Can cause starvation for distant requests
- **Use Case:** When immediate performance matters more than fairness

### SCAN (Elevator Algorithm)
- **Strategy:** Moves in one direction, services all requests, reverses at disk ends
- **Pros:** Prevents starvation, good average response time
- **Cons:** May service requests at ends later
- **Use Case:** General-purpose disk scheduling

### C-SCAN (Circular SCAN)
- **Strategy:** Moves in one direction, jumps back to start without servicing
- **Pros:** More uniform wait times than SCAN
- **Cons:** Still moves to disk ends unnecessarily
- **Use Case:** Systems with many requests, uniform access patterns

### LOOK
- **Strategy:** Similar to SCAN but reverses when no more requests ahead
- **Pros:** More efficient than SCAN (less wasted movement)
- **Cons:** Slightly more complex implementation
- **Use Case:** Better alternative to SCAN in most cases

### C-LOOK
- **Strategy:** Combination of C-SCAN and LOOK
- **Pros:** Most efficient variant, uniform wait times
- **Cons:** Most complex implementation
- **Use Case:** Optimal choice for most modern systems

## 📁 Project Structure

```
os_sim/
│
├── disk_scheduling.py    # Core algorithm implementations
├── comparison.py         # Comparison and visualization utilities
├── main.py              # Main demonstration script
├── requirements.txt     # Project dependencies
└── README.md           # This file
```

## 💻 Usage Examples

### Example 1: Running Individual Algorithm

```python
from disk_scheduling import SSTF

requests = [98, 183, 37, 122, 14, 124, 65, 67]
initial_head = 53

sstf = SSTF(requests, initial_head)
sstf.schedule()
sstf.print_results()
```

### Example 2: Comparing All Algorithms

```python
from comparison import compare_algorithms

requests = [98, 183, 37, 122, 14, 124, 65, 67]
initial_head = 53

results = compare_algorithms(requests, initial_head)
```

### Example 3: Custom Parameters

```python
from disk_scheduling import SCAN

requests = [10, 20, 30, 40, 50]
initial_head = 25
disk_size = 100  # Tracks 0-99
direction = "right"  # or "left"

scan = SCAN(requests, initial_head, disk_size, direction)
scan.schedule()
scan.print_results()
```

## 📊 Sample Output

```
======================================================================
DISK SCHEDULING ALGORITHMS COMPARISON
======================================================================
Requests: [98, 183, 37, 122, 14, 124, 65, 67]
Initial Head Position: 53
Disk Size: 0 to 199
======================================================================

======================================================================
Running SSTF Algorithm...
======================================================================

📋 SSTF (Shortest Seek Time First)
   Strategy: Always select the request closest to current head position
   Starting at track 53

   Step 1: Among [98, 183, 37, 122, 14, 124, 65, 67], closest is 65
             Move 53 → 65 (Seek: 12, Total: 12)
   ...

======================================================================
COMPARISON SUMMARY
======================================================================

Algorithm    Total Seek Time   Avg Seek Time       Rank    
----------------------------------------------------------------------
SSTF         236               29.50               1       
LOOK         322               40.25               2       
...
```

## 🎓 Learning Objectives

By using this tool, you will:

1. **Understand** how different disk scheduling algorithms work
2. **Compare** performance metrics (total seek time, average seek time)
3. **Visualize** seek sequences step-by-step
4. **Learn** when to use which algorithm based on characteristics
5. **Experiment** with different request patterns and initial positions

## 🔍 Key Concepts Explained

### Seek Time
- The time it takes for the disk head to move from one track to another
- Measured as the absolute difference between track numbers
- Example: Moving from track 10 to track 50 = 40 seek time units

### Starvation
- When a request is continuously delayed because other requests are prioritized
- SSTF can cause starvation for distant requests
- SCAN and LOOK prevent starvation

### Direction
- Algorithms like SCAN, C-SCAN, LOOK, and C-LOOK move in a specific direction
- "Right" means moving towards higher track numbers
- "Left" means moving towards lower track numbers

## 🤝 Contributing

This is an educational project. Feel free to:
- Add more algorithms (e.g., F-SCAN, N-Step-SCAN)
- Improve visualizations
- Add performance graphs
- Enhance documentation

## 📝 License

This project is for educational purposes. Feel free to use and modify as needed.

## 🙏 Acknowledgments

This project is inspired by operating systems courses and textbooks that teach disk scheduling algorithms. The implementations follow standard algorithm descriptions from OS textbooks.

## ❓ FAQ

**Q: Why do different algorithms give different results?**
A: Each algorithm uses a different strategy for selecting the next request. Some prioritize immediate efficiency (SSTF), while others prioritize fairness (SCAN, LOOK).

**Q: Which algorithm is the best?**
A: It depends on the use case. C-LOOK is generally the best balance of efficiency and fairness, but specific scenarios may favor other algorithms.

**Q: Can I use this in a real system?**
A: This is primarily for learning. Real operating systems use more sophisticated implementations with additional optimizations.

---

**Happy Learning! 🚀**

