# GRAPH COLORING — Algorithms & Advanced Data Structures (Final Project)

**Project:** Graph Coloring — Greedy, Random Sequential, Backtracking, RLF, Genetic Algorithm  
**Course:** Algorithms & Advanced Data Structures  
**Team:** CHARISHMA (2024101097), RUSHITA (2024101117), BHAVANA (2024101053), MOKSHITHA (2024101059), SRI VASTHAV (2025121016)

---

## Table of contents
- [Abstract](#abstract)  
- [Features / Algorithms Implemented](#features--algorithms-implemented)  
- [Repository layout](#repository-layout)  
- [Requirements](#requirements)  
- [Datasets & input format](#datasets--input-format)  
- [How to run (examples)](#how-to-run-examples)  
- [Reproducing experiments](#reproducing-experiments)  
- [Results summary & analysis](#results-summary--analysis)  
- [Correctness & complexity summary](#correctness--complexity-summary)  
- [Future work](#future-work)  
- [References](#references)  
- [Contact](#contact)

---

## Abstract
Graph coloring assigns colors to vertices so adjacent vertices have different colors. The minimum number of colors (the chromatic number) is NP-Hard to compute. This project implements and compares five approaches, all implemented from scratch:

- **Greedy** (deterministic),
- **Random Sequential** (randomized greedy),
- **Backtracking** (exact exhaustive search),
- **RLF (Recursive Largest First)** (structural heuristic),
- **Genetic Algorithm (GA)** (evolutionary/meta-heuristic — bonus).

We evaluate these algorithms on synthetic graphs of varying density (sparse, random, dense), compare runtime and color counts, and include visualizations where helpful. Our experiments show that the GA provides near-optimal colorings and scales far better than backtracking on medium and large graphs.

---

## Features / Algorithms implemented
- Greedy coloring (fixed vertex order)  
- Random sequential greedy (random vertex order)  
- Backtracking (search for exact coloring; timeout support)  
- RLF (Recursive Largest First)  
- Genetic Algorithm (hybrid initialization, tournament selection, crossover, conflict-repair mutation, elite preservation)  
- Graph generators for sparse / random / dense graphs  
- Visualization utilities (circular layout via matplotlib)  
- Experimental harness to compare algorithms (times, colors, conflicts)

All core algorithm logic is written from scratch (no NetworkX or third-party algorithm libraries used).

---

## Repository layout (example)
.
├── algorithms/ # helper utilities (graph generators, visualization)
├── backtracking.py
├── greedy_backtracking.py
├── greedy_genetic.py
├── greedy_randomseq.py
├── genetic_backtracking.py
├── genetic_randomseq.py
├── rlf_backtracking.py
├── rlf_genetic.py
├── rlf_greedy.py
├── rlf_randomseq.py
├── randomseq_backtracking.py
├── sparse.txt # example dataset (optional)
├── random.txt # example dataset (optional)
├── dense.txt # example dataset (optional)
├── analysis/ # experiment logs, charts, notebooks
└── README.md

yaml
Copy code

---

## Requirements
- Python 3.8+ (3.10 recommended)  
- Standard library only for core algorithms. Optional plotting requires:
  - `matplotlib` (for visualization)
  - `numpy` (optional for numeric utilities)

Install plotting dependencies (optional):
```bash
pip install matplotlib numpy
Datasets & input format
Graph file format (plain text):

python-repl
Copy code
n m
u1 v1
u2 v2
...
um vm
n = number of nodes (nodes are 0..n-1)

m = number of edges

Next m lines: each edge u v (undirected)

We include three sample dataset generation scripts and sample datasets:

sparse.txt — ~10% density

random.txt — ~30% density

dense.txt — ~60% density

Alternatively, most scripts support runtime graph generation with --random --n <N> --edge_prob <p>.

How to run (examples)
1. Run Greedy algorithm on a graph file
bash
Copy code
python3 greedy_backtracking.py --file sparse.txt
2. Run Genetic Algorithm on a random graph
bash
Copy code
python3 genetic_randomseq.py --random --n 24 --edge_prob 0.6 --pop 80 --gens 200
3. Compare Genetic Algorithm vs Backtracking (example)
bash
Copy code
python3 genetic_backtracking.py --random --n 20 --edge_prob 0.45 --pop 80 --gens 200 --timeout 10
4. Quick local test (no file, minimal GA)
If you want a very small demo (pure Python script):

bash
Copy code
python3 genetic_demo_simple.py
(See genetic_demo_simple.py — minimal GA with hardcoded n & p.)

Most scripts provide --seed for reproducibility and --plot to display results (if matplotlib is installed).

Reproducing experiments
To reproduce the experiments from our report:

Use the same random seed (scripts accept --seed argument).

Use GA settings: --pop 80 --gens 200 unless otherwise specified.

Use backtracking timeout: --timeout 10 (10 seconds) to match our benchmark policy.

Run scripts for the chosen n and densities listed in the experimental section (e.g., n = 10, 14, 18, 20, 22, 24).

Collect metrics: runtime (wall-clock), number of colors used, conflicts (should be 0 for valid coloring).

We provide helper scripts in analysis/ to run batches and generate the final comparison table.

Results summary & analysis (high-level)
A distilled excerpt from our experiments:

sql
Copy code
COMPREHENSIVE COMPARISON: BACKTRACKING vs GENETIC ALGORITHM
------------------------------------------------------------------
Graph   n   |E|   BT χ(G)   BT Time    GA Colors  GA Time   Speedup
Sparse  10  15    3         0.000074    3         0.171345 GA 2328×
Random  10  16    3         0.000101    3         0.196670 GA 1941×
Dense   18 118   8         1.043150    8         0.776149 BT 1.34× faster
Dense   22 177   TIMEOUT    10.00015    9         0.943360 GA 10.6× (BT timed out)
...
Key takeaways:

Greedy / Random Sequential / RLF: very fast, sometimes use more colors.

Backtracking: exact but exponential; times out on denser/larger graphs (n ≳ 22).

Genetic Algorithm: near-optimal colorings in most tests; robust and fast on medium/large/dense graphs; scalable complexity O(P·G·m) for fixed GA parameters.

Correctness & complexity summary
Correctness

If any algorithm reports conflicts = 0, the produced coloring is valid (no adjacent nodes share a color).

Backtracking returns optimal coloring upon completion; GA returns valid coloring when it reaches zero conflicts.

GA is probabilistically complete under standard random-mutation assumptions (as time → ∞ it can reach any coloring), but it is a heuristic — not guaranteed to find the chromatic number in polynomial time.

Complexity

Greedy / Random Sequential: O(n + m) time, O(n + m) space.

RLF: worst-case O(n · m) (≈ O(n^3) on dense graphs).

Backtracking: worst-case O(k^n · n) (exponential).

Genetic Algorithm: O(P · G · m) (polynomial for fixed population P and generations G).

Future work
Hybrid GA + local search (Tabu/Simulated Annealing) to further improve solution quality.

Parallel fitness evaluation to accelerate GA on large graphs.

Test on larger real-world graphs (e.g., map coloring, register allocation instances).

Parameter tuning & automatic hyperparameter search for robust GA settings.

References
GeeksforGeeks — Genetic Algorithms for Graph Colouring (project idea)

Research: “A Method for the Minimum Coloring Problem Using Genetic Algorithms”

PMC survey articles on metaheuristics and combinatorial optimization

Contact
For questions, reproducibility requests, or collaboration:

Team lead / repo maintainer: Mokshitha — (use class / school contact)

Project contributors: CHARISHMA, RUSHITA, BHAVANA, MOKSHITHA, SRI VASTHAV