# 📦 Cloud-Based Inventory Management System

A comprehensive cloud-based inventory management system designed specifically for small businesses. Built with FastAPI, MySQL, and deployed on AWS EC2.

## 🚀 Features

- **Product Management**: Complete CRUD operations for products, categories, and suppliers
- **Stock Tracking**: Real-time inventory levels across multiple warehouses
- **Stock Movements**: Track inbound, outbound, and adjustment transactions
- **Low Stock Alerts**: Automated alerts when stock levels fall below threshold
- **Dashboard**: Comprehensive overview with key metrics and recent activities
- **Reports**: Low stock reports, stock value analysis, and system alerts
- **User Authentication**: Secure JWT-based authentication with role-based access control
- **RESTful API**: Well-documented API with Swagger UI integration

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | FastAPI (Python) |
| Server | Uvicorn |
| Database | MySQL |
| Cloud | Amazon Web Services – EC2 |
| OS | Ubuntu Linux |
| Frontend | HTML + CSS + JavaScript |
| API Documentation | Swagger UI (built-in) |

## 📋 Prerequisites

- Python 3.9+
- MySQL 8.0+
- AWS EC2 instance (Ubuntu 22.04 LTS recommended)
- pip package manager

## 🔧 Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd "Cloud-Based Inventory Management System"
```

### 2. Create Virtual Environment

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Database

#### Option A: Local MySQL Setup

```bash
# Login to MySQL
mysql -u root -p

# Create database and user
CREATE DATABASE inventory_db;
CREATE USER 'inventory_user'@'localhost' IDENTIFIED BY 'inventory_pass';
GRANT ALL PRIVILEGES ON inventory_db.* TO 'inventory_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

#### Option B: Update Configuration

Edit `app/core/config.py` or create a `.env` file:

```env
DATABASE_URL=mysql+pymysql://inventory_user:inventory_pass@localhost/inventory_db
SECRET_KEY=your-secret-key-here
```

### 5. Initialize Database

```bash
python -m app.db.init_db
```

This will:
- Create all database tables
- Create a default admin user (username: `admin`, password: `admin123`)
- Seed sample categories, suppliers, warehouses, and products

### 6. Run the Application

#### Development Mode

```bash
python -m app.main
```

Or:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The application will be available at:
- **Web Interface**: http://localhost:8000
- **API Documentation**: http://localhost:8000/api/docs
- **Alternative API Docs**: http://localhost:8000/api/redoc

### Default Login Credentials

- **Username**: `admin`
- **Password**: `admin123`

## ☁️ AWS EC2 Deployment

### 1. Launch EC2 Instance

- Choose **Ubuntu 22.04 LTS** AMI
- Instance type: **t2.micro** (free tier) or larger
- Configure security group:
  - SSH (22) - from your IP
  - HTTP (80) - from anywhere
  - Custom TCP (8000) - for FastAPI

### 2. Connect to EC2 Instance

```bash
ssh -i your-key.pem ubuntu@your-ec2-ip
```

### 3. Install Dependencies on EC2

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and pip
sudo apt install python3 python3-pip python3-venv -y

# Install MySQL
sudo apt install mysql-server -y

# Secure MySQL installation
sudo mysql_secure_installation
```

### 4. Setup MySQL Database

```bash
sudo mysql -u root -p
```

```sql
CREATE DATABASE inventory_db;
CREATE USER 'inventory_user'@'localhost' IDENTIFIED BY 'inventory_pass';
GRANT ALL PRIVILEGES ON inventory_db.* TO 'inventory_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

### 5. Deploy Application

```bash
# Clone your repository or upload files
git clone <repository-url>
cd "Cloud-Based Inventory Management System"

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Initialize database
python -m app.db.init_db

# Install systemd service (optional)
sudo nano /etc/systemd/system/inventory.service
```

### 6. Create Systemd Service (Optional)

Create `/etc/systemd/system/inventory.service`:

```ini
[Unit]
Description=Inventory Management System
After=network.target mysql.service

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/Cloud-Based Inventory Management System
Environment="PATH=/home/ubuntu/Cloud-Based Inventory Management System/venv/bin"
ExecStart=/home/ubuntu/Cloud-Based Inventory Management System/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000

[Install]
WantedBy=multi-user.target
```

Start the service:

```bash
sudo systemctl daemon-reload
sudo systemctl enable inventory
sudo systemctl start inventory
sudo systemctl status inventory
```

### 7. Setup Nginx Reverse Proxy (Optional)

