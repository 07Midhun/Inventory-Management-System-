# ✅ MySQL Setup Checklist

## Step-by-Step MySQL Connection Setup

### ✅ Step 1: Verify Configuration
- [x] **Configuration file exists**: `app/core/config.py`
- [x] **Connection string format**: `mysql+pymysql://inventory_user:inventory_pass@localhost/inventory_db`
- [x] **PyMySQL installed**: ✅ Version 1.1.2 detected

### ⚠️ Step 2: Set Up MySQL Database (REQUIRED - Manual Step)

**You need to do this manually in MySQL:**

#### Option A: MySQL Command Line
```bash
# 1. Open MySQL Command Line
mysql -u root -p

# 2. Run these SQL commands:
```

```sql
CREATE DATABASE IF NOT EXISTS inventory_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER IF NOT EXISTS 'inventory_user'@'localhost' IDENTIFIED BY 'inventory_pass';
GRANT ALL PRIVILEGES ON inventory_db.* TO 'inventory_user'@'localhost';
FLUSH PRIVILEGES;
```

#### Option B: MySQL Workbench
1. Open MySQL Workbench
2. Connect as root
3. Open `setup_mysql.sql` file
4. Execute the script (⚡ button)

### ✅ Step 3: Initialize Database Tables

**After MySQL is set up, run this command in your terminal (from project root):**

```bash
python -m app.db.init_db
```

Or if you're using a different Python installation:

```bash
python -m app.db.init_db
```

**This will:**
- ✅ Create all database tables
- ✅ Create admin user (username: `admin`, password: `admin123`)
- ✅ Seed sample data

### ✅ Step 4: Verify Connection

Run the server:
```bash
python run.py
```

If you see:
```
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

✅ **Success!** Database connection is working.

---

## Current Status

### ✅ Completed:
- [x] Configuration file created
- [x] PyMySQL driver installed (v1.1.2)
- [x] Database session configuration verified
- [x] SQL setup script created (`setup_mysql.sql`)

### ⏳ Pending (You need to do):
- [ ] Create MySQL database (`inventory_db`)
- [ ] Create MySQL user (`inventory_user`)
- [ ] Grant privileges
- [ ] Run database initialization script

---

## Quick Reference

**Database Connection String:**
```
mysql+pymysql://inventory_user:inventory_pass@localhost/inventory_db
```

**MySQL Credentials:**
- User: `inventory_user`
- Password: `inventory_pass`
- Database: `inventory_db`
- Host: `localhost`
- Port: `3306` (default)

---

## Need Help?

See `MYSQL_SETUP_GUIDE.md` for detailed troubleshooting.
