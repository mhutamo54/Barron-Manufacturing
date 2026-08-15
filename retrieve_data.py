import sqlite3
import os

DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "barron_defects.db")

conn = sqlite3.connect(DATABASE)
conn.row_factory = sqlite3.Row
c = conn.cursor()

# ── Retrieve all users ────────────────────────────────────────────────────────
print("=" * 60)
print("USERS")
print("=" * 60)
users = c.execute("SELECT id, username, email, role, created_at FROM users").fetchall()
if users:
    for row in users:
        print(f"  ID       : {row['id']}")
        print(f"  Username : {row['username']}")
        print(f"  Email    : {row['email']}")
        print(f"  Role     : {row['role']}")
        print(f"  Created  : {row['created_at']}")
        print("-" * 60)
else:
    print("  No users found.")

# ── Retrieve all defects ──────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("DEFECTS")
print("=" * 60)
defects = c.execute("SELECT * FROM defects").fetchall()
if defects:
    for row in defects:
        print(f"  ID                : {row['id']}")
        print(f"  Type              : {row['defect_type']}")
        print(f"  Product Code      : {row['product_code']}")
        print(f"  Description       : {row['description']}")
        print(f"  Quantity          : {row['quantity']}")
        print(f"  Cost Per Unit     : {row['cost_per_unit']}")
        print(f"  Root Cause        : {row['root_cause']}")
        print(f"  Corrective Action : {row['corrective_action']}")
        print(f"  Logged By         : {row['logged_by']}")
        print(f"  Date Logged       : {row['date_logged']}")
        print(f"  Status            : {row['status']}")
        print("-" * 60)
else:
    print("  No defects found.")

conn.close()
