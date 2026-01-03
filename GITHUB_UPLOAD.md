# 🚀 Upload Travel Planner to GitHub - Step by Step Guide

Follow these simple steps to upload your project to GitHub.

## Step 1: Create GitHub Repository

1. Go to [GitHub.com](https://github.com)
2. Click the **"+"** button (top right) → **"New repository"**
3. Fill in:
   - **Repository name:** `travel-planner`
   - **Description:** `A professional web app using graph algorithms (BFS & Dijkstra) to find shortest paths between cities`
   - **Visibility:** Public (so you can share the link)
   - **DO NOT** check "Initialize with README" (we already have one)
4. Click **"Create repository"**

## Step 2: Upload to GitHub

Open your terminal in the project folder and run these commands:

### Initialize Git (if not already done)
```bash
cd "d:\Travel Planner"
git init
```

### Add all files
```bash
git add .
```

### Create first commit
```bash
git commit -m "Initial commit: Travel Planner with BFS and Dijkstra algorithms"
```

### Connect to GitHub
Replace `YOUR_USERNAME` with your actual GitHub username:
```bash
git remote add origin https://github.com/YOUR_USERNAME/travel-planner.git
```

### Push to GitHub
```bash
git branch -M main
git push -u origin main
```

## Step 3: Get Your Link

After uploading, your repository will be at:
```
https://github.com/YOUR_USERNAME/travel-planner
```

## 🎯 One-Click Deployment Options

### Option 1: Deploy to Render (Recommended - Free)

1. Go to [Render.com](https://render.com)
2. Sign up/Login with GitHub
3. Click **"New +"** → **"Web Service"**
4. Connect your `travel-planner` repository
5. Settings:
   - **Name:** `travel-planner`
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python app.py`
6. Click **"Create Web Service"**

**You'll get a link like:** `https://travel-planner.onrender.com`

### Option 2: Deploy to Railway (Also Free)

1. Go to [Railway.app](https://railway.app)
2. Click **"Start a New Project"**
3. Select **"Deploy from GitHub repo"**
4. Choose your `travel-planner` repository
5. Railway will auto-detect Flask and deploy

**You'll get a link like:** `https://travel-planner.up.railway.app`

### Option 3: Deploy to PythonAnywhere

1. Go to [PythonAnywhere.com](https://www.pythonanywhere.com)
2. Create free account
3. Upload your code
4. Configure WSGI file
5. Get link: `https://yourusername.pythonanywhere.com`

## 📋 Quick Commands Summary

```bash
# Navigate to project
cd "d:\Travel Planner"

# Initialize Git
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Travel Planner with graph algorithms"

# Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/travel-planner.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## ✅ What's Included

All these files will be uploaded:
- ✅ `app.py` - Flask application
- ✅ `graph.py` - Graph algorithms
- ✅ `test_suite.py` - Automated tests
- ✅ `requirements.txt` - Dependencies
- ✅ `README.md` - Documentation
- ✅ `QUICKSTART.md` - Quick guide
- ✅ `templates/index.html` - HTML template
- ✅ `static/style.css` - CSS styling
- ✅ `static/script.js` - JavaScript
- ✅ `.gitignore` - Git ignore file

## 🎉 After Upload

Share your project:
- **GitHub Link:** `https://github.com/YOUR_USERNAME/travel-planner`
- **Live Demo:** Deploy to Render/Railway for a working link
- **Clone Command:** `git clone https://github.com/YOUR_USERNAME/travel-planner.git`

## 💡 Tips

1. **Make it public** so others can see and clone it
2. **Add a screenshot** to make README more attractive
3. **Deploy to Render** for a live demo link
4. **Share the link** on LinkedIn, portfolio, etc.

## 🆘 Troubleshooting

**Git not installed?**
```bash
# Download from: https://git-scm.com/download/win
```

**Authentication error?**
- Use GitHub Personal Access Token instead of password
- Go to: GitHub Settings → Developer settings → Personal access tokens

**Need help?**
- Check GitHub documentation: https://docs.github.com
- Or ask me for help!

---

**Ready to upload? Start with Step 1!** 🚀
