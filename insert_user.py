import sqlite3
import hashlib
import os
from datetime import datetime

DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "barron_defects.db")

# ── Edit these fields ─────────────────────────────────────────────────────────
USERNAME = "Matlhatsi"
EMAIL    = "matlhatsi.hutamo.com"
PASSWORD = "ADMIN1234"
ROLE     = "admin"   # "admin" or "user"
# ─────────────────────────────────────────────────────────────────────────────

pw = hashlib.sha256(PASSWORD.encode()).hexdigest()
created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

conn = sqlite3.connect(DATABASE)
c = conn.cursor()

existing = c.execute("SELECT id FROM users WHERE username=?", (USERNAME,)).fetchone()
if existing:
    print(f"[SKIP] User '{USERNAME}' already exists.")
else:
    c.execute(
        "INSERT INTO users (username, email, password, role, created_at) VALUES (?,?,?,?,?)",
        (USERNAME, EMAIL, pw, ROLE, created_at)
    )
    conn.commit()
    print(f"[OK] User '{USERNAME}' inserted as {ROLE}.")

conn.close()
