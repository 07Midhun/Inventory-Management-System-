"""
Database initialization script.
Run this to create tables and seed initial data.
"""
from sqlalchemy.orm import Session
from app.db.session import SessionLocal, engine
from app.db.base import Base
from app.models.user import User
from app.models.product import Category, Supplier, Warehouse, Product, StockLevel
from app.core.security import get_password_hash

# Create all tables
Base.metadata.create_all(bind=engine)


def init_db():
    """Initialize database with sample data."""
    db: Session = SessionLocal()
    
    try:
        # Create default admin user if not exists
        admin_user = db.query(User).filter(User.username == "root").first()
        if not admin_user:
            admin_user = User(
                username="root",
                email="root@inventory.com",
                full_name="Root Administrator",
                hashed_password=get_password_hash("Midhun@123"),
                role="admin",
                is_active=True
            )
            db.add(admin_user)
        
        # Create sample categories
        categories_data = [
            {"name": "Electronics", "description": "Electronic products and devices"},
            {"name": "Clothing", "description": "Apparel and textiles"},
            {"name": "Food & Beverages", "description": "Food items and drinks"},
            {"name": "Office Supplies", "description": "Stationery and office equipment"},
        ]
        
        for cat_data in categories_data:
            category = db.query(Category).filter(Category.name == cat_data["name"]).first()
            if not category:
                category = Category(**cat_data)
                db.add(category)
        
        # Create sample suppliers
        suppliers_data = [
            {
                "name": "Tech Suppliers Inc",
                "contact_person": "John Doe",
                "email": "john@techsuppliers.com",
                "phone": "+1-555-0101"
            },
            {
                "name": "Fashion Wholesale Co",
                "contact_person": "Jane Smith",
                "email": "jane@fashionwholesale.com",
                "phone": "+1-555-0102"
            },
        ]
        
        for supp_data in suppliers_data:
            supplier = db.query(Supplier).filter(Supplier.name == supp_data["name"]).first()
            if not supplier:
                supplier = Supplier(**supp_data)
                db.add(supplier)
        
        # Create default warehouse
        warehouse = db.query(Warehouse).filter(Warehouse.name == "Main Warehouse").first()
        if not warehouse:
            warehouse = Warehouse(
                name="Main Warehouse",
                location="Head Office",
                address="123 Business St, City, State 12345"
            )
            db.add(warehouse)
        
        db.commit()
        
        # Create sample products
        products_data = [
            {
                "sku": "ELEC-001",
                "name": "Wireless Mouse",
                "description": "Ergonomic wireless mouse with 2-year battery",
                "category_id": 1,
                "supplier_id": 1,
                "unit_price": 29.99,
                "low_stock_threshold": 10
            },
            {
                "sku": "ELEC-002",
                "name": "USB Keyboard",
                "description": "Mechanical USB keyboard with RGB lighting",
                "category_id": 1,
                "supplier_id": 1,
                "unit_price": 79.99,
                "low_stock_threshold": 5
            },
            {
                "sku": "CLOTH-001",
                "name": "Cotton T-Shirt",
                "description": "100% cotton t-shirt, various sizes",
                "category_id": 2,
                "supplier_id": 2,
                "unit_price": 19.99,
                "low_stock_threshold": 20
            },
            {
                "sku": "OFFICE-001",
                "name": "A4 Copy Paper",
                "description": "Premium A4 copy paper, 500 sheets per ream",
                "category_id": 4,
                "unit_price": 8.99,
                "low_stock_threshold": 50
            },
        ]
        
        for prod_data in products_data:
            product = db.query(Product).filter(Product.sku == prod_data["sku"]).first()
            if not product:
                product = Product(**prod_data)
                db.add(product)
                db.flush()  # Get product ID
                
                # Create initial stock level
                stock_level = StockLevel(
                    product_id=product.id,
                    warehouse_id=1,  # Main Warehouse
                    quantity=25  # Initial stock
                )
                db.add(stock_level)
        
        db.commit()
        print("✅ Database initialized successfully!")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Error initializing database: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    init_db()

