# Quick Start Guide

## 🚀 Getting Started in 3 Steps

### Step 1: Run the Program
```bash
python main.py
```

### Step 2: Choose an Option
- **Option 1**: Run predefined example with detailed step-by-step explanations
- **Option 2**: Compare multiple scenarios (random, concentrated, wide distribution)
- **Option 3**: Interactive mode - enter your own disk requests

### Step 3: Learn!
Watch how different algorithms:
- Select which request to serve next
- Calculate seek times
- Build seek sequences
- Compare performance

## 📝 Example Usage

### Basic Example
```python
from disk_scheduling import SSTF

requests = [98, 183, 37, 122, 14, 124, 65, 67]
initial_head = 53

sstf = SSTF(requests, initial_head)
sstf.schedule()
sstf.print_results()
```

### Compare All Algorithms
```python
from comparison import compare_algorithms

requests = [98, 183, 37, 122, 14, 124, 65, 67]
initial_head = 53

compare_algorithms(requests, initial_head)
```

## 🎓 What You'll Learn

1. **FCFS**: Simple, no optimization
2. **SSTF**: Greedy, picks closest request
3. **SCAN**: Elevator algorithm, prevents starvation
4. **C-SCAN**: Circular version for uniform wait times
5. **LOOK**: Efficient version of SCAN
6. **C-LOOK**: Best balance of efficiency and fairness

## 💡 Tips

- Start with Option 1 to see detailed explanations
- Try Option 3 with your own numbers
- Compare results to understand trade-offs
- Read the in-program explanations carefully

---

**Happy Learning!** 🎯

