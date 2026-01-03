# Travel Planner - Quick Start Guide

## 🚀 Running the Application

### Step 1: Install Dependencies
```bash
cd "d:\Travel Planner"
pip install -r requirements.txt
```

### Step 2: Start the Server
```bash
python app.py
```

You should see:
```
============================================================
🚀 Travel Planner Application Starting...
============================================================

📍 Server Information:
   URL: http://localhost:5000
   Environment: Development

💡 Instructions:
   1. Open your browser
   2. Navigate to http://localhost:5000
   3. Start planning your travel routes!

⌨️  Press CTRL+C to stop the server
============================================================
```

### Step 3: Open in Browser
Navigate to: **http://localhost:5000**

## 📝 Example Usage

### Add Cities
1. Enter city names: New York, Boston, Philadelphia, Washington DC
2. Click "Add City" to add more cities

### Add Routes
1. Enter routes with distances:
   - New York ↔ Boston: 215 km
   - New York ↔ Philadelphia: 95 km
   - Philadelphia ↔ Washington DC: 140 km
   - Boston ↔ Philadelphia: 310 km
   - New York ↔ Washington DC: 225 km

### Calculate Route
1. Source City: Boston
2. Destination City: Washington DC
3. Select Algorithm: Dijkstra (recommended)
4. Click "Calculate Route"

### Expected Result
- **Path**: Boston → New York → Washington DC
- **Distance**: 440 km
- **Hops**: 2 cities

## 🧪 Running Tests

To verify everything works correctly:
```bash
python test_suite.py
```

Expected output:
```
🎉 ALL TESTS PASSED! Application is 100% working!
```

## 📚 Files Overview

- **graph.py** - Graph algorithms (BFS, Dijkstra)
- **app.py** - Flask web server
- **templates/index.html** - Web interface
- **static/style.css** - Professional styling
- **static/script.js** - Interactive features
- **test_suite.py** - Automated tests
- **README.md** - Full documentation

## 🎯 Features

✅ Dynamic city and route management  
✅ BFS and Dijkstra algorithms  
✅ Professional dark theme UI  
✅ Real-time results  
✅ Comprehensive error handling  
✅ Fully responsive design  
✅ Educational algorithm explanations  

## ⚡ Quick Test

Want to test quickly? The application includes sample data functionality in `script.js`. Uncomment line 402 to auto-load sample data on page load.

## 🆘 Troubleshooting

**Port 5000 already in use?**
- Change port in `app.py`: `app.run(port=5001)`

**Module not found?**
- Run: `pip install -r requirements.txt`

**Server not responding?**
- Check if `python app.py` is running
- Try: `http://127.0.0.1:5000` instead

---

**Status**: ✅ Fully tested and working - 100% pass rate on automated tests!
