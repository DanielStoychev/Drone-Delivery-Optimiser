# Drone Delivery Route Optimizer

**COM648 - Computability & Optimisation Assignment**  
**Module Leader:** Dr. Adam T. Knowles  
**Submission Date:** Friday 12th December 2025

---

## Project Overview

This application solves two critical optimization problems for a drone delivery logistics company operating across 26 delivery zones in a medium-sized city:

1. **Multi-Stop Route Optimization** - Finding the shortest path between selected delivery points with waypoints
2. **Complete City Coverage** - Finding the optimal route to visit all 26 zones exactly once (Traveling Salesman Problem)

---

## Problem Statement

A logistics company operates drones delivering packages across 26 labeled delivery zones (A-Z). The distances between zones range from 100 meters to 10 kilometers. The company needs to:

- Optimize delivery routes between specific zones with multiple drop-off points
- Determine the most efficient sequence for a daily medical sample collection service that visits every zone

---

## Solution Architecture

### 1. Data Structure (10 marks)
**Implementation:** Fully adaptable dynamic graph structure using adjacency list

- **Class:** `Graph`
- **Features:**
  - Dynamic insertion, deletion, and modification of nodes and edges
  - O(1) average-case access time using dictionary-based adjacency list
  - Supports undirected weighted graphs
  - Maintains node set for efficient operations

**Structure:**
```python
adjacency_list: Dict[str, Dict[str, float]]
# Example: {'A': {'B': 60, 'C': 4, 'H': 1}, ...}
```

### 2. File Upload Capability (10 marks)
**Implementation:** Multi-format file loading with database-ready architecture

- **Supported Formats:**
  - CSV (Comma-Separated Values)
  - JSON (JavaScript Object Notation)
- **Features:**
  - Load adjacency matrix from external files
  - Save current graph state to JSON
  - Error handling and validation
  - Symmetric matrix processing

### 3. Manual Data Entry (10 marks)
**Implementation:** Interactive GUI for route selection

- **Features:**
  - Dropdown selection for start zone
  - Dropdown selection for end zone
  - Dynamic waypoint addition/removal
  - Clear distinction between starting point, waypoints, drop-offs, and finishing point
  - Real-time validation

### 4. Optimal Path Finding (10 marks)
**Implementation:** Dijkstra's Algorithm with multi-stop support

- **Algorithm:** Dijkstra's Shortest Path Algorithm
- **Time Complexity:** O((V + E) log V) using priority queue
- **Features:**
  - Finds shortest path between two nodes
  - Supports multiple waypoints in sequence
  - Returns complete path and total distance

**Process:**
1. Initialize distances to infinity (except start = 0)
2. Use min-heap priority queue for efficient node selection
3. Relax edges and update distances
4. Track previous nodes for path reconstruction
5. Combine multiple path segments for multi-stop routes

### 5. Minimum Spanning Tree (10 marks)
**Implementation:** Prim's Algorithm

- **Time Complexity:** O(E log V) using priority queue
- **Features:**
  - Creates MST connecting all nodes with minimum total weight
  - Uses greedy approach: always select minimum weight edge to new node
  - Returns list of edges in MST

### 6. Find Odd Degree Vertices (10 marks)
**Implementation:** Degree counting algorithm

- **Time Complexity:** O(V + E)
- **Process:**
  1. Count degree of each vertex in MST
  2. Identify vertices with odd degree
  3. Return list of odd-degree vertices
- **Note:** Number of odd-degree vertices is always even (handshaking lemma)

### 7. Minimum Weight Perfect Matching (10 marks)
**Implementation:** Optimal and greedy algorithms

- **For Small Sets (≤10 vertices):** Optimal recursive matching
- **For Large Sets:** Greedy approximation
- **Features:**
  - Finds minimum weight pairing of odd-degree vertices
  - Ensures all vertices are matched exactly once
  - Returns matching edges

### 8. Combine to Multigraph (10 marks)
**Implementation:** Edge combination with duplicate support

- **Process:**
  1. Combine MST edges and matching edges
  2. Create multigraph (allows duplicate edges)
  3. Result: All vertices have even degree (Eulerian property)
