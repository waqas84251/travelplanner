/**
 * Travel Planner - Client-Side JavaScript
 * Handles dynamic form interactions and API communication
 */

// ============================================
// Dynamic Form Management
// ============================================

/**
 * Add a new city input field
 */
function addCity() {
    const container = document.getElementById('citiesContainer');
    const newRow = document.createElement('div');
    newRow.className = 'input-row';
    newRow.innerHTML = `
        <input type="text" class="form-input city-input" placeholder="Enter city name" required>
        <button type="button" class="btn-remove" onclick="removeCity(this)" title="Remove city">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <line x1="18" y1="6" x2="6" y2="18"></line>
                <line x1="6" y1="6" x2="18" y2="18"></line>
            </svg>
        </button>
    `;
    container.appendChild(newRow);
}

/**
 * Remove a city input field
 * @param {HTMLElement} button - The remove button that was clicked
 */
function removeCity(button) {
    const container = document.getElementById('citiesContainer');
    const rows = container.querySelectorAll('.input-row');
    
    // Keep at least one city input
    if (rows.length > 1) {
        button.parentElement.remove();
    } else {
        showError('You must have at least one city');
    }
}

/**
 * Add a new route input row
 */
function addRoute() {
    const container = document.getElementById('routesContainer');
    const newRow = document.createElement('div');
    newRow.className = 'route-row';
    newRow.innerHTML = `
        <input type="text" class="form-input route-from" placeholder="From city" required>
        <span class="route-arrow">→</span>
        <input type="text" class="form-input route-to" placeholder="To city" required>
        <input type="number" class="form-input route-distance" placeholder="Distance" min="0" step="0.1" required>
        <span class="distance-unit">km</span>
        <button type="button" class="btn-remove" onclick="removeRoute(this)" title="Remove route">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <line x1="18" y1="6" x2="6" y2="18"></line>
                <line x1="6" y1="6" x2="18" y2="18"></line>
            </svg>
        </button>
    `;
    container.appendChild(newRow);
}

/**
 * Remove a route input row
 * @param {HTMLElement} button - The remove button that was clicked
 */
function removeRoute(button) {
    const container = document.getElementById('routesContainer');
    const rows = container.querySelectorAll('.route-row');
    
    // Keep at least one route input
    if (rows.length > 1) {
        button.parentElement.remove();
    } else {
        showError('You must have at least one route');
    }
}

/**
 * Reset the entire form to initial state
 */
function resetForm() {
    // Reset form fields
    document.getElementById('travelForm').reset();
    
    // Reset cities to one input
    const citiesContainer = document.getElementById('citiesContainer');
    citiesContainer.innerHTML = `
        <div class="input-row">
            <input type="text" class="form-input city-input" placeholder="Enter city name (e.g., New York)" required>
            <button type="button" class="btn-remove" onclick="removeCity(this)" title="Remove city">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <line x1="18" y1="6" x2="6" y2="18"></line>
                    <line x1="6" y1="6" x2="18" y2="18"></line>
                </svg>
            </button>
        </div>
    `;
    
    // Reset routes to one input
    const routesContainer = document.getElementById('routesContainer');
    routesContainer.innerHTML = `
        <div class="route-row">
            <input type="text" class="form-input route-from" placeholder="From city" required>
            <span class="route-arrow">→</span>
            <input type="text" class="form-input route-to" placeholder="To city" required>
            <input type="number" class="form-input route-distance" placeholder="Distance" min="0" step="0.1" required>
            <span class="distance-unit">km</span>
            <button type="button" class="btn-remove" onclick="removeRoute(this)" title="Remove route">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <line x1="18" y1="6" x2="6" y2="18"></line>
                    <line x1="6" y1="6" x2="18" y2="18"></line>
                </svg>
            </button>
        </div>
    `;
    
    // Hide results and errors
    closeResults();
    closeError();
}

// ============================================
// Form Submission & API Communication
// ============================================

/**
 * Handle form submission
 */