```bash
sudo apt install nginx -y
sudo nano /etc/nginx/sites-available/inventory
```

Add configuration:

```nginx
server {
    listen 80;
    server_name your-ec2-ip-or-domain;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Enable and start:

```bash
sudo ln -s /etc/nginx/sites-available/inventory /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

## 📚 API Documentation

Once the application is running, visit:
- **Swagger UI**: http://your-server:8000/api/docs
- **ReDoc**: http://your-server:8000/api/redoc

### Key API Endpoints

#### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login and get access token

#### Products
- `GET /api/products` - List all products
- `POST /api/products` - Create new product
- `GET /api/products/{id}` - Get product by ID
- `PUT /api/products/{id}` - Update product
- `DELETE /api/products/{id}` - Delete product

#### Inventory
- `POST /api/inventory/movements` - Record stock movement
- `GET /api/inventory/movements` - Get movement history
- `GET /api/inventory/alerts` - Get system alerts

#### Reports
- `GET /api/reports/dashboard` - Get dashboard statistics
- `GET /api/reports/low-stock` - Get low stock report
- `GET /api/reports/stock-value` - Get stock value report

## 🗂️ Project Structure

```
Cloud-Based Inventory Management System/
├── app/
│   ├── api/              # API routes
│   │   ├── auth.py       # Authentication endpoints
│   │   ├── products.py   # Product management endpoints
│   │   ├── inventory.py  # Inventory operations
│   │   └── reports.py    # Reporting endpoints
│   ├── core/             # Core configuration
│   │   ├── config.py     # Application settings
│   │   ├── security.py   # Authentication & security
│   │   └── constants.py  # Application constants
│   ├── db/               # Database configuration
│   │   ├── base.py       # SQLAlchemy base
│   │   ├── session.py    # Database session
│   │   └── init_db.py    # Database initialization
│   ├── models/           # SQLAlchemy models
│   │   ├── user.py       # User model
│   │   └── product.py    # Product, Category, Supplier, Warehouse models
│   ├── schemas/          # Pydantic schemas
│   │   ├── user.py       # User schemas
│   │   └── product.py    # Product schemas
│   ├── static/           # Static files
│   │   └── css/          # CSS stylesheets
│   ├── templates/        # HTML templates
│   │   ├── base.html     # Base template
│   │   ├── login.html    # Login page
│   │   ├── dashboard.html # Dashboard
│   │   ├── products.html # Product management
│   │   ├── stock_movement.html # Stock movements
│   │   └── reports.html  # Reports
│   └── main.py           # FastAPI application entry point
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── PROBLEM_STATEMENT_ANALYSIS.md # Problem statement analysis
```

## 🔐 Security Notes

- **Change default credentials** in production
- **Update SECRET_KEY** in `app/core/config.py` or use environment variables
- **Use HTTPS** in production (configure SSL certificate)
- **Restrict database access** to localhost only
- **Implement rate limiting** for API endpoints
- **Regular security updates** for dependencies

## 🧪 Testing

### Manual Testing via Swagger UI

1. Navigate to http://localhost:8000/api/docs
2. Use the "Authorize" button to login and get JWT token
3. Test endpoints directly from the UI

### API Testing with curl

```bash
# Login
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"

# Get products (use token from login response)
curl -X GET "http://localhost:8000/api/products" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

## 📊 Database Schema

- **users**: User accounts and authentication
- **categories**: Product categories
- **suppliers**: Supplier information
- **products**: Product catalog
- **warehouses**: Warehouse/location information
- **stock_levels**: Current stock quantities per product/warehouse
- **stock_movements**: History of all inventory transactions
- **alerts**: Low stock and system alerts

## 🐛 Troubleshooting

### Database Connection Issues

```bash
# Check MySQL is running
sudo systemctl status mysql

# Test connection
mysql -u inventory_user -p inventory_db
```

### Port Already in Use

```bash
# Find process using port 8000
sudo lsof -i :8000

# Kill process
sudo kill -9 <PID>
```

### Import Errors

```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

## 📝 License

This project is created for educational purposes as part of Cloud Computing Lab coursework.

## 👥 Contributors

- Developed for Cloud Computing Lab Project
- Tech Stack: FastAPI, MySQL, AWS EC2

## 📞 Support

For issues and questions:
1. Check the API documentation at `/api/docs`
2. Review the problem statement analysis document
3. Check database logs and application logs

---

**Built with ❤️ using FastAPI and AWS EC2**

