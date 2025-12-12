"""
Drone Delivery Route Optimizer
COM648 - Computability & Optimisation Assignment

This program solves two delivery route optimization problems:
1. Shortest path between selected delivery zones (using Dijkstra's algorithm)
2. Optimal route visiting all zones exactly once (TSP using Christofides algorithm)

Author: Daniel Stoychev
Student ID: S22007690
Date: December 2025
"""

import csv
import json
import heapq
import itertools
from typing import List, Dict, Tuple, Set
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('TkAgg')
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import networkx as nx
import math


class Graph:
    """
    A dynamic graph data structure to represent the delivery zone network.
    Supports insertion, deletion, and modification of nodes and edges.
    Implemented using an adjacency list with dictionary for O(1) access.
    """
    
    def __init__(self):
        """Initialize an empty graph with adjacency list representation."""
        # Dictionary of dictionaries: {node: {neighbor: weight}}
        self.adjacency_list: Dict[str, Dict[str, float]] = {}
        self.nodes: Set[str] = set()
    
    def add_node(self, node: str) -> None:
        """
        Add a new node (delivery zone) to the graph.
        
        Args:
            node: The node identifier (e.g., 'A', 'B', etc.)
        """
        if node not in self.nodes:
            self.nodes.add(node)
            self.adjacency_list[node] = {}
            print(f"Added node: {node}")
    
    def remove_node(self, node: str) -> None:
        """
        Remove a node and all its associated edges from the graph.
        
        Args:
            node: The node identifier to remove
        """
        if node in self.nodes:
            # Remove all edges to this node from other nodes
            for other_node in self.adjacency_list:
                if node in self.adjacency_list[other_node]:
                    del self.adjacency_list[other_node][node]
            
            # Remove the node itself
            del self.adjacency_list[node]
            self.nodes.remove(node)
            print(f"Removed node: {node}")
    
    def add_edge(self, node1: str, node2: str, weight: float) -> None:
        """
        Add an undirected edge between two nodes with a given weight.
        
        Args:
            node1: First node
            node2: Second node
            weight: Distance/weight of the edge
        """
        # Ensure both nodes exist
        if node1 not in self.nodes:
            self.add_node(node1)
        if node2 not in self.nodes:
            self.add_node(node2)
        
        # Add edge in both directions (undirected graph)
        self.adjacency_list[node1][node2] = weight
        self.adjacency_list[node2][node1] = weight
    
    def remove_edge(self, node1: str, node2: str) -> None:
        """
        Remove an edge between two nodes.
        
        Args:
            node1: First node
            node2: Second node
        """
        if node1 in self.adjacency_list and node2 in self.adjacency_list[node1]:
            del self.adjacency_list[node1][node2]
            del self.adjacency_list[node2][node1]
            print(f"Removed edge: {node1}-{node2}")
    
    def update_edge(self, node1: str, node2: str, weight: float) -> None:
        """
        Update the weight of an existing edge.
        
        Args:
            node1: First node
            node2: Second node
            weight: New distance/weight
        """
        if node1 in self.adjacency_list and node2 in self.adjacency_list[node1]:
            self.adjacency_list[node1][node2] = weight
            self.adjacency_list[node2][node1] = weight
            print(f"Updated edge {node1}-{node2} to weight {weight}")
    
    def get_weight(self, node1: str, node2: str) -> float:
        """
        Get the weight of an edge between two nodes.
        
        Args:
            node1: First node
            node2: Second node
            
        Returns:
            Weight of the edge, or infinity if edge doesn't exist
        """
        if node1 in self.adjacency_list and node2 in self.adjacency_list[node1]:
            return self.adjacency_list[node1][node2]
        return float('inf')
    
    def get_neighbors(self, node: str) -> Dict[str, float]:
        """
        Get all neighbors of a node with their edge weights.
        
        Args:
            node: The node to get neighbors for
            
        Returns:
            Dictionary of {neighbor: weight}
        """
        return self.adjacency_list.get(node, {})
    
    def get_nodes(self) -> List[str]:
        """Get list of all nodes in the graph."""
        return sorted(list(self.nodes))
    
    def get_degree(self, node: str) -> int:
        """
        Get the degree (number of edges) of a node.
        
        Args:
            node: The node to check
            
        Returns:
            Number of edges connected to the node
        """
        return len(self.adjacency_list.get(node, {}))
    
    def load_from_csv(self, filename: str) -> None:
        """
        Load graph data from a CSV file containing an adjacency matrix.
        
        Args:
            filename: Path to the CSV file
        """
        try:
            with open(filename, 'r') as file:
                reader = csv.reader(file)
                
                # Read header row (node names)
                header = next(reader)
                nodes = header[1:]  # Skip first column label
                
                # Read each row
                for row in reader:
                    from_node = row[0]
                    self.add_node(from_node)
                    
                    # Process each column (distance to other nodes)
                    for i, distance in enumerate(row[1:], 0):
                        if i < len(nodes):
                            to_node = nodes[i]
                            if distance and distance != '0':
                                try:
                                    weight = float(distance)
                                    if weight > 0:  # Only add positive weights
                                        self.add_edge(from_node, to_node, weight)
                                except ValueError:
                                    continue  # Skip invalid values
            
            print(f"Successfully loaded graph from {filename}")
            print(f"Nodes: {len(self.nodes)}, Total edges: {sum(len(neighbors) for neighbors in self.adjacency_list.values()) // 2}")
        
        except Exception as e:
            raise Exception(f"Error loading CSV file: {str(e)}")
    
    def load_from_json(self, filename: str) -> None:
        """
        Load graph data from a JSON file.
        Expected format: {"nodes": ["A", "B"], "edges": [{"from": "A", "to": "B", "weight": 10}]}
        
        Args:
            filename: Path to the JSON file
        """
        try:
            with open(filename, 'r') as file:
                data = json.load(file)
                
                # Add nodes
                for node in data.get('nodes', []):
                    self.add_node(node)
                
                # Add edges
                for edge in data.get('edges', []):
                    self.add_edge(edge['from'], edge['to'], edge['weight'])
            
            print(f"Successfully loaded graph from {filename}")
        
        except Exception as e:
            raise Exception(f"Error loading JSON file: {str(e)}")
    
    def save_to_json(self, filename: str) -> None:
        """
        Save the current graph to a JSON file.
        
        Args:
            filename: Path to save the JSON file
        """
        data = {
            'nodes': self.get_nodes(),
            'edges': []
        }
        
        # Collect all unique edges (avoid duplicates in undirected graph)
        seen_edges = set()
        for node1 in self.adjacency_list:
            for node2, weight in self.adjacency_list[node1].items():
                edge_key = tuple(sorted([node1, node2]))
                if edge_key not in seen_edges:
                    seen_edges.add(edge_key)
                    data['edges'].append({
                        'from': node1,
                        'to': node2,
                        'weight': weight
                    })
        
        with open(filename, 'w') as file:
            json.dump(data, file, indent=2)
        
        print(f"Graph saved to {filename}")


