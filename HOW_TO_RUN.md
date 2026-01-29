# 🚀 How to Run the Project - Quick Guide

## Method 1: Using VS Code (Recommended)

### Step 1: Select Python Interpreter
1. Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
2. Type: **`Python: Select Interpreter`**
3. Select Python 3.9 or higher

### Step 2: Run from VS Code
1. Press **`F5`** OR
2. Go to **Run** → **Start Debugging** OR
3. Click the **Run/Debug** icon (left sidebar) → Select **"Python: FastAPI Server"** → Click **▶️**

---

## Method 2: Using Terminal

### In VS Code Terminal (`Ctrl + `` ` ``):
```bash
python run.py
```

### In PowerShell/Command Prompt:
```bash
cd "C:\MIDHUN\CLOUD_COMPUTING\Cloud-Based Inventory Management System"
python run.py
```

---

## Method 3: Using Uvicorn Directly

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

## ✅ Before Running - Checklist

- [ ] Python 3.9+ installed
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] MySQL is running
- [ ] Database initialized: `python -m app.db.init_db`

---

## 🌐 After Server Starts

- **Web Interface**: http://localhost:8000
- **API Docs**: http://localhost:8000/api/docs
- **Login**: `admin` / `admin123`

---

## ⚠️ Troubleshooting

**"Python not found"**
- Install Python from python.org
- Make sure Python is in PATH

**"Module not found"**
- Run: `pip install -r requirements.txt`

**"Database connection error"**
- Check MySQL is running
- Verify database credentials in `app/core/config.py`

**"Port already in use"**
- Change port in `run.py` or use: `uvicorn app.main:app --port 8080`

---

**Press F5 to run! 🚀**
