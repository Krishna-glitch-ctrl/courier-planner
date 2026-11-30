# Intelligent Courier Planning System (Capstone Project)

A Python prototype that optimizes last-mile courier dispatch by integrating **Merge Sort**, **0/1 Knapsack Dynamic Programming**, **Dijkstra’s Shortest Path Algorithm**, and **Nearest-Neighbor TSP Approximation**.

---

## 1. Problem Overview & System Pipeline
Given a fleet van with maximum weight capacity $W$, a list of incoming parcels (with weights, deadlines, and priority scores), and a weighted city road network, the system executes a four-stage optimization pipeline:

1. **Data Modeling (Phase 1):** Represents parcels as structured objects and the city road network as a weighted, undirected Adjacency List (`DeliveryGraph`).
2. **Urgency Sorting (Phase 2a):** Orders all incoming parcels using **Merge Sort** by earliest delivery deadline, breaking ties by highest priority score.
3. **Optimal Box Filling (Phase 2b):** Applies **0/1 Knapsack Dynamic Programming** to select the subset of parcels that maximizes total priority without exceeding van capacity $W$.
4. **Shortest-Path & Tour Routing (Phase 3):** Computes all-pairs shortest road distances between selected stops via **Dijkstra’s Algorithm** and generates a closed delivery route using **Nearest-Neighbor TSP**.

---

## 2. Project Structure
- `data_models.py` — `Parcel` dataclass and weighted undirected `DeliveryGraph` (Adjacency List).
- `prioritization.py` — Custom $O(n \log n)$ Merge Sort, $O(nW)$ 0/1 Knapsack DP with backtracking, and DP table printer.
- `routing.py` — Min-heap $O((V + E) \log V)$ Dijkstra’s algorithm and $O(k^2)$ Nearest-Neighbor TSP heuristic.
- `main.py` — End-to-end demonstration printing the graph, sorted parcels, DP table, packing plan, and final route.
- `benchmark.py` — Performance benchmarking across small-to-large datasets, generating `runtime_comparison.png`.

---

## 3. Setup & Execution (macOS / Linux)
```bash
python3 -m venv venv
source venv/bin/activate
pip install matplotlib
python3 main.py
python3 benchmark.py
```

*(On Windows, activate the environment using `venv\Scripts\activate` and run `python main.py`.)*

---

## 4. Algorithmic Complexity Analysis

| Stage | Algorithm | Time Complexity | Space Complexity | Justification |
| :--- | :--- | :--- | :--- | :--- |
| **Sorting** | Merge Sort | $O(n \log n)$ | $O(n)$ | Guaranteed worst-case $O(n \log n)$ and stable tie-breaking |
| **Packing** | 0/1 Knapsack DP | $O(n \cdot W)$ | $O(n \cdot W)$ | Exact optimal subset selection under integer weight capacity $W$ |
| **Shortest Path** | Dijkstra (Min-Heap) | $O(k(V + E)\log V)$ | $O(V + E)$ | Efficient shortest paths across sparse road graphs for $k$ stops |
| **Route Order** | Nearest-Neighbor TSP | $O(k^2)$ | $O(k)$ | Fast polynomial-time approximation for the NP-hard TSP |

---

## 5. Results & Evidence

### Sample Execution Output (`main.py`)
- **Input:** 7 parcels, 6-node city graph, Van Capacity = `15 kg`.
- **Packing Result:** Selects 4 high-priority parcels (`PKG-103`, `PKG-104`, `PKG-107`, `PKG-105`) totaling **15/15 kg** and achieving a maximum priority score of **32**.
- **Routing Result:** Visits all unique destination hubs (`Hub_B`, `Hub_D`, `Hub_E`) starting and ending at `Depot` with minimal road distance.

### Screenshots & Runtime Chart
*(After running `benchmark.py` and taking terminal screenshots, save your terminal screenshots in this folder and keep the links below)*

- **Runtime Scaling Comparison (`benchmark.py`):**
  ![Runtime Comparison Chart](runtime_comparison.png)

- **Terminal Output Trace (`main.py`):**
  ![Terminal Output](terminal_output.png)

---

## 6. Future Optimization Opportunities
1. **1D Space-Optimized Knapsack:** Reduce DP memory from $O(n \cdot W)$ to $O(W)$ using a 1D array iterated in reverse when backtracking is not required.
2. **2-Opt Local Search for TSP:** Refine the Nearest-Neighbor tour with 2-opt edge swaps to eliminate crossing paths and reduce total travel distance by 5–15%.
3. **Time-Window Constraints (VRPTW):** Incorporate road speed limits into Dijkstra edge weights so arrival timestamps are verified against each parcel's deadline.