document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('travelForm');
    
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        // Hide previous results/errors
        closeResults();
        closeError();
        
        // Collect form data
        const formData = collectFormData();
        
        // Validate data
        if (!validateFormData(formData)) {
            return;
        }
        
        // Show loading state
        const submitBtn = document.getElementById('calculateBtn');
        submitBtn.classList.add('loading');
        submitBtn.disabled = true;
        
        try {
            // Send request to backend
            const response = await fetch('/calculate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(formData)
            });
            
            const data = await response.json();
            
            if (data.success) {
                displayResults(data);
                // Scroll to results
                document.getElementById('resultsSection').scrollIntoView({ 
                    behavior: 'smooth', 
                    block: 'nearest' 
                });
            } else {
                showError(data.error || 'An error occurred while calculating the route');
            }
        } catch (error) {
            console.error('Error:', error);
            showError('Failed to connect to the server. Please try again.');
        } finally {
            // Remove loading state
            submitBtn.classList.remove('loading');
            submitBtn.disabled = false;
        }
    });
});

/**
 * Collect data from form inputs
 * @returns {Object} Form data object
 */
function collectFormData() {
    // Collect cities
    const cityInputs = document.querySelectorAll('.city-input');
    const cities = Array.from(cityInputs)
        .map(input => input.value.trim())
        .filter(city => city !== '');
    
    // Collect routes
    const routeRows = document.querySelectorAll('.route-row');
    const routes = Array.from(routeRows).map(row => {
        return {
            from: row.querySelector('.route-from').value.trim(),
            to: row.querySelector('.route-to').value.trim(),
            distance: parseFloat(row.querySelector('.route-distance').value) || 0
        };
    }).filter(route => route.from && route.to);
    
    // Get source and destination
    const source = document.getElementById('sourceCity').value.trim();
    const destination = document.getElementById('destinationCity').value.trim();
    
    // Get selected algorithm
    const algorithm = document.querySelector('input[name="algorithm"]:checked').value;
    
    return {
        cities,
        routes,
        source,
        destination,
        algorithm
    };
}

/**
 * Validate form data before submission
 * @param {Object} data - Form data to validate
 * @returns {boolean} True if valid, false otherwise
 */
function validateFormData(data) {
    if (data.cities.length === 0) {
        showError('Please add at least one city');
        return false;
    }
    
    if (data.routes.length === 0) {
        showError('Please add at least one route between cities');
        return false;
    }
    
    if (!data.source) {
        showError('Please enter a source city');
        return false;
    }
    
    if (!data.destination) {
        showError('Please enter a destination city');
        return false;
    }
    
    // Check if source and destination are in the cities list
    const cityNames = data.cities.map(c => c.toLowerCase());
    if (!cityNames.includes(data.source.toLowerCase())) {
        showError(`Source city "${data.source}" is not in the cities list`);
        return false;
    }
    
    if (!cityNames.includes(data.destination.toLowerCase())) {
        showError(`Destination city "${data.destination}" is not in the cities list`);
        return false;
    }
    
    // Validate routes
    for (const route of data.routes) {
        if (route.distance < 0) {
            showError('Route distances must be non-negative');
            return false;
        }
        
        if (!cityNames.includes(route.from.toLowerCase())) {
            showError(`Route city "${route.from}" is not in the cities list`);
            return false;
        }
        
        if (!cityNames.includes(route.to.toLowerCase())) {
            showError(`Route city "${route.to}" is not in the cities list`);
            return false;
        }
    }
    
    return true;
}

// ============================================
// Results Display
// ============================================

/**
 * Display calculation results
 * @param {Object} data - Result data from backend
 */
function displayResults(data) {
    // Update algorithm badge
    document.getElementById('algorithmBadge').textContent = data.algorithm;
    
    // Update source and destination
    document.getElementById('resultSource').textContent = data.source;
    document.getElementById('resultDestination').textContent = data.destination;
    
    // Display path visualization
    const pathContainer = document.getElementById('pathVisualization');
    pathContainer.innerHTML = '';
    
    data.path.forEach((city, index) => {
        // Add city
        const cityElement = document.createElement('span');
        cityElement.className = 'path-city';
        cityElement.textContent = city;
        pathContainer.appendChild(cityElement);
        
        // Add arrow (except after last city)
        if (index < data.path.length - 1) {
            const arrowElement = document.createElement('span');
            arrowElement.className = 'path-arrow';
            arrowElement.textContent = '→';
            pathContainer.appendChild(arrowElement);
        }
    });
    
    // Update statistics
    document.getElementById('totalDistance').textContent = `${data.distance} km`;
    document.getElementById('totalHops').textContent = data.hops;
    
    // Show results section
    document.getElementById('resultsSection').classList.remove('hidden');
}