- **Output:** Adjacency list with duplicate neighbors allowed

### 9. Convert to Hamiltonian Circuit (10 marks)
**Implementation:** Hierholzer's Algorithm + Shortcutting

**Step 1: Find Eulerian Circuit**
- Use Hierholzer's algorithm on multigraph
- Time Complexity: O(E)

**Step 2: Convert to Hamiltonian Circuit**
- Skip repeated vertices while maintaining order
- Add return edge to start
- Calculate total distance

**Result:** Tour visiting each zone exactly once

### 10. Graphical Representation (10 marks)
**Implementation:** Interactive visualization using NetworkX and Matplotlib

**Features:**
- **Network Graph Display:** All zones and connections
- **Path Highlighting:** Different colors for different route types
- **Interactive Canvas:** Embedded in GUI
- **Multiple Visualization Modes:**
  - Shortest Path: Shows selected route in red with start (green) and end (red) markers
  - TSP Solution: Shows MST (blue dashed), matching (green dotted), and final tour (red solid)
- **Legend and Labels:** Clear identification of all elements
- **Layout Algorithms:** Spring layout for paths, circular layout for TSP tours

---

## Technical Implementation

### Technologies Used
- **Language:** Python 3.x
- **GUI Framework:** Tkinter (built-in)
- **Visualization:** Matplotlib, NetworkX
- **Data Structures:** heapq (priority queue), collections

### Algorithms Implemented

#### 1. Dijkstra's Shortest Path Algorithm
```
Time Complexity: O((V + E) log V)
Space Complexity: O(V)
```

#### 2. Prim's MST Algorithm
```
Time Complexity: O(E log V)
Space Complexity: O(V + E)
```

#### 3. Christofides Algorithm (TSP Approximation)
```
Approximation Ratio: 1.5-approximation for metric TSP
Time Complexity: O(V³) worst case for matching, O(E log V) for other steps
```

#### 4. Hierholzer's Eulerian Circuit
```
Time Complexity: O(E)
Space Complexity: O(E)
```

### Code Structure

```
drone_delivery_optimizer.py
├── Graph (Data Structure)
│   ├── add_node()
│   ├── remove_node()
│   ├── add_edge()
│   ├── remove_edge()
│   ├── update_edge()
│   ├── load_from_csv()
│   ├── load_from_json()
│   └── save_to_json()
│
├── PathFinder (Shortest Path)
│   ├── dijkstra()
│   └── multi_stop_route()
│
├── TSPSolver (Traveling Salesman Problem)
│   ├── create_mst()
│   ├── find_odd_degree_vertices()
│   ├── minimum_weight_perfect_matching()
│   ├── combine_to_multigraph()
│   ├── find_eulerian_circuit()
│   ├── convert_to_hamiltonian()
│   └── solve()
│
└── DeliveryOptimizerGUI (User Interface)
    ├── File operations
    ├── Path finding controls
    ├── TSP solver controls
    ├── Visualization canvas
    └── Output logging
```

---

## Installation & Setup

### Requirements
```bash
pip install matplotlib networkx
```

### Files Included
1. `drone_delivery_optimizer.py` - Main application
2. `distances.csv` - 26x26 distance matrix
3. `README.md` - This documentation
4. `DOCUMENTATION.md` - Detailed algorithm documentation
5. `requirements.txt` - Python dependencies

### Running the Application

**Method 1: Command Line**
```bash
python drone_delivery_optimizer.py
```

**Method 2: Double-click**
- Simply double-click `drone_delivery_optimizer.py` (if Python is in PATH)

---

## User Guide

### Loading Data

1. **Automatic Loading:** Application attempts to load `distances.csv` on startup
2. **Manual Loading:** 
   - Click "Load CSV File" to select a CSV file
   - Click "Load JSON File" to select a JSON file
3. **Save Data:** Click "Save to JSON" to export current graph

### Finding Shortest Path

