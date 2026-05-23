# 📝 Flask Task Manager - Manual Deployment Guide

A simple Flask application to learn Jenkins CI/CD. This README contains **step-by-step manual deployment instructions** so you understand what Jenkins will automate later.

---

## 📋 Table of Contents
1. [Application Overview](#application-overview)
2. [Project Structure](#project-structure)
3. [Prerequisites](#prerequisites)
4. [Manual Setup Steps](#manual-setup-steps)
5. [Running the Application](#running-the-application)
6. [Testing the Application](#testing-the-application)
7. [API Documentation](#api-documentation)
8. [Manual Deployment Process](#manual-deployment-process)
9. [Common Issues](#common-issues)

---

## 🎯 Application Overview

### What This App Does:
- **Simple Task Manager** with a web interface
- **RESTful API** to manage tasks (Create, Read, Update, Delete)
- **Health Check Endpoint** for monitoring
- **Pytest Tests** to ensure code quality

### Technology Stack:
- **Python 3.x** - Programming language
- **Flask** - Web framework
- **Pytest** - Testing framework
- **UV** - Fast Python package manager
- **HTML/CSS** - Frontend

### Why This App?
This app demonstrates the **pain of manual deployment** so you appreciate Jenkins automation later!

---

## 📁 Project Structure

```
Jenkins_Naina/
│
├── app.py                 # Main Flask application
├── test_app.py           # Unit tests (20 tests)
├── requirements.txt      # Python dependencies
├── .gitignore           # Git ignore rules
├── README.md            # This file
│
└── templates/           # HTML templates
    ├── index.html       # Home page
    └── about.html       # About page
```

### File Explanations:

#### `app.py` - Main Application
- **Lines 1-12**: Imports and app initialization
- **Lines 14-21**: In-memory task storage (simulates database)
- **Lines 24-26**: Home page route - displays tasks
- **Lines 29-35**: Health check endpoint - `/health` (important for monitoring)
- **Lines 38-102**: RESTful API routes for task management
- **Lines 105-107**: About page route
- **Lines 110-118**: Error handlers for 404 and 500 errors
- **Lines 121-140**: Development server configuration

**Key Features:**
- ✅ GET `/api/tasks` - Get all tasks
- ✅ POST `/api/tasks` - Create new task
- ✅ PUT `/api/tasks/<id>` - Update task
- ✅ DELETE `/api/tasks/<id>` - Delete task
- ✅ GET `/health` - Health check (returns JSON)

#### `test_app.py` - Unit Tests
- **20 comprehensive tests** covering all endpoints
- **Automatic fixtures** to reset data before each test
- **Test classes** organized by functionality:
  - `TestHealthEndpoint` - Health check tests
  - `TestHomeEndpoint` - Home page tests
  - `TestTaskAPI` - API endpoint tests
  - `TestAboutPage` - About page tests
  - `TestErrorHandlers` - Error handling tests

#### `requirements.txt` - Dependencies
```
flask==3.0.3   # Web framework
pytest==8.2.0  # Testing framework
```

---

## ✅ Prerequisites

### Required Software:
1. **Python 3.8+** (check: `python3 --version`)
2. **UV** (already installed: `/opt/homebrew/bin/uv`)
3. **Git** (check: `git --version`)
4. **Terminal** (macOS Terminal, iTerm2, etc.)

---

## 🛠️ Manual Setup Steps

### Step 1: Navigate to Project Directory
```bash
cd /Users/rahulkumar4/Projects/Jenkins_Naina
```

**What this does:** Changes to the project folder where all files are located.

---

### Step 2: Create Virtual Environment with UV
```bash
uv venv
```

**What this does:**
- Creates a `.venv` folder in your project
- Isolates Python dependencies for this project
- Prevents conflicts with other Python projects

**Expected Output:**
```
Using Python 3.x
Creating virtualenv at: .venv
```

---

### Step 3: Activate Virtual Environment
```bash
source .venv/bin/activate
```

**What this does:**
- Activates the virtual environment
- Your terminal prompt will change to show `(.venv)`
- Now all Python commands use this environment

**How to verify:**
```bash
which python
# Should show: /Users/rahulkumar4/Projects/Jenkins_Naina/.venv/bin/python
```

---

### Step 4: Install Dependencies
```bash
uv pip install -r requirements.txt
```

**What this does:**
- Installs Flask (web framework)
- Installs Pytest (testing framework)
- Downloads and caches packages

**Expected Output:**
```
Resolved 15 packages in 1.2s
Installed 15 packages in 0.8s
 + flask==3.0.3
 + pytest==8.2.0
 + (and their dependencies...)
```

**Time taken:** ~10-20 seconds (with UV, much faster than pip!)

---

### Step 5: Verify Installation
```bash
uv pip list
```

**What this does:** Shows all installed packages

**Expected packages:**
- flask
- pytest
- werkzeug
- jinja2
- click
- (and more dependencies)

---

## 🚀 Running the Application

### Step 6: Start the Flask Development Server
```bash
python app.py
```

**What this does:**
- Starts Flask development server
- Listens on `http://0.0.0.0:5000` (accessible from network)
- Runs in debug mode (auto-reloads on code changes)

**Expected Output:**
```
╔═══════════════════════════════════════╗
║   Flask Task Manager App Started!    ║
╚═══════════════════════════════════════╝

🌐 Running on: http://localhost:5000
🔧 Debug Mode: True
📝 API Endpoints:
   - GET    /api/tasks
   - POST   /api/tasks
   - GET    /api/tasks/<id>
   - PUT    /api/tasks/<id>
   - DELETE /api/tasks/<id>

💚 Health Check: http://localhost:5000/health

Press CTRL+C to stop

 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://192.168.x.x:5000
```

---

### Step 7: Test the Application in Browser

**Open your browser and visit:**

1. **Home Page:** http://localhost:5000
   - Should see: Task Manager interface with 3 sample tasks
   - Colorful UI with task status badges

2. **Health Check:** http://localhost:5000/health
   - Should see: JSON response with status "healthy"
   - Example:
     ```json
     {
       "status": "healthy",
       "timestamp": "2026-05-23T10:30:00",
       "version": "1.0.0"
     }
     ```

3. **About Page:** http://localhost:5000/about
   - Should see: Information about the application

---

### Step 8: Test API Endpoints with cURL

**Open a NEW terminal window** (keep the Flask server running in the first terminal).

#### Test 1: Get All Tasks
```bash
curl http://localhost:5000/api/tasks
```

**Expected Response:**
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Learn Flask",
      "status": "completed",
      "created_at": "2026-05-20"
    },
    {
      "id": 2,
      "title": "Setup Jenkins",
      "status": "in-progress",
      "created_at": "2026-05-21"
    },
    {
      "id": 3,
      "title": "Deploy to Production",
      "status": "pending",
      "created_at": "2026-05-22"
    }
  ]
}
```

#### Test 2: Create a New Task
```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Test Jenkins Pipeline", "status": "pending"}'
```

**Expected Response:**
```json
{
  "task": {
    "id": 4,
    "title": "Test Jenkins Pipeline",
    "status": "pending",
    "created_at": "2026-05-23"
  },
  "message": "Task created successfully"
}
```

#### Test 3: Get Single Task
```bash
curl http://localhost:5000/api/tasks/1
```

#### Test 4: Update Task
```bash
curl -X PUT http://localhost:5000/api/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"status": "completed"}'
```

#### Test 5: Delete Task
```bash
curl -X DELETE http://localhost:5000/api/tasks/1
```

---

## 🧪 Testing the Application

### Step 9: Run Unit Tests

**Stop the Flask server** (CTRL+C) and run tests:

```bash
pytest -v
```

**What this does:**
- Runs all 20 unit tests
- Shows detailed output (`-v` = verbose)
- Tests all endpoints and error cases

**Expected Output:**
```
========================= test session starts =========================
platform darwin -- Python 3.x, pytest-8.2.0
collected 20 items

test_app.py::TestHealthEndpoint::test_health_endpoint_returns_200 PASSED [ 5%]
test_app.py::TestHealthEndpoint::test_health_endpoint_returns_json PASSED [10%]
test_app.py::TestHealthEndpoint::test_health_endpoint_has_timestamp PASSED [15%]
test_app.py::TestHomeEndpoint::test_home_page_loads PASSED [20%]
test_app.py::TestHomeEndpoint::test_home_page_has_content PASSED [25%]
test_app.py::TestTaskAPI::test_get_all_tasks PASSED [30%]
test_app.py::TestTaskAPI::test_get_single_task PASSED [35%]
test_app.py::TestTaskAPI::test_get_nonexistent_task PASSED [40%]
test_app.py::TestTaskAPI::test_create_task PASSED [45%]
test_app.py::TestTaskAPI::test_create_task_without_title PASSED [50%]
test_app.py::TestTaskAPI::test_update_task PASSED [55%]
test_app.py::TestTaskAPI::test_update_nonexistent_task PASSED [60%]
test_app.py::TestTaskAPI::test_delete_task PASSED [65%]
test_app.py::TestTaskAPI::test_delete_nonexistent_task PASSED [70%]
test_app.py::TestAboutPage::test_about_page_loads PASSED [75%]
test_app.py::TestAboutPage::test_about_page_has_content PASSED [80%]
test_app.py::TestErrorHandlers::test_404_error PASSED [85%]
test_app.py::test_summary PASSED [100%]

========================== 20 passed in 0.15s ==========================
```

**Time taken:** ~0.15 seconds (very fast!)

---

### Run Tests with Coverage Report
```bash
pytest -v --cov=app --cov-report=term-missing
```

**What this does:**
- Shows which lines of code are tested
- Identifies untested code

---

## 📡 API Documentation

### Base URL
```
http://localhost:5000
```

### Endpoints

| Method | Endpoint | Description | Request Body | Response |
|--------|----------|-------------|--------------|----------|
| GET | `/` | Home page | - | HTML |
| GET | `/about` | About page | - | HTML |
| GET | `/health` | Health check | - | `{"status": "healthy"}` |
| GET | `/api/tasks` | Get all tasks | - | `{"tasks": [...]}` |
| GET | `/api/tasks/<id>` | Get single task | - | `{"task": {...}}` |
| POST | `/api/tasks` | Create task | `{"title": "...", "status": "..."}` | `{"task": {...}}` |
| PUT | `/api/tasks/<id>` | Update task | `{"title": "...", "status": "..."}` | `{"task": {...}}` |
| DELETE | `/api/tasks/<id>` | Delete task | - | `{"message": "..."}` |

### Status Codes
- `200` - Success
- `201` - Created
- `400` - Bad Request (missing data)
- `404` - Not Found
- `500` - Internal Server Error

---

## 🔄 Manual Deployment Process

### The PAIN You'll Experience (That Jenkins Will Solve!)

**Every time you make a code change, you must:**

#### 1. Make Code Changes
```bash
# Edit app.py or test_app.py
nano app.py
```

#### 2. Activate Virtual Environment
```bash
source .venv/bin/activate
```

#### 3. Run Tests Manually
```bash
pytest -v
```
**Time:** 5 seconds  
**Problem:** Easy to forget!

#### 4. Check for Errors
```bash
# Review test output
# If failed, fix bugs and repeat
```

#### 5. Start the Application
```bash
python app.py
```
**Time:** 2 seconds  
**Problem:** Have to remember to restart

#### 6. Manual Testing in Browser
```bash
# Open browser
# Click around
# Test each feature
```
**Time:** 2-5 minutes  
**Problem:** Tedious and error-prone

#### 7. Commit to Git
```bash
git add .
git commit -m "Updated feature X"
```

#### 8. Push to GitHub
```bash
git push origin main
```

#### 9. SSH into Production Server
```bash
ssh user@your-server.com
```

#### 10. Pull Latest Code on Server
```bash
cd /var/www/flask-app
git pull origin main
```

#### 11. Install Dependencies on Server
```bash
source venv/bin/activate
pip install -r requirements.txt
```

#### 12. Restart Application on Server
```bash
sudo systemctl restart flask-app
# or
pkill -f "python app.py"
python app.py &
```

#### 13. Verify Deployment
```bash
curl http://your-server.com/health
```

#### 14. Monitor for Errors
```bash
tail -f /var/log/flask-app.log
```

---

### ⏱️ Total Manual Deployment Time

| Step | Time | 
|------|------|
| Code changes | 10-30 min |
| Activate venv | 5 sec |
| Run tests | 5 sec |
| Start app locally | 2 sec |
| Manual testing | 2-5 min |
| Git commit/push | 30 sec |
| SSH to server | 10 sec |
| Pull code | 5 sec |
| Install dependencies | 10-30 sec |
| Restart app | 10 sec |
| Verify deployment | 30 sec |
| Monitor logs | 2-5 min |
| **TOTAL** | **15-45 minutes** |

---

### 😰 Problems with Manual Deployment

1. **Time-consuming**: 15-45 minutes per deployment
2. **Error-prone**: Easy to forget steps (forgot to run tests? Oops!)
3. **Not scalable**: Can't deploy 10 times a day
4. **Risky**: No rollback if something breaks
5. **Stressful**: Especially at night or weekends
6. **Manual testing**: Humans miss things
7. **Documentation**: Have to remember all steps
8. **Coordination**: Multiple developers = conflicts

---

## 🎯 What Jenkins Will Automate

**With Jenkins, this entire process becomes:**

```bash
git push origin main
```

**That's it!** 🎉

Jenkins will automatically:
- ✅ Detect the push
- ✅ Pull the code
- ✅ Create virtual environment
- ✅ Install dependencies
- ✅ Run all 20 tests
- ✅ Build the application
- ✅ Deploy to server
- ✅ Run health checks
- ✅ Send notification (success/failure)

**Time:** 2-5 minutes (automated, no human intervention)

---

## 🔧 Common Issues

### Issue 1: Port Already in Use
```
Error: Address already in use
```

**Solution:**
```bash
# Find process using port 5000
lsof -i :5000

# Kill the process
kill -9 <PID>

# Or use different port
export FLASK_PORT=5001
python app.py
```

---

### Issue 2: Module Not Found
```
ModuleNotFoundError: No module named 'flask'
```

**Solution:**
```bash
# Make sure virtual environment is activated
source .venv/bin/activate

# Reinstall dependencies
uv pip install -r requirements.txt
```

---

### Issue 3: Tests Failing
```
FAILED test_app.py::test_something
```

**Solution:**
```bash
# Run single test with more details
pytest test_app.py::TestClassName::test_method_name -v -s

# Check what went wrong
pytest --pdb  # Drops into debugger on failure
```

---

### Issue 4: Cannot Access from Other Devices
**Problem:** Can't access http://192.168.x.x:5000 from phone/tablet

**Solution:**
```bash
# Make sure app runs on 0.0.0.0 (not 127.0.0.1)
# This is already set in app.py line 139

# Check firewall (macOS)
# System Preferences → Security & Privacy → Firewall
# Allow incoming connections for Python
```

---

## 📊 Summary: Manual vs Automated

| Aspect | Manual | With Jenkins |
|--------|--------|--------------|
| **Deployment Time** | 15-45 min | 2-5 min |
| **Human Effort** | High | Minimal |
| **Error Rate** | High | Low |
| **Consistency** | Variable | Always same |
| **Scalability** | Poor | Excellent |
| **Documentation** | Manual | Auto-generated |
| **Rollback** | Manual | Automated |
| **Notifications** | Manual | Automated |
| **Best Time to Deploy** | Business hours | Anytime (24/7) |

---

## 🎓 Learning Objectives Achieved

After following this guide, you now understand:

1. ✅ **What manual deployment looks like** (the pain!)
2. ✅ **How to set up a Python project** with UV
3. ✅ **How to write and run tests** with pytest
4. ✅ **How a Flask application works** (routes, templates, API)
5. ✅ **The repetitive nature** of deployment tasks
6. ✅ **Why automation is needed** (Jenkins motivation!)

---

## 🚀 Next Steps

Now that you understand the manual process, you're ready to:

1. **Push this code to GitHub**
2. **Set up Jenkins** (local or Docker)
3. **Create a Jenkins Pipeline**
4. **Watch Jenkins automate everything!**

When you're ready, ask me about:
- Jenkins installation
- Jenkins workspace setup
- Required plugins
- Pipeline creation
- GitHub integration

---

## 📞 Quick Reference Commands

```bash
# Activate virtual environment
source .venv/bin/activate

# Install dependencies
uv pip install -r requirements.txt

# Run application
python app.py

# Run tests
pytest -v

# Test API
curl http://localhost:5000/api/tasks

# Check health
curl http://localhost:5000/health

# Deactivate virtual environment
deactivate
```

---

**🎉 Congratulations!** You now have a fully working Flask app and understand the pain of manual deployment. Time to let Jenkins take over! 🤖
