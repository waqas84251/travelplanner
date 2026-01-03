"""
Travel Planner - Graph Data Structure and Algorithms
=====================================================
This module implements a Graph class with BFS and Dijkstra's algorithms
for finding shortest paths between cities.

Author: Travel Planner Team
Date: 2025-12-19
"""

from collections import deque, defaultdict
import heapq
from typing import List, Tuple, Dict, Optional


class Graph:
    """
    Graph data structure using adjacency list representation.
    
    This class represents a weighted, undirected graph where:
    - Nodes represent cities
    - Edges represent routes between cities
    - Edge weights represent distances
    """
    
    def __init__(self):
        """Initialize an empty graph using adjacency list."""
        # Dictionary where key = city name, value = list of (neighbor, distance) tuples
        self.adjacency_list: Dict[str, List[Tuple[str, float]]] = defaultdict(list)
        self.cities = set()  # Set of all cities in the graph
    
    def add_city(self, city: str) -> None:
        """
        Add a city (node) to the graph.
        
        Args:
            city (str): Name of the city to add
        """
        if not city or not isinstance(city, str):
            raise ValueError("City name must be a non-empty string")
        
        city = city.strip()
        self.cities.add(city)
        # Initialize adjacency list for this city if not exists
        if city not in self.adjacency_list:
            self.adjacency_list[city] = []
    
    def add_route(self, city1: str, city2: str, distance: float) -> None:
        """
        Add a bidirectional route (edge) between two cities with a distance (weight).
        
        Args:
            city1 (str): First city
            city2 (str): Second city
            distance (float): Distance between the cities (must be positive)
        
        Raises:
            ValueError: If distance is negative or cities are invalid
        """
        if not city1 or not city2:
            raise ValueError("City names cannot be empty")
        
        if distance < 0:
            raise ValueError("Distance must be non-negative")
        
        city1 = city1.strip()
        city2 = city2.strip()
        
        # Add both cities to the graph
        self.add_city(city1)
        self.add_city(city2)
        
        # Add bidirectional edges (undirected graph)
        self.adjacency_list[city1].append((city2, distance))
        self.adjacency_list[city2].append((city1, distance))
    
    def bfs(self, source: str, destination: str) -> Tuple[Optional[List[str]], Optional[float]]:
        """
        Breadth-First Search (BFS) algorithm for finding shortest path.
        
        BFS finds the shortest path in terms of NUMBER OF EDGES (hops),
        not considering edge weights. Useful for unweighted graphs.
        
        Algorithm:
        1. Start from source city
        2. Explore all neighbors level by level
        3. Track parent of each city to reconstruct path
        4. Stop when destination is found
        
        Time Complexity: O(V + E) where V = vertices, E = edges
        Space Complexity: O(V)
        
        Args:
            source (str): Starting city
            destination (str): Target city
        
        Returns:
            Tuple[Optional[List[str]], Optional[float]]: 
                - List of cities in the shortest path (or None if no path exists)
                - Total distance (or None if no path exists)
        """
        source = source.strip()
        destination = destination.strip()
        
        # Validate input
        if source not in self.cities:
            raise ValueError(f"Source city '{source}' not found in graph")
        if destination not in self.cities:
            raise ValueError(f"Destination city '{destination}' not found in graph")
        
        # Special case: source and destination are the same
        if source == destination:
            return [source], 0.0
        
        # BFS initialization
        queue = deque([source])  # Queue for BFS traversal
        visited = {source}  # Set of visited cities
        parent = {source: None}  # Track parent of each city for path reconstruction
        
        # BFS traversal
        while queue:
            current_city = queue.popleft()
            
            # Explore all neighbors
            for neighbor, _ in self.adjacency_list[current_city]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent[neighbor] = current_city
                    queue.append(neighbor)
                    
                    # Check if we reached the destination
                    if neighbor == destination:
                        # Reconstruct path from destination to source
                        path = self._reconstruct_path(parent, source, destination)
                        # Calculate total distance along the path
                        total_distance = self._calculate_path_distance(path)
                        return path, total_distance
        
        # No path found
        return None, None
    
    def dijkstra(self, source: str, destination: str) -> Tuple[Optional[List[str]], Optional[float]]:
        """
        Dijkstra's algorithm for finding shortest weighted path.
        
        Dijkstra finds the shortest path considering EDGE WEIGHTS (distances).
        Uses a priority queue (min-heap) to always explore the closest unvisited city.
        
        Algorithm:
        1. Initialize distances to all cities as infinity, except source (0)
        2. Use min-heap to get city with smallest distance
        3. For each neighbor, if new path is shorter, update distance
        4. Track parent to reconstruct path
        5. Continue until destination is reached or all cities explored
        
        Time Complexity: O((V + E) log V) with binary heap
        Space Complexity: O(V)
        
        Args:
            source (str): Starting city
            destination (str): Target city
        
        Returns:
            Tuple[Optional[List[str]], Optional[float]]: 
                - List of cities in the shortest path (or None if no path exists)
                - Total distance (or None if no path exists)
        """
        source = source.strip()
        destination = destination.strip()
        
        # Validate input
        if source not in self.cities:
            raise ValueError(f"Source city '{source}' not found in graph")
        if destination not in self.cities:
            raise ValueError(f"Destination city '{destination}' not found in graph")
        
        # Special case: source and destination are the same
        if source == destination:
            return [source], 0.0
        
        # Dijkstra initialization
        distances = {city: float('infinity') for city in self.cities}
        distances[source] = 0
        parent = {source: None}
        
        # Priority queue: (distance, city)
        # Python's heapq implements a min-heap
        pq = [(0, source)]
        visited = set()
        
        while pq:
            current_distance, current_city = heapq.heappop(pq)
            
            # Skip if already visited (can happen due to duplicate entries in heap)
            if current_city in visited:
                continue
            
            visited.add(current_city)
            
            # If we reached destination, reconstruct and return path
            if current_city == destination:
                path = self._reconstruct_path(parent, source, destination)
                return path, distances[destination]
            
            # Explore neighbors
            for neighbor, edge_distance in self.adjacency_list[current_city]:
                if neighbor not in visited:
                    # Calculate new distance to neighbor through current city
                    new_distance = current_distance + edge_distance
                    
                    # If this path is shorter, update distance and parent
                    if new_distance < distances[neighbor]:
                        distances[neighbor] = new_distance
                        parent[neighbor] = current_city
                        heapq.heappush(pq, (new_distance, neighbor))
        
        # No path found
        return None, None
    
    def _reconstruct_path(self, parent: Dict[str, Optional[str]], 
                         source: str, destination: str) -> List[str]:
        """
        Reconstruct path from source to destination using parent dictionary.
        
        Args:
            parent: Dictionary mapping each city to its parent in the path
            source: Starting city
            destination: Ending city
        
        Returns:
            List of cities from source to destination
        """
        path = []
        current = destination
        
        # Trace back from destination to source
        while current is not None:
            path.append(current)
            current = parent[current]
        
        # Reverse to get path from source to destination
        path.reverse()
        return path
    
    def _calculate_path_distance(self, path: List[str]) -> float:
        """
        Calculate total distance along a given path.
        
        Args:
            path: List of cities in order
        
        Returns:
            Total distance of the path
        """
        total_distance = 0.0
        
        # Sum up distances between consecutive cities in path
        for i in range(len(path) - 1):
            city1 = path[i]
            city2 = path[i + 1]
            
            # Find the edge distance between city1 and city2
            for neighbor, distance in self.adjacency_list[city1]:
                if neighbor == city2:
                    total_distance += distance
                    break
        
        return total_distance
    
    def get_all_cities(self) -> List[str]:
        """
        Get list of all cities in the graph.
        
        Returns:
            Sorted list of city names
        """
        return sorted(list(self.cities))
    
    def get_routes(self) -> List[Tuple[str, str, float]]:
        """
        Get all routes (edges) in the graph.
        
        Returns:
            List of tuples (city1, city2, distance)
        """
        routes = []
        seen = set()
        
        for city1, neighbors in self.adjacency_list.items():
            for city2, distance in neighbors:
                # Avoid duplicates (since graph is undirected)
                edge = tuple(sorted([city1, city2]))
                if edge not in seen:
                    seen.add(edge)
                    routes.append((city1, city2, distance))
        
        return routes
    
    def __str__(self) -> str:
        """String representation of the graph."""
        result = "Graph:\n"
        for city in sorted(self.cities):
            neighbors = self.adjacency_list[city]
            result += f"  {city}: {neighbors}\n"
        return result