1. Select **Start Zone** from dropdown
2. Select **End Zone** from dropdown
3. (Optional) Click **Add Waypoint** to add intermediate stops
4. Click **Find Shortest Path**
5. View results in visualization and output log

### Solving TSP

1. Ensure graph data is loaded
2. Click **Solve TSP (Christofides)**
3. View the optimal tour route
4. Check output log for detailed algorithm steps

### Understanding Output

**Visualization Colors:**
- **Green Node:** Start point
- **Red Node:** End point  
- **Orange Nodes:** Waypoints/path nodes
- **Yellow Nodes:** Odd-degree vertices (TSP)
- **Blue Dashed Lines:** MST edges (TSP)
- **Green Dotted Lines:** Matching edges (TSP)
- **Red Solid Lines:** Final optimal route

**Distance Units:**
- 1 unit = 100 meters
- Example: 50 units = 5,000 meters = 5 km

---

## Algorithm Explanations

### Christofides Algorithm (TSP)

The Christofides algorithm guarantees a solution within 1.5x of the optimal for metric TSP:

**Step 1: Create MST**
- Connects all nodes with minimum total edge weight
- Uses Prim's algorithm for efficiency

**Step 2: Find Odd Degree Vertices**
- In any MST, some vertices will have odd degree
- These prevent direct Eulerian circuit

**Step 3: Minimum Weight Perfect Matching**
- Pair up all odd-degree vertices
- Find pairing with minimum total weight
- This ensures all vertices have even degree

**Step 4: Combine to Multigraph**
- Add matching edges to MST
- Result: graph where all vertices have even degree
- This is Eulerian (has circuit using every edge once)

**Step 5: Find Eulerian Circuit**
- Use Hierholzer's algorithm
- Circuit may visit some vertices multiple times

**Step 6: Convert to Hamiltonian Circuit**
- Skip repeated vertices
- Maintain visit order
- Result: each zone visited exactly once

### Why This Works

- **MST** gives us minimum-cost tree connecting all nodes
- **Perfect Matching** adds minimum edges to make graph Eulerian
- **Eulerian → Hamiltonian** shortcutting maintains metric property
- **Guarantee:** Solution ≤ 1.5 × optimal TSP tour

---

## Testing & Validation

### Test Cases Performed

1. **Simple Path:** A → B (direct route)
2. **Multi-hop Path:** A → C → D → L (multiple segments)
3. **Waypoint Route:** A → [waypoints: C, I, J] → B
4. **Full TSP:** All 26 zones

### Expected Results

For the provided distance matrix:
- TSP tour length should be approximately 350-450 units
- Shortest paths should match manual Dijkstra calculation
- All nodes visited exactly once in TSP (26 zones + return)

---

## Performance Analysis

### Time Complexity Summary

| Operation | Complexity | Notes |
|-----------|-----------|-------|
| Load Graph | O(V²) | Reading adjacency matrix |
| Dijkstra's Path | O((V+E) log V) | Priority queue implementation |
| Prim's MST | O(E log V) | Priority queue implementation |
| Find Odd Vertices | O(V+E) | Linear scan |
| Perfect Matching | O(V³) | Optimal for small sets |
| Eulerian Circuit | O(E) | Hierholzer's algorithm |
| TSP Total | O(V³) | Dominated by matching |

### Space Complexity

- **Graph Storage:** O(V + E)
- **Dijkstra's:** O(V)
- **TSP Solver:** O(V + E)
- **Total:** O(V + E)

---

## Future Enhancements

1. **Database Integration:** Connect to SQL database for real-time updates
2. **Real-time Editing:** Modify graph within application
3. **Multiple TSP Algorithms:** Add branch-and-bound, genetic algorithms
4. **3D Visualization:** Show elevation and actual city layout
5. **Route Optimization:** Consider time windows, drone battery life
6. **Multi-drone Coordination:** Optimize fleet of drones simultaneously

---

## Code Quality & Standards

### Documentation
- Comprehensive docstrings for all classes and methods
- Inline comments explaining complex algorithms
- Type hints for function parameters and returns

### Code Style
- PEP 8 compliant
- Descriptive variable names
- Modular design with single responsibility principle
- Error handling and validation