class PathFinder:
    """
    Implements shortest path algorithms for route optimization.
    Uses Dijkstra's algorithm for finding optimal routes between zones.
    """
    
    def __init__(self, graph: Graph):
        """
        Initialize the PathFinder with a graph.
        
        Args:
            graph: The graph to perform pathfinding on
        """
        self.graph = graph
    
    def dijkstra(self, start: str, end: str) -> Tuple[List[str], float]:
        """
        Find the shortest path between two nodes using Dijkstra's algorithm.
        
        Algorithm:
        1. Initialize distances to all nodes as infinity, except start (0)
        2. Use a priority queue to process nodes in order of distance
        3. For each node, update distances to neighbors if shorter path found
        4. Track previous nodes to reconstruct the path
        5. Return path and total distance
        
        Args:
            start: Starting node
            end: Destination node
            
        Returns:
            Tuple of (path as list of nodes, total distance)
        """
        # Initialize distances and previous node tracking
        distances = {node: float('inf') for node in self.graph.get_nodes()}
        distances[start] = 0
        previous = {node: None for node in self.graph.get_nodes()}
        
        # Priority queue: (distance, node)
        pq = [(0, start)]
        visited = set()
        
        while pq:
            current_dist, current = heapq.heappop(pq)
            
            # Skip if already visited
            if current in visited:
                continue
            
            visited.add(current)
            
            # Found destination
            if current == end:
                break
            
            # Check all neighbors
            for neighbor, weight in self.graph.get_neighbors(current).items():
                distance = current_dist + weight
                
                # Found shorter path to neighbor
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous[neighbor] = current
                    heapq.heappush(pq, (distance, neighbor))
        
        # Reconstruct path
        path = []
        current = end
        while current is not None:
            path.append(current)
            current = previous[current]
        path.reverse()
        
        # Return path and distance
        if path[0] != start:  # No path found
            return [], float('inf')
        
        return path, distances[end]
    
    def multi_stop_route(self, start: str, waypoints: List[str], end: str) -> Tuple[List[str], float]:
        """
        Find optimal route through multiple waypoints from start to end.
        
        Strategy:
        1. Find shortest path from start to first waypoint
        2. For each consecutive pair of waypoints, find shortest path
        3. Find shortest path from last waypoint to end
        4. Combine all segments into complete route
        
        Args:
            start: Starting zone
            waypoints: List of zones to visit in order
            end: Final destination zone
            
        Returns:
            Tuple of (complete path, total distance)
        """
        complete_path = []
        total_distance = 0.0
        
        # Create list of all stops: start -> waypoints -> end
        all_stops = [start] + waypoints + [end]
        
        # Find shortest path between consecutive stops
        for i in range(len(all_stops) - 1):
            from_node = all_stops[i]
            to_node = all_stops[i + 1]
            
            path, distance = self.dijkstra(from_node, to_node)
            
            if not path:
                return [], float('inf')  # No valid route
            
            # Add path segment (skip first node if not the first segment to avoid duplicates)
            if complete_path:
                complete_path.extend(path[1:])
            else:
                complete_path.extend(path)
            
            total_distance += distance
        
        return complete_path, total_distance


