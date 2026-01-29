import sqlite3
import hashlib

def update_user_credentials():
    """Update user credentials directly in SQLite database."""
    try:
        # Connect to the database
        conn = sqlite3.connect('inventory.db')
        cursor = conn.cursor()
        
        # Hash the new password using SHA256 (same as our security.py)
        new_password_hash = hashlib.sha256("Midhun@123".encode()).hexdigest()
        
        # Delete existing admin user
        cursor.execute("DELETE FROM users WHERE username = 'admin'")
        
        # Delete existing root user if exists
        cursor.execute("DELETE FROM users WHERE username = 'root'")
        
        # Insert new root user
        cursor.execute("""
            INSERT INTO users (username, email, full_name, hashed_password, role, is_active, created_at)
            VALUES (?, ?, ?, ?, ?, ?, datetime('now'))
        """, (
            'root',
            'root@inventory.com',
            'Root Administrator',
            new_password_hash,
            'admin',
            1
        ))
        
        # Commit changes
        conn.commit()
        
        print("✅ User credentials updated successfully!")
        print("Username: root")
        print("Password: Midhun@123")
        print("Email: root@inventory.com")
        
        # Verify the update
        cursor.execute("SELECT username, email, full_name, role FROM users WHERE username = 'root'")
        user = cursor.fetchone()
        if user:
            print(f"✅ Verified: User {user[0]} exists with email {user[1]}")
        
    except Exception as e:
        print(f"❌ Error updating user: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    update_user_credentials()