"""
Travel Planner - Flask Web Application
======================================
Main Flask application that serves the web interface and handles
route calculations using BFS and Dijkstra algorithms.

Author: Travel Planner Team
Date: 2025-12-19
"""

from flask import Flask, render_template, request, jsonify
from graph import Graph
import traceback

# Initialize Flask application
app = Flask(__name__)
app.config['SECRET_KEY'] = 'travel-planner-secret-key-2025'


@app.route('/')
def index():
    """
    Serve the main application page.
    
    Returns:
        Rendered HTML template for the home page
    """
    return render_template('index.html')


@app.route('/calculate', methods=['POST'])
def calculate_route():
    """
    Calculate shortest path between cities using selected algorithm.
    
    Expected JSON payload:
    {
        "cities": ["City1", "City2", "City3"],
        "routes": [
            {"from": "City1", "to": "City2", "distance": 100},
            {"from": "City2", "to": "City3", "distance": 150}
        ],
        "source": "City1",
        "destination": "City3",
        "algorithm": "dijkstra"  // or "bfs"
    }
    
    Returns:
        JSON response with path and distance, or error message
    """
    try:
        # Get JSON data from request
        data = request.get_json()
        
        # Validate required fields
        if not data:
            return jsonify({
                'success': False,
                'error': 'No data provided'
            }), 400
        
        cities = data.get('cities', [])
        routes = data.get('routes', [])
        source = data.get('source', '').strip()
        destination = data.get('destination', '').strip()
        algorithm = data.get('algorithm', 'dijkstra').lower()
        
        # Validation
        if not cities:
            return jsonify({
                'success': False,
                'error': 'Please add at least one city'
            }), 400
        
        if not routes:
            return jsonify({
                'success': False,
                'error': 'Please add at least one route between cities'
            }), 400
        
        if not source:
            return jsonify({
                'success': False,
                'error': 'Please select a source city'
            }), 400
        
        if not destination:
            return jsonify({
                'success': False,
                'error': 'Please select a destination city'
            }), 400
        
        if algorithm not in ['bfs', 'dijkstra']:
            return jsonify({
                'success': False,
                'error': 'Invalid algorithm selected'
            }), 400
        
        # Build the graph
        graph = Graph()
        
        # Add all cities
        for city in cities:
            if city and city.strip():
                graph.add_city(city.strip())
        
        # Add all routes
        for route in routes:
            city_from = route.get('from', '').strip()
            city_to = route.get('to', '').strip()
            distance = route.get('distance', 0)
            
            # Validate route data
            if not city_from or not city_to:
                continue
            
            try:
                distance = float(distance)
                if distance < 0:
                    return jsonify({
                        'success': False,
                        'error': f'Distance between {city_from} and {city_to} must be non-negative'
                    }), 400
                
                graph.add_route(city_from, city_to, distance)
            except ValueError:
                return jsonify({
                    'success': False,
                    'error': f'Invalid distance value for route {city_from} to {city_to}'
                }), 400
        
        # Calculate shortest path using selected algorithm
        if algorithm == 'bfs':
            path, total_distance = graph.bfs(source, destination)
            algorithm_name = "BFS (Breadth-First Search)"
            algorithm_description = "Finds shortest path by number of hops (cities visited)"
        else:  # dijkstra
            path, total_distance = graph.dijkstra(source, destination)
            algorithm_name = "Dijkstra's Algorithm"
            algorithm_description = "Finds shortest path by total distance (weighted)"
        
        # Check if path was found
        if path is None:
            return jsonify({
                'success': False,
                'error': f'No path found from {source} to {destination}. Cities may not be connected.'
            }), 404
        
        # Return successful result
        return jsonify({
            'success': True,
            'path': path,
            'distance': round(total_distance, 2),
            'hops': len(path) - 1,
            'algorithm': algorithm_name,
            'algorithm_description': algorithm_description,
            'source': source,
            'destination': destination
        })
    
    except ValueError as ve:
        # Handle validation errors from Graph class
        return jsonify({
            'success': False,
            'error': str(ve)
        }), 400
    
    except Exception as e:
        # Handle unexpected errors
        print("Error in calculate_route:")
        print(traceback.format_exc())
        return jsonify({
            'success': False,
            'error': f'An unexpected error occurred: {str(e)}'
        }), 500


@app.route('/health')
def health_check():
    """
    Health check endpoint for monitoring.
    
    Returns:
        JSON response indicating service status
    """
    return jsonify({
        'status': 'healthy',
        'service': 'Travel Planner API'
    })


# Error handlers
@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500


@app.route('/presentation')
def presentation():
    """
    Serve the project presentation page.
    """
    return render_template('presentation.html')


@app.route('/guide')
def guide():
    """
    Serve the user guide/testing page.
    """
    return render_template('guide.html')


if __name__ == '__main__':
    print("=" * 60)
    print("🚀 Travel Planner Application Starting...")
    print("=" * 60)
    print("\n📍 Server Information:")
    print("   URL: http://localhost:5000")
    print("   Environment: Development")
    print("\n💡 Instructions:")
    print("   1. Open your browser")
    print("   2. Navigate to http://localhost:5000")
    print("   3. Start planning your travel routes!")
    print("\n⌨️  Press CTRL+C to stop the server")
    print("=" * 60 + "\n")
    
    # Run Flask development server
    app.run(
        host='0.0.0.0',  # Allow external connections
        port=5000,
        debug=True,  # Enable debug mode for development
        use_reloader=True  # Auto-reload on code changes
    )
