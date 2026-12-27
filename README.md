
# Cache Simulator Project

**GitHub Repository:** https://github.com/zelpy/Cache-simulator-project

## 1. Project Overview

This project implements a configurable cache memory simulator using Python.

It simulates how a cache handles memory accesses and calculates cache hits, misses, hit rate, and miss rate.

The simulator supports different cache capacities, block sizes, associativity configurations, and replacement policies.

## 2. Project Features

- Direct-mapped cache
- Set-associative cache (2-way, 4-way, and 8-way)
- Fully associative cache
- LRU replacement policy
- FIFO replacement policy
- Random replacement policy
- Configurable cache capacity and block size
- Read and write memory operations
- Cache hit and miss statistics
- Workload trace generation
- CSV-based experiment results
- Performance graphs and comparisons

## 3. Technologies Used

- Python
- CSV
- Matplotlib
- Virtual Environment (venv)

## 4. Project Structure

```text
Cache_Simulator_Project/
│
├── cache/
│   ├── __init__.py
│   └── cache_simulator.py
│
├── workloads/
│   ├── __init__.py
│   ├── array_traversal.py
│   ├── linked_list.py
│   ├── matrix_multiplication.py
│   └── search.py
│
├── traces/
│   ├── array_100.txt
│   ├── array_1000.txt
│   ├── matrix_ijk_8.txt
│   ├── matrix_ikj_8.txt
│   ├── matrix_ijk_16.txt
│   ├── matrix_ikj_16.txt
│   ├── linked_list_100.txt
│   ├── linked_list_1000.txt
│   ├── linear_search_100.txt
│   ├── linear_search_1000.txt
│   ├── binary_search_100.txt
│   ├── binary_search_1000.txt
│   └── larger traces created by large_inputs.py
│
├── results/
│   ├── cache_experiments.csv
│   ├── controlled_results.csv
│   ├── large_input_results.csv
│   └── graphs and analysis files
│
├── main.py
├── test_cache.py
├── test_all_workloads.py
├── test_associativity.py
├── test_replacement.py
├── run_experiments.py
├── controlled_experiments.py
├── large_inputs.py
├── analyze_results.py
├── compare_configurations.py
├── generate_graphs.py
├── generate_controlled_graphs.py
├── generate_report_graphs.py
├── README.md
└── requirements.txt
```

## 5. Workloads

Three types of workloads are implemented:

1. Matrix Multiplication (IJK and IKJ loop orders)
2. Array vs. Linked List Traversal
3. Linear vs. Binary Search (same sorted array and same search targets)

Each workload is tested using two input sizes in the main experiments. An extra experiment (`large_inputs.py`) uses larger inputs: 64x64 matrices and 50,000 elements.

The workload programs generate memory access traces, which are then processed by the cache simulator.

## 6. Cache Configuration

The simulator supports:

- Cache capacities: 256, 512, and 1024 bytes
- Block sizes: 16, 32, and 64 bytes
- Associativity: Direct, 2-way, 4-way, 8-way, and Fully Associative
- Replacement policies: LRU, FIFO, and Random

## 7. Installation and Execution

### Step 1: Create a virtual environment

```bash
python -m venv venv
```

### Step 2: Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Generate the workload traces

```bash
python workloads/array_traversal.py
python workloads/matrix_multiplication.py
python workloads/linked_list.py
python workloads/search.py
```

The traces are saved in the `traces/` directory.

### Step 5: Run the cache simulator

Run all workloads with the default configuration (256 bytes, 16-byte blocks, direct-mapped):

```bash
python main.py
```

Run a selected workload and cache configuration:

```bash
python main.py --workload matrix_ijk_16.txt --capacity 512 --block-size 32 --associativity 2 --policy FIFO
```

- `--workload`: any trace file name listed in Section 4, or a larger trace: `array_50000.txt`, `linked_list_50000.txt`, `matrix_ijk_64.txt`, `matrix_ikj_64.txt`, `linear_search_50000.txt`, `binary_search_50000.txt` (run `python large_inputs.py` first to create these)
- `--capacity` and `--block-size`: sizes in bytes
- `--associativity`: `direct`, `fully`, or a number of ways such as `2`, `4`, or `8`
- `--policy`: `LRU`, `FIFO`, or `RANDOM` (has no effect on a direct-mapped cache)

Random replacement uses a fixed seed (42), so every run gives the same results as the CSV files.

### Step 6: Run tests

```bash
python test_cache.py
python test_all_workloads.py
python test_associativity.py
python test_replacement.py
```

### Step 7: Run experiments

```bash
python run_experiments.py
python controlled_experiments.py
python large_inputs.py
```

### Step 8: Generate analysis and graphs

```bash
python analyze_results.py
python compare_configurations.py
python generate_graphs.py
python generate_controlled_graphs.py
python generate_report_graphs.py
```

## 8. Experimental Results

The project performs:

- 1368 cache configuration experiments.
- 156 controlled experiments.
- 36 larger-input experiments.
- Performance comparisons using CSV files.
- Graphical analysis of cache capacity, block size, associativity, and replacement policies.

Results are stored in the `results/` directory.

## 9. Testing

The simulator is tested for:

- Correct cache hit and miss detection.
- Cache statistics.
- Different associativity configurations.
- LRU, FIFO, and Random replacement policies.
- Execution of all twelve workload traces.

All current cache correctness, associativity, replacement, and workload tests have passed.

## 10. Conclusion

This project demonstrates the behavior of cache memory through configurable simulation and practical workloads.

It explores how cache capacity, block size, associativity, replacement policies, and memory access patterns affect cache performance.

The project provides statistical results, CSV files, and graphs to support performance analysis.