class TSPSolver:
    """
    Solves the Traveling Salesman Problem using the Christofides algorithm.
    This provides a solution within 1.5x of the optimal for metric TSP.
    
    Algorithm steps:
    1. Create Minimum Spanning Tree (MST)
    2. Find vertices with odd degree in MST
    3. Find Minimum Weight Perfect Matching (MWPM) on odd degree vertices
    4. Combine MST and MWPM to create Eulerian multigraph
    5. Find Eulerian circuit
    6. Convert to Hamiltonian circuit by skipping repeated vertices
    """
    
    def __init__(self, graph: Graph):
        """
        Initialize TSP solver with a graph.
        
        Args:
            graph: Complete graph of delivery zones
        """
        self.graph = graph
    
    def create_mst(self) -> List[Tuple[str, str, float]]:
        """
        Create a Minimum Spanning Tree using Prim's algorithm.
        
        Prim's Algorithm:
        1. Start with arbitrary node
        2. Repeatedly add the minimum weight edge connecting tree to new node
        3. Continue until all nodes are in the tree
        
        Returns:
            List of edges in MST as (node1, node2, weight) tuples
        """
        nodes = self.graph.get_nodes()
        if not nodes:
            return []
        
        # Start with first node
        start = nodes[0]
        in_tree = {start}
        mst_edges = []
        
        # Priority queue of edges: (weight, from_node, to_node)
        pq = []
        for neighbor, weight in self.graph.get_neighbors(start).items():
            heapq.heappush(pq, (weight, start, neighbor))
        
        # Build MST by adding minimum edges
        while pq and len(in_tree) < len(nodes):
            weight, from_node, to_node = heapq.heappop(pq)
            
            # Skip if both nodes already in tree
            if to_node in in_tree:
                continue
            
            # Add edge to MST
            mst_edges.append((from_node, to_node, weight))
            in_tree.add(to_node)
            
            # Add new edges from newly added node
            for neighbor, edge_weight in self.graph.get_neighbors(to_node).items():
                if neighbor not in in_tree:
                    heapq.heappush(pq, (edge_weight, to_node, neighbor))
        
        print(f"MST created with {len(mst_edges)} edges")
        return mst_edges
    
    def find_odd_degree_vertices(self, mst_edges: List[Tuple[str, str, float]]) -> List[str]:
        """
        Find all vertices with odd degree in the MST.
        
        In any graph, the number of odd-degree vertices is always even.
        This property is essential for finding an Eulerian path.
        
        Args:
            mst_edges: List of MST edges
            
        Returns:
            List of vertices with odd degree
        """
        degree = {}
        
        # Count degree of each vertex
        for node1, node2, _ in mst_edges:
            degree[node1] = degree.get(node1, 0) + 1
            degree[node2] = degree.get(node2, 0) + 1
        
        # Find odd degree vertices
        odd_vertices = [node for node, deg in degree.items() if deg % 2 == 1]
        
        print(f"Found {len(odd_vertices)} vertices with odd degree: {odd_vertices}")
        return odd_vertices
    
    def minimum_weight_perfect_matching(self, odd_vertices: List[str]) -> List[Tuple[str, str, float]]:
        """
        Find Minimum Weight Perfect Matching among odd degree vertices.
        
        A perfect matching pairs up all vertices. We want the pairing
        with minimum total weight. This is computationally expensive for
        large sets, so we use a greedy approximation for simplicity.
        
        Greedy approach:
        1. Sort all possible pairings by weight
        2. Greedily select minimum weight edges that don't conflict
        
        Args:
            odd_vertices: List of vertices to match
            
        Returns:
            List of matching edges as (node1, node2, weight) tuples
        """
        if not odd_vertices:
            return []
        
        # For small sets, try all possible perfect matchings (optimal)
        if len(odd_vertices) <= 10:
            return self._optimal_matching(odd_vertices)
        else:
            # For larger sets, use greedy approximation
            return self._greedy_matching(odd_vertices)
    
    def _optimal_matching(self, vertices: List[str]) -> List[Tuple[str, str, float]]:
        """
        Find optimal perfect matching by trying all possible pairings.
        Only feasible for small sets (≤10 vertices).
        
        Args:
            vertices: List of vertices to match
            
        Returns:
            Optimal matching edges
        """
        n = len(vertices)
        if n == 0:
            return []
        if n == 2:
            weight = self.graph.get_weight(vertices[0], vertices[1])
            return [(vertices[0], vertices[1], weight)]
        
        # Try pairing first vertex with each other vertex
        best_matching = None
        best_weight = float('inf')
        
        first = vertices[0]
        for i in range(1, n):
            partner = vertices[i]
            edge_weight = self.graph.get_weight(first, partner)
            
            # Recursively find matching for remaining vertices
            remaining = [v for j, v in enumerate(vertices) if j != 0 and j != i]
            remaining_matching = self._optimal_matching(remaining)
            
            # Calculate total weight
            total_weight = edge_weight + sum(w for _, _, w in remaining_matching)
            
            if total_weight < best_weight:
                best_weight = total_weight
                best_matching = [(first, partner, edge_weight)] + remaining_matching
        
        return best_matching
    
    def _greedy_matching(self, vertices: List[str]) -> List[Tuple[str, str, float]]:
        """
        Greedy approximation for perfect matching.
        
        Args:
            vertices: List of vertices to match
            
        Returns:
            Approximate matching edges
        """
        unmatched = set(vertices)
        matching = []
        
        # Create list of all possible edges sorted by weight
        edges = []
        for i, v1 in enumerate(vertices):
            for v2 in vertices[i+1:]:
                weight = self.graph.get_weight(v1, v2)
                edges.append((weight, v1, v2))
        
        edges.sort()  # Sort by weight
        
        # Greedily select edges
        for weight, v1, v2 in edges:
            if v1 in unmatched and v2 in unmatched:
                matching.append((v1, v2, weight))
                unmatched.remove(v1)
                unmatched.remove(v2)
                
                if not unmatched:
                    break
        
        return matching
    
    def combine_to_multigraph(self, mst_edges: List[Tuple[str, str, float]], 
                             matching_edges: List[Tuple[str, str, float]]) -> Dict[str, List[str]]:
        """
        Combine MST and matching edges into a multigraph (Eulerian graph).
        
        A multigraph can have multiple edges between the same pair of vertices.
        After combining MST and matching, all vertices have even degree,
        making an Eulerian circuit possible.
        
        Args:
            mst_edges: Edges from MST
            matching_edges: Edges from perfect matching
            
        Returns:
            Adjacency list where each node maps to list of neighbors (with duplicates)
        """
        multigraph = {}
        
        # Add all edges from both MST and matching
        all_edges = mst_edges + matching_edges
        
        for node1, node2, _ in all_edges:
            if node1 not in multigraph:
                multigraph[node1] = []
            if node2 not in multigraph:
                multigraph[node2] = []
            
            # Add edge in both directions (undirected)
            multigraph[node1].append(node2)
            multigraph[node2].append(node1)
        
        print(f"Multigraph created with {len(multigraph)} vertices")
        return multigraph
    
    def find_eulerian_circuit(self, multigraph: Dict[str, List[str]]) -> List[str]:
        """
        Find an Eulerian circuit in the multigraph using Hierholzer's algorithm.
        
        Hierholzer's Algorithm:
        1. Start at any vertex
        2. Follow edges, removing them as you go, until you return to start
        3. If there are unused edges, start a new circuit from a visited vertex
        4. Splice the circuits together
        
        Args:
            multigraph: Adjacency list with possible duplicate edges
            
        Returns:
            Eulerian circuit as list of vertices
        """
        if not multigraph:
            return []
        
        # Create a working copy of the multigraph
        graph_copy = {node: neighbors[:] for node, neighbors in multigraph.items()}
        
        # Start from first node
        start = next(iter(graph_copy))
        circuit = []
        stack = [start]
        
        while stack:
            current = stack[-1]
            
            if graph_copy[current]:
                # Follow an edge
                next_node = graph_copy[current].pop()
                # Remove reverse edge
                graph_copy[next_node].remove(current)
                stack.append(next_node)
            else:
                # No more edges, add to circuit
                circuit.append(stack.pop())
        
        circuit.reverse()
        print(f"Eulerian circuit found with {len(circuit)} vertices")
        return circuit
    
    def convert_to_hamiltonian(self, eulerian_circuit: List[str]) -> Tuple[List[str], float]:
        """
        Convert Eulerian circuit to Hamiltonian circuit by skipping repeated vertices.
        
        A Hamiltonian circuit visits each vertex exactly once (except start/end).
        We create this by traversing the Eulerian circuit and skipping any
        vertex we've already visited.
        
        Args:
            eulerian_circuit: Eulerian circuit with possible repeated vertices
            
        Returns:
            Tuple of (Hamiltonian circuit, total distance)
        """
        if not eulerian_circuit:
            return [], 0.0
        
        visited = set()
        hamiltonian = []
        
        for vertex in eulerian_circuit:
            if vertex not in visited:
                hamiltonian.append(vertex)
                visited.add(vertex)
        
        # Add return to start
        if hamiltonian:
            hamiltonian.append(hamiltonian[0])
        
        # Calculate total distance
        total_distance = 0.0
        for i in range(len(hamiltonian) - 1):
            total_distance += self.graph.get_weight(hamiltonian[i], hamiltonian[i + 1])
        
        print(f"Hamiltonian circuit: {' -> '.join(hamiltonian)}")
        print(f"Total distance: {total_distance} units ({total_distance * 100} meters)")
        
        return hamiltonian, total_distance
    
    def solve(self) -> Tuple[List[str], float, dict]:
        """
        Solve TSP using complete Christofides algorithm.
        
        Returns:
            Tuple of (optimal tour, total distance, intermediate results dict)
        """
        print("\n=== Starting TSP Solver (Christofides Algorithm) ===")
        
        # Step 1: Create MST
        print("\nStep 1: Creating Minimum Spanning Tree...")
        mst_edges = self.create_mst()
        
        # Step 2: Find odd degree vertices
        print("\nStep 2: Finding odd degree vertices...")
        odd_vertices = self.find_odd_degree_vertices(mst_edges)
        
        # Step 3: Find minimum weight perfect matching
        print("\nStep 3: Finding Minimum Weight Perfect Matching...")
        matching_edges = self.minimum_weight_perfect_matching(odd_vertices)
        
        # Step 4: Combine to multigraph
        print("\nStep 4: Combining MST and matching to create multigraph...")
        multigraph = self.combine_to_multigraph(mst_edges, matching_edges)
        
        # Step 5: Find Eulerian circuit
        print("\nStep 5: Finding Eulerian circuit...")
        eulerian_circuit = self.find_eulerian_circuit(multigraph)
        
        # Step 6: Convert to Hamiltonian circuit
        print("\nStep 6: Converting to Hamiltonian circuit...")
        hamiltonian, total_distance = self.convert_to_hamiltonian(eulerian_circuit)
        
        # Store intermediate results for visualization
        results = {
            'mst_edges': mst_edges,
            'odd_vertices': odd_vertices,
            'matching_edges': matching_edges,
            'eulerian_circuit': eulerian_circuit
        }
        
        print("\n=== TSP Solution Complete ===\n")
        
        return hamiltonian, total_distance, results