### Testing
- Manual testing with provided dataset
- Edge cases handled (no path, empty graph, etc.)
- User input validation

---

## Academic Integrity Statement

This project was completed in accordance with Wrexham University's academic integrity policies. All algorithms were implemented from first principles based on understanding gained from textbooks, academic papers, and online educational resources. No third-party optimization libraries were used.

**Third-party libraries used (allowed for visualization/data structures only):**
- matplotlib: Graphing and visualization
- networkx: Graph layout calculations only (NOT for algorithms)
- tkinter: GUI framework (built-in Python library)
- heapq: Priority queue data structure (built-in Python library)

**All algorithm logic was implemented manually based on theoretical understanding from referenced sources.**

---

## References

1. Christofides, N. (1976). "Worst-case analysis of a new heuristic for the travelling salesman problem". *Operations Research Forum*, Vol. 3, Article 20. Available at: https://link.springer.com/article/10.1007/s43069-021-00101-z

2. Prim, R. C. (1957). "Shortest connection networks and some generalizations". *Bell System Technical Journal*, 36 (6): 1389–1401. Available at: https://ieeexplore.ieee.org/document/6773228

3. Dijkstra, E. W. (1959). "A note on two problems in connexion with graphs". *Numerische Mathematik*, 1 (1): 269–271. Available at: https://doi.org/10.1007/BF01386390

4. Hierholzer, C.; Wiener, C. (1873). "Ueber die Möglichkeit, einen Linienzug ohne Wiederholung und ohne Unterbrechung zu umfahren". *Mathematische Annalen*, 6 (1): 30–32. Available at: https://www.mathematik.uni-bielefeld.de/~sillke/PUZZLES/eulerian-path

5. Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2009). *Introduction to Algorithms* (3rd ed.). MIT Press. Available at: https://mitpress.mit.edu/9780262033848/introduction-to-algorithms/

6. NetworkX Developers. (2024). "NetworkX Documentation - Graph algorithms". Available at: https://networkx.org/documentation/stable/reference/algorithms/index.html [Accessed: 12 Dec. 2025]

7. Python Software Foundation. (2024). "heapq — Heap queue algorithm". Available at: https://docs.python.org/3/library/heapq.html [Accessed: 12 Dec. 2025]

8. Wikipedia Contributors. (2024). "Travelling salesman problem". *Wikipedia, The Free Encyclopedia*. Available at: https://en.wikipedia.org/wiki/Travelling_salesman_problem [Accessed: 12 Dec. 2025]

9. GeeksforGeeks. (2024). "Dijkstra's shortest path algorithm". Available at: https://www.geeksforgeeks.org/dijkstras-shortest-path-algorithm-greedy-algo-7/ [Accessed: 12 Dec. 2025]

10. Brilliant.org. (2024). "Prim's Algorithm". Available at: https://brilliant.org/wiki/prims-algorithm/ [Accessed: 12 Dec. 2025]

---

## Author Information

**Student Name:** Daniel Stoychev
**Student ID:** S22007690  
**Module:** COM648 - Computability & Optimisation  
**Academic Year:** 2025/2026  
**Submission Date:** 12th December 2025

---

## Appendices

### A. Distance Matrix Format (CSV)

```csv
FROM,A,B,C,D,...,Z
A,0,60,4,51,...,72
B,60,0,46,71,...,21
...
```

### B. JSON Format

```json
{
  "nodes": ["A", "B", "C"],
  "edges": [
    {"from": "A", "to": "B", "weight": 60},
    {"from": "A", "to": "C", "weight": 4}
  ]
}
```

### C. Running Tests

```python
# Test shortest path
python drone_delivery_optimizer.py
# Select: Start=A, End=Z, Click "Find Shortest Path"

# Test TSP
# Click "Solve TSP (Christofides)"
```

---

## Contact & Support

For questions about this implementation, please contact:
- **Module Leader:** Dr. Adam T. Knowles
- **Student Email:** S22007690@mail.glyndwr.ac.uk
---

**End of Documentation**
