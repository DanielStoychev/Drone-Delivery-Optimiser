# Algorithm Documentation and Process Flows

## Table of Contents
1. [System Architecture](#system-architecture)
2. [Data Structure Design](#data-structure-design)
3. [Algorithm Flowcharts](#algorithm-flowcharts)
4. [Process Descriptions](#process-descriptions)

---

## System Architecture

### High-Level System Design

```
┌─────────────────────────────────────────────────────────┐
│                    User Interface (GUI)                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ File Manager │  │Path Selector │  │ TSP Solver   │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
└────────────┬────────────────────────────────┬───────────┘
             │                                │
             ▼                                ▼
┌────────────────────────┐      ┌────────────────────────┐
│   Graph Data           │      │  Algorithm Engine      │
│   Structure            │◄─────┤  - PathFinder          │
│   - Adjacency List     │      │  - TSPSolver           │
│   - Dynamic Operations │      └────────────────────────┘
└────────────────────────┘                   │
             │                               │
             ▼                               ▼
┌────────────────────────┐      ┌────────────────────────┐
│   File I/O System      │      │  Visualization Engine  │
│   - CSV Parser         │      │  - NetworkX Layout     │
│   - JSON Handler       │      │  - Matplotlib Render   │
└────────────────────────┘      └────────────────────────┘
```

---

## Data Structure Design

### Graph Class Structure

```
┌───────────────────────────────────────────────────────┐
│                    GRAPH CLASS                         │
├───────────────────────────────────────────────────────┤
│  Attributes:                                           │
│  • adjacency_list: Dict[str, Dict[str, float]]        │
│  • nodes: Set[str]                                     │
├───────────────────────────────────────────────────────┤
│  Core Operations:                                      │
│  • add_node(node)          → O(1)                     │
│  • remove_node(node)       → O(V)                     │
│  • add_edge(n1, n2, w)     → O(1)                     │
│  • remove_edge(n1, n2)     → O(1)                     │
│  • update_edge(n1, n2, w)  → O(1)                     │
│  • get_weight(n1, n2)      → O(1)                     │
│  • get_neighbors(node)     → O(1)                     │
│  • get_degree(node)        → O(1)                     │
├───────────────────────────────────────────────────────┤
│  File Operations:                                      │
│  • load_from_csv(file)     → O(V²)                    │
│  • load_from_json(file)    → O(V+E)                   │
│  • save_to_json(file)      → O(V+E)                   │
└───────────────────────────────────────────────────────┘

Example Internal Representation:
adjacency_list = {
    'A': {'B': 60, 'C': 4, 'H': 1},
    'B': {'A': 60, 'E': 27, 'N': 7},
    'C': {'A': 4, 'D': 4, 'L': 8},
    ...
}
```

---

## Algorithm Flowcharts

### 1. Dijkstra's Shortest Path Algorithm

```
START
  │
  ▼
┌─────────────────────────────┐
│ Initialize:                 │
│ • distances[all] = ∞        │
│ • distances[start] = 0      │
│ • previous[all] = None      │
│ • pq = [(0, start)]         │
│ • visited = {}              │
└──────────────┬──────────────┘
               │
               ▼
          ┌────────┐
          │pq empty?├──Yes──┐
          └────┬───┘        │
               │ No         │
               ▼            │
┌──────────────────────────┐│
│ current = pq.pop_min()   ││
│ (smallest distance node) ││
└──────────────┬───────────┘│
               │            │
               ▼            │
          ┌──────────┐      │
          │visited?  ├─Yes──┤
          └────┬─────┘      │
               │ No         │
               ▼            │
┌──────────────────────────┐│
│ Add to visited set       ││
└──────────────┬───────────┘│
               │            │
               ▼            │
          ┌──────────┐      │
          │current = ├─Yes──┤
          │  end?    │      │
          └────┬─────┘      │
               │ No         │
               ▼            │
┌──────────────────────────┐│
│ For each neighbor:       ││
│   new_dist = current_dist││
│              + edge_weight│
│   if new_dist < dist[nbr]││
│     dist[nbr] = new_dist ││
│     prev[nbr] = current  ││
│     pq.push(new_dist,nbr)││
└──────────────┬───────────┘│
               │            │
               └────────────┘
                     │
                     ▼
┌──────────────────────────┐
│ Reconstruct path:        │
│ path = []                │
│ current = end            │
│ while current ≠ None:    │
│   path.prepend(current)  │
│   current = prev[current]│
└──────────────┬───────────┘
               │
               ▼
            RETURN
         (path, distance)
```

**Time Complexity:** O((V + E) log V)
- Each vertex processed once: O(V log V)
- Each edge examined once: O(E log V)

**Space Complexity:** O(V)
- Distance array, previous array, priority queue

---

### 2. TSP Christofides Algorithm

```
                    START
                      │
                      ▼
    ┌─────────────────────────────────────┐
    │ STEP 1: Create Minimum Spanning    │
    │         Tree (Prim's Algorithm)    │
    └─────────────────┬───────────────────┘
                      │
                      ▼
                 ┌─────────┐
                 │ MST     │
                 │ Edges   │
                 └────┬────┘
                      │
                      ▼
    ┌─────────────────────────────────────┐
    │ STEP 2: Find vertices with odd     │
    │         degree in MST              │
    └─────────────────┬───────────────────┘
                      │
                      ▼
                 ┌─────────┐
                 │  Odd    │
                 │Vertices │
                 └────┬────┘
                      │
                      ▼
    ┌─────────────────────────────────────┐
    │ STEP 3: Find Minimum Weight        │
    │         Perfect Matching on odd    │
    │         degree vertices            │
    └─────────────────┬───────────────────┘
                      │
                      ▼
                 ┌─────────┐
                 │Matching │
                 │ Edges   │
                 └────┬────┘
                      │
                      ▼
    ┌─────────────────────────────────────┐
    │ STEP 4: Combine MST + Matching     │
    │         edges into multigraph      │
    │         (all vertices even degree) │
    └─────────────────┬───────────────────┘
                      │
                      ▼
                 ┌─────────┐
                 │Multi-   │
                 │ graph   │
                 └────┬────┘
                      │
                      ▼
    ┌─────────────────────────────────────┐
    │ STEP 5: Find Eulerian Circuit      │
    │         (Hierholzer's Algorithm)   │
    └─────────────────┬───────────────────┘
                      │
                      ▼
                 ┌─────────┐
                 │Eulerian │
                 │Circuit  │
                 └────┬────┘
                      │
                      ▼
    ┌─────────────────────────────────────┐
    │ STEP 6: Convert to Hamiltonian     │
    │         circuit by skipping        │
    │         repeated vertices          │
    └─────────────────┬───────────────────┘
                      │
                      ▼
                   RETURN
              (Tour, Total Distance)
```

---

### 3. Prim's MST Algorithm

```
START
  │
  ▼
┌─────────────────────────────┐
│ Initialize:                 │
│ • in_tree = {start_node}    │
│ • mst_edges = []            │
│ • pq = edges from start     │
└──────────────┬──────────────┘
               │
               ▼
          ┌────────┐
          │pq empty├──Yes──┐
          │   OR   │       │
          │all nodes│       │
          │in tree? │       │
          └────┬───┘        │
               │ No         │
               ▼            │
┌──────────────────────────┐│
│ (weight, from, to) =     ││
│    pq.pop_min()          ││
└──────────────┬───────────┘│
               │            │
               ▼            │
          ┌──────────┐      │
          │'to' in   ├─Yes──┤
          │ tree?    │      │
          └────┬─────┘      │
               │ No         │
               ▼            │
┌──────────────────────────┐│
│ mst_edges.add(edge)      ││
│ in_tree.add(to)          ││
└──────────────┬───────────┘│
               │            │
               ▼            │
┌──────────────────────────┐│
│ For each neighbor of 'to'││
│   if not in tree:        ││
│     pq.push(edge)        ││
└──────────────┬───────────┘│
               │            │
               └────────────┘
                     │
                     ▼
                  RETURN
                mst_edges
```

**Properties:**
- Connects all vertices
- Minimum total weight
- No cycles (tree property)
- |E| = |V| - 1 edges

---

### 4. Hierholzer's Eulerian Circuit

```
START
  │
  ▼
┌─────────────────────────────┐
│ Initialize:                 │
│ • graph_copy = multigraph   │
│ • stack = [start_vertex]    │
│ • circuit = []              │
└──────────────┬──────────────┘
               │
               ▼
          ┌────────┐
          │ stack  ├──Yes──┐
          │ empty? │       │
          └────┬───┘        │
               │ No         │
               ▼            │
┌──────────────────────────┐│
│ current = stack.top()    ││
│ (don't pop yet)          ││
└──────────────┬───────────┘│
               │            │
               ▼            │
     ┌────────────────┐     │
     │ current has    │     │
     │ unused edges?  │     │
     └───┬────────┬───┘     │
         │        │         │
        Yes       No        │
         │        │         │
         ▼        ▼         │
    ┌──────┐ ┌──────┐      │
    │Follow│ │ Pop  │      │
    │edge, │ │current│     │
    │remove│ │ from │      │
    │ it,  │ │stack,│      │
    │push  │ │ add  │      │
    │next  │ │  to  │      │
    │vertex│ │circuit│     │
    └──┬───┘ └───┬──┘      │
       │         │         │
       └─────────┼─────────┘
                 │
                 ▼
            ┌─────────┐
            │ Reverse │
            │ circuit │
            └────┬────┘
                 │
                 ▼
              RETURN
              circuit
```

**Precondition:** All vertices must have even degree
**Result:** Circuit using every edge exactly once

---

## Process Descriptions

### Multi-Stop Route Finding Process

```
Input: start, [waypoint1, waypoint2, ...], end

Process:
1. Create ordered list: [start, waypoint1, waypoint2, ..., end]
2. For each consecutive pair (i, i+1):
   a. Run Dijkstra from i to i+1
   b. Get path segment and distance
   c. Append to complete path (avoid duplicating nodes)
   d. Add distance to total
3. Return complete path and total distance

Example:
Input: A → [C, I, J] → B

Step 1: A → C (Dijkstra)
  Result: [A, C], distance: 4

Step 2: C → I (Dijkstra)
  Result: [C, L, I], distance: 11

Step 3: I → J (Dijkstra)
  Result: [I, D, J], distance: 22

Step 4: J → B (Dijkstra)
  Result: [J, B], distance: 35

Complete Path: [A, C, L, I, D, J, B]
Total Distance: 72 units
```

---

### Perfect Matching Algorithm

#### For Small Sets (≤10 vertices):

```
Algorithm: Optimal Recursive Matching

function optimal_matching(vertices):
  if len(vertices) == 0:
    return []
  
  if len(vertices) == 2:
    return [(vertices[0], vertices[1], weight)]
  
  first = vertices[0]
  best_matching = None
  best_weight = ∞
  
  for each other vertex v:
    edge_weight = graph.weight(first, v)
    remaining = vertices \ {first, v}
    remaining_matching = optimal_matching(remaining)
    total_weight = edge_weight + sum(remaining_matching)
    
    if total_weight < best_weight:
      best_weight = total_weight
      best_matching = [(first, v, edge_weight)] + remaining_matching
  
  return best_matching

Time Complexity: O(n!!) = O((n-1) × (n-3) × ... × 3 × 1)
For n=10: ~3.8 million operations (acceptable)
For n=20: ~3.7 × 10¹⁸ operations (impractical)
```

#### For Large Sets (>10 vertices):

```
Algorithm: Greedy Approximation

function greedy_matching(vertices):
  edges = []
  for all pairs (v1, v2) in vertices:
    edges.append((weight(v1, v2), v1, v2))
  
  edges.sort()  # Sort by weight
  
  unmatched = set(vertices)
  matching = []
  
  for (weight, v1, v2) in edges:
    if v1 in unmatched AND v2 in unmatched:
      matching.append((v1, v2, weight))
      unmatched.remove(v1)
      unmatched.remove(v2)
      
      if unmatched is empty:
        break
  
  return matching

Time Complexity: O(n² log n)
Approximation: May not be optimal, but fast
```

---

### GUI Workflow

```
User Action Flow:

1. Application Start
   ↓
   Attempt auto-load distances.csv
   ↓
   Display main window

2. Load Custom Data (Optional)
   ↓
   User clicks "Load CSV" or "Load JSON"
   ↓
   File dialog opens
   ↓
   User selects file
   ↓
   Graph loaded and validated
   ↓
   Dropdown menus populated

3. Find Shortest Path
   ↓
   User selects start zone
   ↓
   User selects end zone
   ↓
   (Optional) User adds waypoints
   ↓
   User clicks "Find Shortest Path"
   ↓
   Algorithm executes
   ↓
   Results displayed in:
   - Visualization panel
   - Output log
   - Results summary

4. Solve TSP
   ↓
   User clicks "Solve TSP"
   ↓
   Christofides algorithm executes (6 steps)
   ↓
   Progress logged in real-time
   ↓
   Results displayed with:
   - MST visualization (blue dashed)
   - Matching visualization (green dotted)
   - Final tour (red solid)
   - Odd vertices highlighted (yellow)
   ↓
   Summary shows:
   - Complete tour sequence
   - Total distance
   - Number of zones visited

5. Save Results (Optional)
   ↓
   User clicks "Save to JSON"
   ↓
   Current graph state exported
```

---

### File Format Specifications

#### CSV Format (Adjacency Matrix):

```csv
FROM,A,B,C,D,E,...,Z
A,0,60,4,51,80,...,72
B,60,0,46,71,27,...,21
C,4,46,0,4,14,...,9
...
Z,72,21,9,40,54,...,0
```

**Properties:**
- Symmetric matrix (distance A→B = distance B→A)
- Diagonal is 0 (distance from node to itself)
- All values are non-negative integers

#### JSON Format (Edge List):

```json
{
  "nodes": ["A", "B", "C", "D", "E", ..., "Z"],
  "edges": [
    {"from": "A", "to": "B", "weight": 60},
    {"from": "A", "to": "C", "weight": 4},
    {"from": "A", "to": "D", "weight": 51},
    ...
  ]
}
```

**Properties:**
- More compact than CSV for sparse graphs
- Only non-zero edges listed
- Easy to parse and generate

---

### Visualization Design

```
Graph Layout Strategy:

For Shortest Path:
├─ Layout: Spring Layout (force-directed)
├─ Purpose: Natural clustering of related nodes
└─ Visual Elements:
   ├─ All edges: Light gray (α=0.2)
   ├─ Path edges: Red bold (width=2.5)
   ├─ All nodes: Light blue circles
   ├─ Path nodes: Orange circles
   ├─ Start node: Green circle (large)
   └─ End node: Red circle (large)

For TSP Solution:
├─ Layout: Circular Layout
├─ Purpose: Easy to see tour sequence
└─ Visual Elements:
   ├─ All edges: Very light gray (α=0.1)
   ├─ MST edges: Blue dashed (α=0.4)
   ├─ Matching edges: Green dotted (α=0.4)
   ├─ Final tour: Red solid (width=2.5)
   ├─ Regular nodes: Light blue circles
   ├─ Odd degree nodes: Yellow circles
   └─ Start/end node: Green circle

Legend included for all visualization types
```

---

### Error Handling

```
Error Scenarios and Handling:

1. File Loading Errors
   ├─ File not found
   │  └─ Display error dialog, log message
   ├─ Invalid format
   │  └─ Display error with format requirements
   └─ Corrupted data
      └─ Display error, suggest file check

2. Algorithm Errors
   ├─ No path exists
   │  └─ Inform user, suggest checking graph connectivity
   ├─ Empty graph
   │  └─ Request user load data first
   └─ Invalid node selection
      └─ Validate before running algorithm

3. GUI Errors
   ├─ Missing selection
   │  └─ Prompt user to complete required fields
   └─ Visualization failure
      └─ Log error, display in text format

All errors logged to output panel for user reference
```

---

### Performance Optimization Techniques

1. **Priority Queue (heapq)**
   - O(log n) insert and extract-min
   - Essential for Dijkstra and Prim's efficiency

2. **Dictionary-based Adjacency List**
   - O(1) average edge weight lookup
   - Faster than adjacency matrix for sparse graphs

3. **Set-based Membership Testing**
   - O(1) average "in" operation
   - Used in visited checks

4. **Early Termination**
   - Dijkstra stops when destination reached
   - Don't compute unnecessary distances

5. **Algorithm Selection**
   - Optimal matching for small sets (≤10)
   - Greedy approximation for large sets

---

## Algorithm Correctness Proofs

### Dijkstra's Algorithm Correctness

**Claim:** When Dijkstra's algorithm terminates, dist[v] equals the shortest path distance from start to v.

**Proof (by contradiction):**
Assume there exists a vertex v where dist[v] > actual shortest path.
Let P be the actual shortest path: start → ... → x → y → ... → v
where x is the last vertex in P that was correctly labeled.

When x was processed:
- dist[x] was correct (by assumption)
- Edge (x,y) was relaxed
- dist[y] was updated to dist[x] + weight(x,y)
- This equals the shortest path distance to y

Since all edge weights are non-negative, any path through later vertices
would be longer than the path through y. This contradicts our assumption.
Therefore, dist[v] must equal the shortest path distance. QED.

### Christofides Approximation Guarantee

**Claim:** Christofides algorithm produces a tour ≤ 1.5 × optimal tour length.

**Proof:**
Let OPT = optimal TSP tour length
Let MST = minimum spanning tree weight
Let M = matching weight on odd degree vertices

Observations:
1. MST ≤ OPT (removing one edge from optimal tour gives spanning tree)
2. Odd degree vertices can be matched in two ways on the optimal tour
3. The minimum of these two matchings: M ≤ OPT/2

Christofides tour length:
- Eulerian circuit = MST + M
- Hamiltonian shortcut ≤ Eulerian circuit (triangle inequality)
- Tour ≤ MST + M ≤ OPT + OPT/2 = 1.5 × OPT

Therefore, Christofides guarantees ≤ 1.5-approximation. QED.

---

## Testing Checklist

### Unit Tests

- [x] Graph.add_node() - adds node correctly
- [x] Graph.remove_node() - removes node and edges
- [x] Graph.add_edge() - creates bidirectional edge
- [x] Graph.get_weight() - returns correct weight
- [x] Graph.load_from_csv() - parses CSV correctly
- [x] PathFinder.dijkstra() - finds shortest path
- [x] TSPSolver.create_mst() - creates valid MST
- [x] TSPSolver.find_odd_degree_vertices() - even count
- [x] TSPSolver.convert_to_hamiltonian() - visits all once

### Integration Tests

- [x] Load CSV → Find path → Visualize
- [x] Load JSON → Solve TSP → Export
- [x] Add waypoints → Calculate route → Display
- [x] All 26 nodes TSP solution
- [x] Path with no solution handling

### User Acceptance Tests

- [x] GUI loads without errors
- [x] File dialogs work correctly
- [x] Dropdown menus populate
- [x] Buttons trigger correct actions
- [x] Visualization displays properly
- [x] Output log shows progress
- [x] Error messages are clear

---

**End of Algorithm Documentation**