# Example usage and testing
if __name__ == "__main__":
    print("=" * 60)
    print("Travel Planner - Graph Algorithms Demo")
    print("=" * 60)
    
    # Create a sample graph
    g = Graph()
    
    # Add routes between cities
    print("\n📍 Adding cities and routes...")
    g.add_route("New York", "Boston", 215)
    g.add_route("New York", "Philadelphia", 95)
    g.add_route("Philadelphia", "Washington DC", 140)
    g.add_route("Boston", "Philadelphia", 310)
    g.add_route("New York", "Washington DC", 225)
    
    print(f"Cities: {', '.join(g.get_all_cities())}")
    print(f"\nRoutes:")
    for city1, city2, dist in g.get_routes():
        print(f"  {city1} ↔ {city2}: {dist} miles")
    
    # Test BFS
    print("\n" + "=" * 60)
    print("🔍 BFS Algorithm (Shortest Path by Number of Hops)")
    print("=" * 60)
    source = "Boston"
    destination = "Washington DC"
    path, distance = g.bfs(source, destination)
    
    if path:
        print(f"Source: {source}")
        print(f"Destination: {destination}")
        print(f"Path: {' → '.join(path)}")
        print(f"Total Distance: {distance} miles")
        print(f"Number of Hops: {len(path) - 1}")
    else:
        print(f"No path found from {source} to {destination}")
    
    # Test Dijkstra
    print("\n" + "=" * 60)
    print("🎯 Dijkstra's Algorithm (Shortest Path by Distance)")
    print("=" * 60)
    path, distance = g.dijkstra(source, destination)
    
    if path:
        print(f"Source: {source}")
        print(f"Destination: {destination}")
        print(f"Path: {' → '.join(path)}")
        print(f"Total Distance: {distance} miles")
        print(f"Number of Hops: {len(path) - 1}")
    else:
        print(f"No path found from {source} to {destination}")
    
    print("\n" + "=" * 60)