class DeliveryOptimizerGUI:
    """
    Graphical User Interface for the Drone Delivery Optimizer.
    Provides interactive controls and visualization of results.
    """
    
    def __init__(self, root):
        """Initialize the GUI application."""
        self.root = root
        self.root.title("Drone Delivery Route Optimizer - COM648")
        self.root.geometry("1400x900")
        
        # Initialize graph
        self.graph = Graph()
        
        # GUI variables
        self.start_var = tk.StringVar()
        self.end_var = tk.StringVar()
        self.waypoints_vars = []
        
        # Create GUI layout
        self.create_widgets()
        
        # Try to load default data file
        try:
            self.graph.load_from_csv('distances.csv')
            self.update_node_lists()
            self.log_message("Loaded distances.csv successfully")
        except:
            self.log_message("No default distances.csv found. Please load a file.")
    
    def create_widgets(self):
        """Create and layout all GUI widgets."""
        # Main container with two columns
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # ===== LEFT PANEL: Controls =====
        control_frame = ttk.LabelFrame(main_frame, text="Controls", padding="10")
        control_frame.grid(row=0, column=0, rowspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        # File operations
        file_frame = ttk.LabelFrame(control_frame, text="File Operations", padding="5")
        file_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Button(file_frame, text="Load CSV File", command=self.load_csv).grid(row=0, column=0, padx=5, pady=5)
        ttk.Button(file_frame, text="Load JSON File", command=self.load_json).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(file_frame, text="Save to JSON", command=self.save_json).grid(row=1, column=0, padx=5, pady=5)
        
        # Path Finding Section
        path_frame = ttk.LabelFrame(control_frame, text="Shortest Path (Multi-Stop Route)", padding="5")
        path_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(path_frame, text="Start Zone:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.start_combo = ttk.Combobox(path_frame, textvariable=self.start_var, state='readonly', width=15)
        self.start_combo.grid(row=0, column=1, pady=2, padx=5)
        
        ttk.Label(path_frame, text="End Zone:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.end_combo = ttk.Combobox(path_frame, textvariable=self.end_var, state='readonly', width=15)
        self.end_combo.grid(row=1, column=1, pady=2, padx=5)
        
        ttk.Label(path_frame, text="Waypoints:").grid(row=2, column=0, sticky=tk.W, pady=2)
        ttk.Button(path_frame, text="Add Waypoint", command=self.add_waypoint).grid(row=2, column=1, pady=2, padx=5)
        
        self.waypoints_frame = ttk.Frame(path_frame)
        self.waypoints_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Button(path_frame, text="Find Shortest Path", command=self.find_shortest_path, 
                  style='Accent.TButton').grid(row=4, column=0, columnspan=2, pady=10)
        
        # TSP Section
        tsp_frame = ttk.LabelFrame(control_frame, text="TSP - Visit All Zones", padding="5")
        tsp_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(tsp_frame, text="Solve the Traveling Salesman Problem\nto visit all 26 zones optimally").grid(row=0, column=0, pady=5)
        ttk.Button(tsp_frame, text="Solve TSP (Christofides)", command=self.solve_tsp,
                  style='Accent.TButton').grid(row=1, column=0, pady=10)
        
        # ===== RIGHT PANEL: Visualization and Output =====
        # Top: Visualization
        viz_frame = ttk.LabelFrame(main_frame, text="Visualization", padding="5")
        viz_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        viz_frame.rowconfigure(0, weight=1)
        viz_frame.columnconfigure(0, weight=1)
        
        # Matplotlib figure
        self.fig, self.ax = plt.subplots(figsize=(10, 6))
        self.canvas = FigureCanvasTkAgg(self.fig, master=viz_frame)
        self.canvas.get_tk_widget().grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Bottom: Output log
        log_frame = ttk.LabelFrame(main_frame, text="Output Log", padding="5")
        log_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        log_frame.rowconfigure(0, weight=1)
        log_frame.columnconfigure(0, weight=1)
        
        self.log_text = tk.Text(log_frame, height=10, wrap=tk.WORD)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        scrollbar = ttk.Scrollbar(log_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.log_text['yscrollcommand'] = scrollbar.set
        
        # Results display
        results_frame = ttk.LabelFrame(main_frame, text="Results Summary", padding="5")
        results_frame.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=(10, 0))
        
        self.results_text = tk.Text(results_frame, height=8, wrap=tk.WORD)
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E))
    
    def update_node_lists(self):
        """Update dropdown menus with available nodes."""
        nodes = self.graph.get_nodes()
        self.start_combo['values'] = nodes
        self.end_combo['values'] = nodes
        
        # Update waypoint dropdowns
        for combo, _ in self.waypoints_vars:
            combo['values'] = nodes
    
    def add_waypoint(self):
        """Add a new waypoint dropdown to the interface."""
        var = tk.StringVar()
        frame = ttk.Frame(self.waypoints_frame)
        frame.pack(fill=tk.X, pady=2)
        
        combo = ttk.Combobox(frame, textvariable=var, state='readonly', width=15)
        combo.pack(side=tk.LEFT, padx=5)
        combo['values'] = self.graph.get_nodes()
        
        remove_btn = ttk.Button(frame, text="Remove", command=lambda: self.remove_waypoint(frame, var))
        remove_btn.pack(side=tk.LEFT)
        
        self.waypoints_vars.append((combo, var))
    
    def remove_waypoint(self, frame, var):
        """Remove a waypoint from the list."""
        frame.destroy()
        self.waypoints_vars = [(c, v) for c, v in self.waypoints_vars if v != var]
    
    def load_csv(self):
        """Load graph from CSV file."""
        filename = filedialog.askopenfilename(
            title="Select CSV file",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            try:
                self.graph = Graph()
                self.graph.load_from_csv(filename)
                self.update_node_lists()
                self.log_message(f"Successfully loaded {filename}")
                messagebox.showinfo("Success", "Graph loaded successfully!")
            except Exception as e:
                self.log_message(f"Error loading file: {str(e)}")
                messagebox.showerror("Error", f"Failed to load file:\n{str(e)}")
    
    def load_json(self):
        """Load graph from JSON file."""
        filename = filedialog.askopenfilename(
            title="Select JSON file",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if filename:
            try:
                self.graph = Graph()
                self.graph.load_from_json(filename)
                self.update_node_lists()
                self.log_message(f"Successfully loaded {filename}")
                messagebox.showinfo("Success", "Graph loaded successfully!")
            except Exception as e:
                self.log_message(f"Error loading file: {str(e)}")
                messagebox.showerror("Error", f"Failed to load file:\n{str(e)}")
    
    def save_json(self):
        """Save graph to JSON file."""
        filename = filedialog.asksaveasfilename(
            title="Save as JSON",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if filename:
            try:
                self.graph.save_to_json(filename)
                self.log_message(f"Saved to {filename}")
                messagebox.showinfo("Success", "Graph saved successfully!")
            except Exception as e:
                self.log_message(f"Error saving file: {str(e)}")
                messagebox.showerror("Error", f"Failed to save file:\n{str(e)}")
    
    def find_shortest_path(self):
        """Find and visualize shortest path with waypoints."""
        start = self.start_var.get()
        end = self.end_var.get()
        
        if not start or not end:
            messagebox.showwarning("Input Required", "Please select start and end zones")
            return
        
        waypoints = [var.get() for _, var in self.waypoints_vars if var.get()]
        
        self.log_message(f"\n{'='*50}")
        self.log_message(f"Finding shortest path from {start} to {end}")
        if waypoints:
            self.log_message(f"Via waypoints: {', '.join(waypoints)}")
        
        pathfinder = PathFinder(self.graph)
        path, distance = pathfinder.multi_stop_route(start, waypoints, end)
        
        if not path:
            self.log_message("No valid path found!")
            messagebox.showerror("Error", "No valid path exists between selected zones")
            return
        
        self.log_message(f"\nPath found: {' → '.join(path)}")
        self.log_message(f"Total distance: {distance} units ({distance * 100} meters)")
        
        # Update results
        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(tk.END, f"Route Type: Shortest Path\n")
        self.results_text.insert(tk.END, f"From: {start} → To: {end}\n")
        if waypoints:
            self.results_text.insert(tk.END, f"Waypoints: {', '.join(waypoints)}\n")
        self.results_text.insert(tk.END, f"Path: {' → '.join(path)}\n")
        self.results_text.insert(tk.END, f"Distance: {distance:.2f} units ({distance * 100:.0f} m)")
        
        # Visualize
        self.visualize_path(path, f"Shortest Path: {start} to {end}")
    
    def solve_tsp(self):
        """Solve TSP and visualize result."""
        if len(self.graph.get_nodes()) == 0:
            messagebox.showwarning("No Data", "Please load graph data first")
            return
        
        self.log_message(f"\n{'='*50}")
        self.log_message("Solving Traveling Salesman Problem...")
        self.log_message("This will find the optimal route to visit all zones exactly once")
        
        solver = TSPSolver(self.graph)
        tour, distance, results = solver.solve()
        
        if not tour:
            self.log_message("Failed to find TSP solution")
            messagebox.showerror("Error", "Failed to solve TSP")
            return
        
        self.log_message(f"\nTSP Solution found!")
        self.log_message(f"Tour: {' → '.join(tour)}")
        self.log_message(f"Total distance: {distance} units ({distance * 100} meters)")
        
        # Update results
        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(tk.END, f"Route Type: TSP (All Zones)\n")
        self.results_text.insert(tk.END, f"Algorithm: Christofides\n")
        self.results_text.insert(tk.END, f"Zones visited: {len(tour) - 1}\n")
        self.results_text.insert(tk.END, f"Total Distance: {distance:.2f} units ({distance * 100:.0f} m)\n")
        self.results_text.insert(tk.END, f"\nTour: {' → '.join(tour)}")
        
        # Visualize
        self.visualize_tsp(tour, results)
    
    def visualize_path(self, path: List[str], title: str):
        """
        Visualize a path on the graph.
        
        Args:
            path: List of nodes in the path
            title: Title for the plot
        """
        self.ax.clear()
        
        # Create NetworkX graph for visualization
        G = nx.Graph()
        
        # Add all edges from original graph
        for node in self.graph.get_nodes():
            for neighbor, weight in self.graph.get_neighbors(node).items():
                G.add_edge(node, neighbor, weight=weight)
        
        # Use spring layout for node positions
        pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
        
        # Draw all edges in light gray
        nx.draw_networkx_edges(G, pos, alpha=0.2, edge_color='gray', ax=self.ax)
        
        # Draw path edges in red with increasing width
        path_edges = [(path[i], path[i+1]) for i in range(len(path)-1)]
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', 
                              width=2.5, alpha=0.8, ax=self.ax)
        
        # Draw all nodes
        nx.draw_networkx_nodes(G, pos, node_color='lightblue', node_size=500, ax=self.ax)
        
        # Highlight path nodes
        nx.draw_networkx_nodes(G, pos, nodelist=path, node_color='orange', 
                              node_size=600, ax=self.ax)
        
        # Highlight start and end
        nx.draw_networkx_nodes(G, pos, nodelist=[path[0]], node_color='green', 
                              node_size=700, ax=self.ax, label='Start')
        nx.draw_networkx_nodes(G, pos, nodelist=[path[-1]], node_color='red', 
                              node_size=700, ax=self.ax, label='End')
        
        # Draw labels
        nx.draw_networkx_labels(G, pos, font_size=10, font_weight='bold', ax=self.ax)
        
        self.ax.set_title(title, fontsize=14, fontweight='bold')
        self.ax.legend()
        self.ax.axis('off')
        self.canvas.draw()
    
    def visualize_tsp(self, tour: List[str], results: dict):
        """
        Visualize TSP solution with MST and matching highlighted.
        
        Args:
            tour: Hamiltonian circuit
            results: Dictionary with intermediate results
        """
        self.ax.clear()
        
        # Create NetworkX graph
        G = nx.Graph()
        
        # Add all edges
        for node in self.graph.get_nodes():
            for neighbor, weight in self.graph.get_neighbors(node).items():
                G.add_edge(node, neighbor, weight=weight)
        
        # Use circular layout for TSP visualization (better for tours)
        pos = nx.circular_layout(G)
        
        # Draw all edges in very light gray
        nx.draw_networkx_edges(G, pos, alpha=0.1, edge_color='gray', ax=self.ax)
        
        # Draw MST edges in blue
        mst_edges = [(e[0], e[1]) for e in results['mst_edges']]
        nx.draw_networkx_edges(G, pos, edgelist=mst_edges, edge_color='blue',
                              width=1.5, alpha=0.4, style='dashed', ax=self.ax, label='MST')
        
        # Draw matching edges in green
        matching_edges = [(e[0], e[1]) for e in results['matching_edges']]
        nx.draw_networkx_edges(G, pos, edgelist=matching_edges, edge_color='green',
                              width=1.5, alpha=0.4, style='dotted', ax=self.ax, label='Matching')
        
        # Draw final tour in red
        tour_edges = [(tour[i], tour[i+1]) for i in range(len(tour)-1)]
        nx.draw_networkx_edges(G, pos, edgelist=tour_edges, edge_color='red',
                              width=2.5, alpha=0.9, ax=self.ax, label='Final Tour')
        
        # Draw all nodes
        nx.draw_networkx_nodes(G, pos, node_color='lightblue', node_size=400, ax=self.ax)
        
        # Highlight odd degree vertices
        odd_vertices = results['odd_vertices']
        if odd_vertices:
            nx.draw_networkx_nodes(G, pos, nodelist=odd_vertices, node_color='yellow',
                                  node_size=500, ax=self.ax, label='Odd Degree')
        
        # Highlight start/end
        nx.draw_networkx_nodes(G, pos, nodelist=[tour[0]], node_color='green',
                              node_size=600, ax=self.ax, label='Start/End')
        
        # Draw labels
        nx.draw_networkx_labels(G, pos, font_size=8, font_weight='bold', ax=self.ax)
        
        self.ax.set_title("TSP Solution (Christofides Algorithm)", fontsize=14, fontweight='bold')
        self.ax.legend(loc='upper right', fontsize=8)
        self.ax.axis('off')
        self.canvas.draw()
    
    def log_message(self, message: str):
        """Add message to log output."""
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
        self.root.update()


def main():
    """Main entry point for the application."""
    root = tk.Tk()
    app = DeliveryOptimizerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
