"""
Travel Planner - Comprehensive Test Suite
==========================================
Automated tests to verify all functionality works correctly.

Run this script to test:
- Graph algorithms (BFS and Dijkstra)
- Flask API endpoints
- Input validation
- Error handling
"""

import requests
import json
from graph import Graph

# ANSI color codes for pretty output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'
BOLD = '\033[1m'

def print_header(text):
    """Print a formatted header."""
    print(f"\n{BOLD}{BLUE}{'=' * 70}{RESET}")
    print(f"{BOLD}{BLUE}{text.center(70)}{RESET}")
    print(f"{BOLD}{BLUE}{'=' * 70}{RESET}\n")

def print_test(test_name):
    """Print test name."""
    print(f"{YELLOW}Testing:{RESET} {test_name}")

def print_pass(message):
    """Print success message."""
    print(f"  {GREEN}✓ PASS:{RESET} {message}")

def print_fail(message):
    """Print failure message."""
    print(f"  {RED}✗ FAIL:{RESET} {message}")

def print_info(message):
    """Print info message."""
    print(f"  {BLUE}ℹ INFO:{RESET} {message}")


# ============================================
# Test 1: Graph Class and Algorithms
# ============================================
def test_graph_algorithms():
    """Test the Graph class and both algorithms."""
    print_header("TEST 1: Graph Algorithms")
    
    # Create test graph
    print_test("Creating graph with sample cities and routes")
    g = Graph()
    
    try:
        g.add_route("New York", "Boston", 215)
        g.add_route("New York", "Philadelphia", 95)
        g.add_route("Philadelphia", "Washington DC", 140)
        g.add_route("Boston", "Philadelphia", 310)
        g.add_route("New York", "Washington DC", 225)
        print_pass("Graph created successfully")
        print_info(f"Cities: {', '.join(g.get_all_cities())}")
        print_info(f"Routes: {len(g.get_routes())} connections")
    except Exception as e:
        print_fail(f"Graph creation failed: {e}")
        return False
    
    # Test BFS
    print_test("BFS Algorithm: Boston → Washington DC")
    try:
        path, distance = g.bfs("Boston", "Washington DC")
        if path:
            print_pass(f"Path found: {' → '.join(path)}")
            print_info(f"Distance: {distance} km")
            print_info(f"Hops: {len(path) - 1}")
        else:
            print_fail("No path found")
            return False
    except Exception as e:
        print_fail(f"BFS failed: {e}")
        return False
    
    # Test Dijkstra
    print_test("Dijkstra's Algorithm: Boston → Washington DC")
    try:
        path, distance = g.dijkstra("Boston", "Washington DC")
        if path:
            print_pass(f"Path found: {' → '.join(path)}")
            print_info(f"Distance: {distance} km")
            print_info(f"Hops: {len(path) - 1}")
        else:
            print_fail("No path found")
            return False
    except Exception as e:
        print_fail(f"Dijkstra failed: {e}")
        return False
    
    # Test same source and destination
    print_test("Edge case: Same source and destination")
    try:
        path, distance = g.dijkstra("Boston", "Boston")
        if path == ["Boston"] and distance == 0:
            print_pass("Correctly returns single city with 0 distance")
        else:
            print_fail(f"Unexpected result: {path}, {distance}")
            return False
    except Exception as e:
        print_fail(f"Same city test failed: {e}")
        return False
    
    # Test invalid city
    print_test("Error handling: Invalid city name")
    try:
        path, distance = g.dijkstra("Boston", "InvalidCity")
        print_fail("Should have raised ValueError")
        return False
    except ValueError as e:
        print_pass(f"Correctly raised error: {e}")
    except Exception as e:
        print_fail(f"Unexpected error: {e}")
        return False
    
    return True


