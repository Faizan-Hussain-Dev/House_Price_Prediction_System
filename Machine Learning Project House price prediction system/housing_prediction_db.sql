-- 1. Create the database for your project
CREATE DATABASE IF NOT EXISTS housing_prediction_db;

-- 2. Select the database
USE housing_prediction_db;

-- 3. Create the users table to store Sign Up information
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);