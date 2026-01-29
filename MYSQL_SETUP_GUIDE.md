# 🔌 MySQL Database Setup Guide

## Quick Setup Steps

### Option 1: Using MySQL Command Line (Recommended)

1. **Open MySQL Command Line**:
   - Windows: Open Command Prompt as Administrator, then type:
     ```bash
     mysql -u root -p
     ```
   - Enter your MySQL root password when prompted

2. **Run the SQL Script**:
   ```sql
   -- Copy and paste the contents of setup_mysql.sql OR run:
   source C:/MIDHUN/CLOUD_COMPUTING/Cloud-Based Inventory Management System/setup_mysql.sql
   ```

   OR manually run these commands:
   ```sql
   CREATE DATABASE IF NOT EXISTS inventory_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   CREATE USER IF NOT EXISTS 'inventory_user'@'localhost' IDENTIFIED BY 'inventory_pass';
   GRANT ALL PRIVILEGES ON inventory_db.* TO 'inventory_user'@'localhost';
   FLUSH PRIVILEGES;
   ```

3. **Verify Setup**:
   ```sql
   SHOW DATABASES;
   SELECT User, Host FROM mysql.user WHERE User = 'inventory_user';
   ```

4. **Test Connection**:
   ```sql
   mysql -u inventory_user -p inventory_db
   -- Enter password: inventory_pass
   ```

---

### Option 2: Using MySQL Workbench

1. **Open MySQL Workbench** and connect as root

2. **Open the SQL Script**:
   - File → Open SQL Script
   - Navigate to `setup_mysql.sql`
   - Or paste the SQL commands directly

3. **Execute the Script**:
   - Click the ⚡ Execute button (or press Ctrl+Shift+Enter)

4. **Verify**:
   - Check if `inventory_db` appears in the SCHEMAS panel
   - Refresh if needed

---

## After MySQL Setup

### Step 1: Install PyMySQL (if not already installed)
```bash
python -m pip install pymysql
```

### Step 2: Initialize Database Tables
```bash
python -m app.db.init_db
```

This will:
- ✅ Create all database tables (Users, Products, Categories, Suppliers, etc.)
- ✅ Create default admin user (username: `admin`, password: `admin123`)
- ✅ Seed sample data (categories, suppliers, products)

### Step 3: Verify Connection
Run the FastAPI server:
```bash
python run.py
```

If you see:
```
INFO:     Application startup complete.
```

Then the database connection is working! ✅

---

## Troubleshooting

### ❌ Error: "Can't connect to MySQL server"

**Solution:**
1. Make sure MySQL service is running:
   ```bash
   # Windows (as Administrator)
   net start MySQL80
   
   # Check service status
   sc query MySQL80
   ```

2. Verify MySQL is listening on port 3306:
   ```bash
   netstat -an | findstr 3306
   ```

---

### ❌ Error: "Access denied for user 'inventory_user'"

**Solution:**
1. Verify the user exists:
   ```sql
   SELECT User, Host FROM mysql.user WHERE User = 'inventory_user';
   ```

2. If user doesn't exist, recreate:
   ```sql
   CREATE USER 'inventory_user'@'localhost' IDENTIFIED BY 'inventory_pass';
   GRANT ALL PRIVILEGES ON inventory_db.* TO 'inventory_user'@'localhost';
   FLUSH PRIVILEGES;
   ```

3. Check password matches `app/core/config.py`:
   - Current: `inventory_pass`
   - Update config if you changed it

---

### ❌ Error: "Unknown database 'inventory_db'"

**Solution:**
```sql
CREATE DATABASE inventory_db;
```

---

### ❌ Error: "ModuleNotFoundError: No module named 'pymysql'"

**Solution:**
```bash
python -m pip install pymysql
```

---

## Database Connection String Format

Current configuration in `app/core/config.py`:
```python
DATABASE_URL = "mysql+pymysql://inventory_user:inventory_pass@localhost/inventory_db"
```

**Format**: `mysql+pymysql://username:password@host:port/database_name`

**Default values:**
- Username: `inventory_user`
- Password: `inventory_pass`
- Host: `localhost`
- Port: `3306` (default MySQL port)
- Database: `inventory_db`

---

## Custom Configuration

If you want to use different credentials:

1. **Update `app/core/config.py`**:
   ```python
   DATABASE_URL: str = "mysql+pymysql://your_user:your_password@localhost/your_db"
   ```

2. **Or create a `.env` file** in the project root:
   ```env
   DATABASE_URL=mysql+pymysql://your_user:your_password@localhost/your_db
   ```

---

## Verify Everything is Working

After setup, test the connection:

```bash
# 1. Initialize database (creates tables)
python -m app.db.init_db

# 2. Start the server
python run.py

# 3. Visit http://localhost:8000/api/docs
# 4. Try the /health endpoint
```

✅ If you see no errors, you're all set!