# ============================================
# Test 2: Flask API Endpoints
# ============================================
def test_flask_api():
    """Test the Flask API endpoints."""
    print_header("TEST 2: Flask API Endpoints")
    
    base_url = "http://localhost:5000"
    
    # Test health check
    print_test("Health check endpoint")
    try:
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print_pass(f"Health check passed: {data.get('status')}")
        else:
            print_fail(f"Health check failed with status {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print_fail(f"Cannot connect to server: {e}")
        print_info("Make sure Flask server is running: python app.py")
        return False
    
    # Test successful route calculation (Dijkstra)
    print_test("Valid route calculation (Dijkstra)")
    payload = {
        "cities": ["New York", "Boston", "Philadelphia", "Washington DC"],
        "routes": [
            {"from": "New York", "to": "Boston", "distance": 215},
            {"from": "New York", "to": "Philadelphia", "distance": 95},
            {"from": "Philadelphia", "to": "Washington DC", "distance": 140},
            {"from": "Boston", "to": "Philadelphia", "distance": 310},
            {"from": "New York", "to": "Washington DC", "distance": 225}
        ],
        "source": "Boston",
        "destination": "Washington DC",
        "algorithm": "dijkstra"
    }
    
    try:
        response = requests.post(f"{base_url}/calculate", json=payload, timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print_pass("Route calculated successfully")
                print_info(f"Path: {' → '.join(data['path'])}")
                print_info(f"Distance: {data['distance']} km")
                print_info(f"Hops: {data['hops']}")
                print_info(f"Algorithm: {data['algorithm']}")
            else:
                print_fail(f"API returned error: {data.get('error')}")
                return False
        else:
            print_fail(f"Request failed with status {response.status_code}")
            return False
    except Exception as e:
        print_fail(f"Request failed: {e}")
        return False
    
    # Test BFS algorithm
    print_test("Valid route calculation (BFS)")
    payload["algorithm"] = "bfs"
    
    try:
        response = requests.post(f"{base_url}/calculate", json=payload, timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print_pass("BFS route calculated successfully")
                print_info(f"Path: {' → '.join(data['path'])}")
                print_info(f"Distance: {data['distance']} km")
            else:
                print_fail(f"API returned error: {data.get('error')}")
                return False
        else:
            print_fail(f"Request failed with status {response.status_code}")
            return False
    except Exception as e:
        print_fail(f"Request failed: {e}")
        return False
    
    # Test error handling: No cities
    print_test("Error handling: No cities provided")
    payload_error = {
        "cities": [],
        "routes": [],
        "source": "Boston",
        "destination": "Washington DC",
        "algorithm": "dijkstra"
    }
    
    try:
        response = requests.post(f"{base_url}/calculate", json=payload_error, timeout=5)
        data = response.json()
        if not data.get('success'):
            print_pass(f"Correctly returned error: {data.get('error')}")
        else:
            print_fail("Should have returned an error")
            return False
    except Exception as e:
        print_fail(f"Request failed: {e}")
        return False
    
    # Test error handling: No path exists
    print_test("Error handling: No path between cities")
    payload_no_path = {
        "cities": ["New York", "Boston", "Los Angeles"],
        "routes": [
            {"from": "New York", "to": "Boston", "distance": 215}
        ],
        "source": "Boston",
        "destination": "Los Angeles",
        "algorithm": "dijkstra"
    }
    
    try:
        response = requests.post(f"{base_url}/calculate", json=payload_no_path, timeout=5)
        data = response.json()
        if not data.get('success'):
            print_pass(f"Correctly returned error: {data.get('error')}")
        else:
            print_fail("Should have returned an error for disconnected cities")
            return False
    except Exception as e:
        print_fail(f"Request failed: {e}")
        return False
    
    # Test error handling: Negative distance
    print_test("Error handling: Negative distance")
    payload_negative = {
        "cities": ["New York", "Boston"],
        "routes": [
            {"from": "New York", "to": "Boston", "distance": -100}
        ],
        "source": "New York",
        "destination": "Boston",
        "algorithm": "dijkstra"
    }
    
    try:
        response = requests.post(f"{base_url}/calculate", json=payload_negative, timeout=5)
        data = response.json()
        if not data.get('success'):
            print_pass(f"Correctly rejected negative distance: {data.get('error')}")
        else:
            print_fail("Should have rejected negative distance")
            return False
    except Exception as e:
        print_fail(f"Request failed: {e}")
        return False
    
    return True


# ============================================
# Test 3: Complex Graph Scenarios
# ============================================
def test_complex_scenarios():
    """Test complex graph scenarios."""
    print_header("TEST 3: Complex Scenarios")
    
    # Test larger graph
    print_test("Larger graph with 6 cities")
    g = Graph()
    
    try:
        # Create a more complex graph
        g.add_route("A", "B", 10)
        g.add_route("A", "C", 15)
        g.add_route("B", "D", 12)
        g.add_route("B", "E", 15)
        g.add_route("C", "E", 10)
        g.add_route("D", "F", 5)
        g.add_route("E", "F", 5)
        
        path, distance = g.dijkstra("A", "F")
        print_pass(f"Path found: {' → '.join(path)}")
        print_info(f"Distance: {distance} km")
        
        # Verify it's the optimal path
        # A -> B -> D -> F = 10 + 12 + 5 = 27 (correct)
        # Alternative: A -> C -> E -> F = 15 + 10 + 5 = 30 (longer)
        if distance == 27:
            print_pass("Optimal path confirmed (A → B → D → F = 27)")
        else:
            print_fail(f"Expected distance 27, got {distance}")
            return False
    except Exception as e:
        print_fail(f"Complex graph test failed: {e}")
        return False
    
    # Test BFS vs Dijkstra difference
    print_test("BFS vs Dijkstra comparison")
    g2 = Graph()
    
    try:
        # Create graph where BFS and Dijkstra give different results
        # BFS will take: Start -> A -> B -> End (3 hops)
        # Dijkstra will take: Start -> C -> End (longer distance but fewer hops doesn't matter)
        g2.add_route("Start", "A", 1)
        g2.add_route("A", "B", 1)
        g2.add_route("B", "End", 1)
        g2.add_route("Start", "C", 100)
        g2.add_route("C", "End", 1)
        
        bfs_path, bfs_dist = g2.bfs("Start", "End")
        dijk_path, dijk_dist = g2.dijkstra("Start", "End")
        
        print_info(f"BFS: {' → '.join(bfs_path)} ({bfs_dist} km, {len(bfs_path)-1} hops)")
        print_info(f"Dijkstra: {' → '.join(dijk_path)} ({dijk_dist} km, {len(dijk_path)-1} hops)")
        
        # BFS finds path with fewer hops: Start -> C -> End (2 hops, 101 km)
        # Dijkstra finds path with shorter distance: Start -> A -> B -> End (3 hops, 3 km)
        # This demonstrates the key difference between the algorithms!
        if len(bfs_path) < len(dijk_path) and dijk_dist < bfs_dist:
            print_pass("Correct! BFS minimizes hops, Dijkstra minimizes distance")
            print_info(f"BFS: {len(bfs_path)-1} hops (shorter path)")
            print_info(f"Dijkstra: {dijk_dist} km (shorter distance)")
        else:
            print_fail(f"Unexpected results: BFS={bfs_dist}, Dijkstra={dijk_dist}")
            return False
    except Exception as e:
        print_fail(f"BFS vs Dijkstra test failed: {e}")
        return False
    
    return True


# ============================================
# Main Test Runner
# ============================================
def main():
    """Run all tests."""
    print(f"\n{BOLD}{GREEN}")
    print("╔════════════════════════════════════════════════════════════════════╗")
    print("║         TRAVEL PLANNER - COMPREHENSIVE TEST SUITE                 ║")
    print("║                    Automated Testing                               ║")
    print("╚════════════════════════════════════════════════════════════════════╝")
    print(f"{RESET}\n")
    
    results = []
    
    # Run all tests
    results.append(("Graph Algorithms", test_graph_algorithms()))
    results.append(("Flask API Endpoints", test_flask_api()))
    results.append(("Complex Scenarios", test_complex_scenarios()))
    
    # Print summary
    print_header("TEST SUMMARY")
    
    total_tests = len(results)
    passed_tests = sum(1 for _, result in results if result)
    
    for test_name, result in results:
        status = f"{GREEN}✓ PASSED{RESET}" if result else f"{RED}✗ FAILED{RESET}"
        print(f"  {test_name}: {status}")
    
    print(f"\n{BOLD}Total: {passed_tests}/{total_tests} tests passed{RESET}")
    
    if passed_tests == total_tests:
        print(f"\n{BOLD}{GREEN}🎉 ALL TESTS PASSED! Application is 100% working!{RESET}\n")
        return 0
    else:
        print(f"\n{BOLD}{RED}⚠️  Some tests failed. Please review the errors above.{RESET}\n")
        return 1


if __name__ == "__main__":
    exit(main())
