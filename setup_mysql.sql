-- MySQL Database Setup Script for Cloud Inventory Management System
-- Run this script in MySQL Workbench or MySQL Command Line as root user

-- Step 1: Create the database
CREATE DATABASE IF NOT EXISTS inventory_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Step 2: Create the user (if it doesn't exist)
CREATE USER IF NOT EXISTS 'inventory_user'@'localhost' IDENTIFIED BY 'inventory_pass';

-- Step 3: Grant all privileges on the database to the user
GRANT ALL PRIVILEGES ON inventory_db.* TO 'inventory_user'@'localhost';

-- Step 4: Apply the changes
FLUSH PRIVILEGES;

-- Verify the setup (optional - uncomment to check)
-- SELECT User, Host FROM mysql.user WHERE User = 'inventory_user';
-- SHOW DATABASES LIKE 'inventory_db';
