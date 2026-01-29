# 🚀 Quick Start Guide

## How to Run the Cloud Inventory Management System

### Prerequisites Check
- ✅ Python 3.9 or higher installed
- ✅ MySQL 8.0+ installed and running
- ✅ pip package manager available

---

## Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Note**: If you prefer using a virtual environment (recommended):

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate

# On Linux/Mac:
source venv/bin/activate

# Then install dependencies
pip install -r requirements.txt
```

---

## Step 2: Setup MySQL Database

### Option A: Using MySQL Command Line

1. **Start MySQL service** (if not already running):
   ```bash
   # Windows (as Administrator)
   net start MySQL80
   
   # Linux
   sudo systemctl start mysql
   ```

2. **Login to MySQL**:
   ```bash
   mysql -u root -p
   ```

3. **Create database and user**:
   ```sql
   CREATE DATABASE inventory_db;
   CREATE USER 'inventory_user'@'localhost' IDENTIFIED BY 'inventory_pass';
   GRANT ALL PRIVILEGES ON inventory_db.* TO 'inventory_user'@'localhost';
   FLUSH PRIVILEGES;
   EXIT;
   ```

### Option B: Use Existing Database

If you have an existing MySQL setup, update the connection string in `app/core/config.py`:
```python
DATABASE_URL: str = "mysql+pymysql://your_user:your_password@localhost/your_database"
```

---

## Step 3: Initialize Database Tables and Seed Data

```bash
python -m app.db.init_db
```

This will:
- ✅ Create all database tables
- ✅ Create default admin user (username: `admin`, password: `admin123`)
- ✅ Add sample categories, suppliers, warehouses, and products

**Expected output**:
```
✅ Database initialized successfully!
```

---

## Step 4: Run the Application

### Method 1: Using run.py (Easiest)

```bash
python run.py
```

### Method 2: Using uvicorn directly

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Method 3: Using Python module

```bash
python -m app.main
```

**Expected output**:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

---

## Step 5: Access the Application

Once the server is running, open your web browser and visit:

### 🌐 Web Interface
```
http://localhost:8000
```

### 📚 API Documentation (Swagger UI)
```
http://localhost:8000/api/docs
```

### 📖 Alternative API Docs (ReDoc)
```
http://localhost:8000/api/redoc
```

### 🔍 Health Check
```
http://localhost:8000/health
```

---

## Step 6: Login to the System

1. Go to http://localhost:8000
2. Use the default credentials:
   - **Username**: `admin`
   - **Password**: `admin123`

---

## 🛠️ Troubleshooting

### Issue: ModuleNotFoundError

**Solution**: Make sure you've installed all dependencies:
```bash
pip install -r requirements.txt
```

### Issue: Database Connection Error

**Error**: `Can't connect to MySQL server` or `Access denied`

**Solution**:
1. Check MySQL is running:
   ```bash
   # Windows
   net start MySQL80
   
   # Linux
   sudo systemctl status mysql
   ```

2. Verify database credentials in `app/core/config.py`

3. Test connection manually:
   ```bash
   mysql -u inventory_user -p inventory_db
   ```

### Issue: Port Already in Use

**Error**: `Address already in use` or `Port 8000 is already in use`

**Solution**:
```bash
# Find process using port 8000
# Windows:
netstat -ano | findstr :8000

# Linux/Mac:
lsof -i :8000

# Kill the process or use a different port:
uvicorn app.main:app --reload --host 0.0.0.0 --port 8080
```

### Issue: Import Errors

**Solution**: Make sure you're in the project root directory and virtual environment is activated:
```bash
cd "Cloud-Based Inventory Management System"
source venv/bin/activate  # or venv\Scripts\activate on Windows
```

### Issue: Tables Not Created

**Solution**: Run the initialization script:
```bash
python -m app.db.init_db
```

---

## 📝 Quick Commands Reference

```bash
# Install dependencies
pip install -r requirements.txt

# Initialize database
python -m app.db.init_db

# Run application
python run.py

# Run with custom port
uvicorn app.main:app --reload --port 8080

# Run in production mode (no auto-reload)
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

---

## ✅ Verification Checklist

After running, verify:

- [ ] Application starts without errors
- [ ] Can access http://localhost:8000
- [ ] Can see login page
- [ ] Can login with admin/admin123
- [ ] Dashboard loads with statistics
- [ ] Can access API docs at /api/docs
- [ ] Database tables are created (check MySQL)

---

## 🎯 Next Steps

1. **Explore the Dashboard**: View statistics and recent activities
2. **Add Products**: Go to Products page and add your inventory items
3. **Record Stock Movements**: Use Stock Movement page to track inventory changes
4. **View Reports**: Check Low Stock and Stock Value reports
5. **Test API**: Use Swagger UI at /api/docs to test API endpoints

---

**Happy Coding! 🚀**

