# 🌍 Travel Planner - Graph Algorithms Web Application

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-100%25%20Pass-brightgreen.svg)](test_suite.py)

A professional web application demonstrating graph algorithms (BFS and Dijkstra) for finding shortest paths between cities. Built with Python backend and modern HTML/CSS frontend.

![Travel Planner Demo](/docs/screenshot.png)

## ✨ Features

- 🗺️ **Dynamic Graph Building** - Add cities and routes with custom distances
- 🎯 **Multiple Algorithms** - Choose between BFS and Dijkstra's algorithm
- 💎 **Professional UI** - Modern dark theme with smooth animations
- ⚡ **Real-time Results** - Instant path calculation without page reload
- 📱 **Responsive Design** - Works on desktop, tablet, and mobile
- ✅ **Input Validation** - Comprehensive error handling
- 📚 **Educational** - Built-in algorithm explanations

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/travel-planner.git
   cd travel-planner
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open in browser**
   ```
   http://localhost:5000
   ```

## 📖 Usage Example

### Sample Data

**Cities:** New York, Boston, Philadelphia, Washington DC

**Routes:**
- New York ↔ Boston: 215 km
- New York ↔ Philadelphia: 95 km
- Philadelphia ↔ Washington DC: 140 km
- Boston ↔ Philadelphia: 310 km
- New York ↔ Washington DC: 225 km

**Query:** Boston → Washington DC

**Results:**
- **Dijkstra:** Boston → New York → Washington DC (440 km)
- **BFS:** Boston → New York → Washington DC (2 hops)

## 🧪 Testing

Run the comprehensive test suite:

```bash
python test_suite.py
```

Expected output:
```
🎉 ALL TESTS PASSED! Application is 100% working!
Total: 3/3 tests passed (15+ individual test cases)
```

## 📁 Project Structure

```
travel-planner/
├── app.py                 # Flask web application
├── graph.py              # Graph algorithms (BFS, Dijkstra)
├── test_suite.py         # Automated test suite
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── QUICKSTART.md        # Quick reference guide
├── templates/
│   └── index.html       # Main HTML template
└── static/
    ├── style.css        # Professional CSS styling
    └── script.js        # Client-side JavaScript
```

## 🧮 Algorithms

### Dijkstra's Algorithm
- **Purpose:** Find shortest weighted path (considers distances)
- **Time Complexity:** O((V + E) log V)
- **Best For:** Minimizing total travel distance

### BFS (Breadth-First Search)
- **Purpose:** Find shortest unweighted path (counts hops)
- **Time Complexity:** O(V + E)
- **Best For:** Minimizing number of stops

## 💻 Technical Stack

**Backend:**
- Python 3.8+
- Flask 3.0
- Graph data structures (adjacency list)

**Frontend:**
- HTML5 (semantic markup)
- CSS3 (modern features, animations)
- Vanilla JavaScript (no frameworks)

**Testing:**
- Custom test suite with 15+ test cases
- 100% pass rate

## 🎨 Features Showcase

- ✅ Modern dark theme with vibrant accents
- ✅ Smooth animations and transitions
- ✅ Dynamic form management (add/remove cities and routes)
- ✅ Real-time validation
- ✅ Error handling with user-friendly messages
- ✅ Responsive layout for all devices
- ✅ Educational algorithm explanations

## 📝 Code Quality

- **Well-Commented:** Every function has detailed docstrings
- **Type Hints:** Python code uses type annotations
- **Modular Design:** Clear separation of concerns
- **Error Handling:** Comprehensive validation throughout
- **Beginner-Friendly:** Clear variable names and explanations

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Add new algorithms (A*, Bellman-Ford)
- Enhance the UI/UX
- Add graph visualization
- Implement path animation
- Add more features

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

Created as an educational project to demonstrate graph algorithms and modern web development.

## 🙏 Acknowledgments

- Graph algorithms based on classic computer science implementations
- UI design inspired by modern web design principles
- Built with ❤️ using Python, Flask, and Graph Algorithms

---

**⭐ If you find this project helpful, please give it a star!**

## 📞 Support

For issues, questions, or suggestions, please open an issue on GitHub.

---

**Status:** ✅ Fully tested and working - 100% pass rate on automated tests!