/**
 * Close/hide results section
 */
function closeResults() {
    document.getElementById('resultsSection').classList.add('hidden');
}

// ============================================
// Error Handling
// ============================================

/**
 * Display error message
 * @param {string} message - Error message to display
 */
function showError(message) {
    document.getElementById('errorMessage').textContent = message;
    document.getElementById('errorSection').classList.remove('hidden');
    
    // Scroll to error
    document.getElementById('errorSection').scrollIntoView({ 
        behavior: 'smooth', 
        block: 'nearest' 
    });
}

/**
 * Close/hide error section
 */
function closeError() {
    document.getElementById('errorSection').classList.add('hidden');
}

// ============================================
// Utility Functions
// ============================================

/**
 * Auto-dismiss error after a delay
 */
function autoDismissError(delay = 5000) {
    setTimeout(() => {
        closeError();
    }, delay);
}

// ============================================
// Sample Data (for testing)
// ============================================

/**
 * Load sample data for quick testing
 */
function loadSampleData() {
    // Add sample cities
    const citiesContainer = document.getElementById('citiesContainer');
    citiesContainer.innerHTML = `
        <div class="input-row">
            <input type="text" class="form-input city-input" value="New York" required>
            <button type="button" class="btn-remove" onclick="removeCity(this)">×</button>
        </div>
        <div class="input-row">
            <input type="text" class="form-input city-input" value="Boston" required>
            <button type="button" class="btn-remove" onclick="removeCity(this)">×</button>
        </div>
        <div class="input-row">
            <input type="text" class="form-input city-input" value="Philadelphia" required>
            <button type="button" class="btn-remove" onclick="removeCity(this)">×</button>
        </div>
        <div class="input-row">
            <input type="text" class="form-input city-input" value="Washington DC" required>
            <button type="button" class="btn-remove" onclick="removeCity(this)">×</button>
        </div>
    `;
    
    // Add sample routes
    const routesContainer = document.getElementById('routesContainer');
    routesContainer.innerHTML = `
        <div class="route-row">
            <input type="text" class="form-input route-from" value="New York" required>
            <span class="route-arrow">→</span>
            <input type="text" class="form-input route-to" value="Boston" required>
            <input type="number" class="form-input route-distance" value="215" required>
            <span class="distance-unit">km</span>
            <button type="button" class="btn-remove" onclick="removeRoute(this)">×</button>
        </div>
        <div class="route-row">
            <input type="text" class="form-input route-from" value="New York" required>
            <span class="route-arrow">→</span>
            <input type="text" class="form-input route-to" value="Philadelphia" required>
            <input type="number" class="form-input route-distance" value="95" required>
            <span class="distance-unit">km</span>
            <button type="button" class="btn-remove" onclick="removeRoute(this)">×</button>
        </div>
        <div class="route-row">
            <input type="text" class="form-input route-from" value="Philadelphia" required>
            <span class="route-arrow">→</span>
            <input type="text" class="form-input route-to" value="Washington DC" required>
            <input type="number" class="form-input route-distance" value="140" required>
            <span class="distance-unit">km</span>
            <button type="button" class="btn-remove" onclick="removeRoute(this)">×</button>
        </div>
        <div class="route-row">
            <input type="text" class="form-input route-from" value="Boston" required>
            <span class="route-arrow">→</span>
            <input type="text" class="form-input route-to" value="Philadelphia" required>
            <input type="number" class="form-input route-distance" value="310" required>
            <span class="distance-unit">km</span>
            <button type="button" class="btn-remove" onclick="removeRoute(this)">×</button>
        </div>
        <div class="route-row">
            <input type="text" class="form-input route-from" value="New York" required>
            <span class="route-arrow">→</span>
            <input type="text" class="form-input route-to" value="Washington DC" required>
            <input type="number" class="form-input route-distance" value="225" required>
            <span class="distance-unit">km</span>
            <button type="button" class="btn-remove" onclick="removeRoute(this)">×</button>
        </div>
    `;
    
    // Set source and destination
    document.getElementById('sourceCity').value = 'Boston';
    document.getElementById('destinationCity').value = 'Washington DC';
}

// Uncomment the line below to load sample data on page load (for testing)
// document.addEventListener('DOMContentLoaded', loadSampleData);
