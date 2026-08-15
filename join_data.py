import sqlite3
import os

DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "barron_defects.db")

# ── Edit these fields ─────────────────────────────────────────────────────────
JOIN_TYPE = "inner"   # "inner", "left", or "all_users"
# "inner"     - only users who have logged at least one defect
# "left"      - all users, including those with no defects
# "all_users" - summary count of defects per user
# ─────────────────────────────────────────────────────────────────────────────

conn = sqlite3.connect(DATABASE)
conn.row_factory = sqlite3.Row
c = conn.cursor()

if JOIN_TYPE == "inner":
    print("=" * 70)
    print("INNER JOIN — Users who have logged defects")
    print("=" * 70)
    rows = c.execute("""
        SELECT users.id, users.username, users.role,
               defects.id AS defect_id, defects.defect_type,
               defects.product_code, defects.status, defects.date_logged
        FROM defects
        JOIN users ON defects.logged_by = users.username
        ORDER BY defects.date_logged DESC
    """).fetchall()
    if rows:
        for row in rows:
            print(f"  User       : {row['username']} (ID {row['id']}, {row['role']})")
            print(f"  Defect ID  : {row['defect_id']}")
            print(f"  Type       : {row['defect_type']}")
            print(f"  Product    : {row['product_code']}")
            print(f"  Status     : {row['status']}")
            print(f"  Date       : {row['date_logged']}")
            print("-" * 70)
    else:
        print("  No matching records found.")

elif JOIN_TYPE == "left":
    print("=" * 70)
    print("LEFT JOIN — All users with their defects (NULL if none logged)")
    print("=" * 70)
    rows = c.execute("""
        SELECT users.id, users.username, users.role,
               defects.id AS defect_id, defects.defect_type,
               defects.product_code, defects.status, defects.date_logged
        FROM users
        LEFT JOIN defects ON defects.logged_by = users.username
        ORDER BY users.username, defects.date_logged DESC
    """).fetchall()
    if rows:
        for row in rows:
            print(f"  User       : {row['username']} (ID {row['id']}, {row['role']})")
            print(f"  Defect ID  : {row['defect_id'] or 'None'}")
            print(f"  Type       : {row['defect_type'] or 'None'}")
            print(f"  Product    : {row['product_code'] or 'None'}")
            print(f"  Status     : {row['status'] or 'None'}")
            print(f"  Date       : {row['date_logged'] or 'None'}")
            print("-" * 70)
    else:
        print("  No records found.")

elif JOIN_TYPE == "all_users":
    print("=" * 70)
    print("SUMMARY — Defect count per user")
    print("=" * 70)
    rows = c.execute("""
        SELECT users.username, users.role,
               COUNT(defects.id) AS total_defects
        FROM users
        LEFT JOIN defects ON defects.logged_by = users.username
        GROUP BY users.username, users.role
        ORDER BY total_defects DESC
    """).fetchall()
    if rows:
        for row in rows:
            print(f"  {row['username']:<20} Role: {row['role']:<10} Defects Logged: {row['total_defects']}")
    else:
        print("  No records found.")

else:
    print("[ERROR] JOIN_TYPE must be 'inner', 'left', or 'all_users'.")

conn.close()
