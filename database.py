import mysql.connector
import hashlib
import os
import redis
from flask import g
from dotenv import load_dotenv

load_dotenv()

def _config():
    return {
        "host": os.getenv("MYSQL_HOST"),
        "port": int(os.getenv("MYSQL_PORT", 3306)),
        "user": os.getenv("MYSQL_USER"),
        "password": os.getenv("MYSQL_PASSWORD"),
        "database": os.getenv("MYSQL_DATABASE"),
    }

# Redis client — single shared instance
_redis_url = os.getenv("REDIS_URL")
redis_client = redis.from_url(_redis_url, decode_responses=True) if _redis_url else None

def get_db():
    db = getattr(g, "_database", None)
    if db is None:
        db = g._database = mysql.connector.connect(**_config())
    return db

def close_db(e=None):
    db = g.pop("_database", None)
    if db is not None:
        db.close()

def init_db():
    conn = mysql.connector.connect(**_config())
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(100) UNIQUE NOT NULL,
            email VARCHAR(200) UNIQUE NOT NULL,
            password VARCHAR(255) NOT NULL,
            role VARCHAR(50) NOT NULL DEFAULT 'user',
            created_at DATETIME NOT NULL
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS defects (
            id INT AUTO_INCREMENT PRIMARY KEY,
            defect_type VARCHAR(100) NOT NULL,
            product_code VARCHAR(100) NOT NULL,
            description TEXT NOT NULL,
            quantity INT NOT NULL,
            cost_per_unit FLOAT NOT NULL,
            root_cause TEXT,
            corrective_action TEXT,
            logged_by VARCHAR(100) NOT NULL,
            date_logged DATETIME NOT NULL,
            status VARCHAR(50) NOT NULL DEFAULT 'Open'
        )
    """)
    admin_pw = hashlib.sha256("admin123".encode()).hexdigest()
    c.execute("SELECT id FROM users WHERE username='admin'")
    if not c.fetchone():
        c.execute(
            "INSERT INTO users (username, email, password, role, created_at) VALUES (%s,%s,%s,%s,%s)",
            ("admin", "admin@barron.com", admin_pw, "admin", "2024-01-01 00:00:00")
        )
    conn.commit()
    conn.close()
    print("[DB] MySQL initialised")
