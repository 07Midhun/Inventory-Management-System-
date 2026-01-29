#!/usr/bin/env python3
"""
Script to update user credentials in the database
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy.orm import Session
from app.db.session import SessionLocal, engine
from app.db.base import Base
from app.models.user import User
from app.core.security import get_password_hash

# Create all tables
Base.metadata.create_all(bind=engine)

def update_user():
    """Update user credentials."""
    db: Session = SessionLocal()
    
    try:
        # Delete existing admin user if exists
        existing_admin = db.query(User).filter(User.username == "admin").first()
        if existing_admin:
            db.delete(existing_admin)
        
        # Delete existing root user if exists
        existing_root = db.query(User).filter(User.username == "root").first()
        if existing_root:
            db.delete(existing_root)
        
        # Create new root user
        root_user = User(
            username="root",
            email="root@inventory.com",
            full_name="Root Administrator",
            hashed_password=get_password_hash("Midhun@123"),
            role="admin",
            is_active=True
        )
        db.add(root_user)
        db.commit()
        
        print("✅ User credentials updated successfully!")
        print("Username: root")
        print("Password: Midhun@123")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Error updating user: {e}")
        raise
    finally:
        db.close()

if __name__ == "__main__":
    update_user()