import sqlite3
import os

DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "barron_defects.db")

# ── Edit these fields ─────────────────────────────────────────────────────────
DELETE_TYPE = "user"   # "user" or "defect"
DELETE_ID   = 2        # ID of the record to delete
# ─────────────────────────────────────────────────────────────────────────────

conn = sqlite3.connect(DATABASE)
conn.row_factory = sqlite3.Row
c = conn.cursor()

if DELETE_TYPE == "user":
    row = c.execute("SELECT id, username, role FROM users WHERE id=?", (DELETE_ID,)).fetchone()
    if not row:
        print(f"[SKIP] No user found with ID {DELETE_ID}.")
    elif row["username"] == "admin":
        print("[BLOCKED] Cannot delete the default admin account.")
    else:
        c.execute("DELETE FROM users WHERE id=?", (DELETE_ID,))
        conn.commit()
        print(f"[OK] User '{row['username']}' (ID {DELETE_ID}) deleted.")

elif DELETE_TYPE == "defect":
    row = c.execute("SELECT id, product_code, defect_type FROM defects WHERE id=?", (DELETE_ID,)).fetchone()
    if not row:
        print(f"[SKIP] No defect found with ID {DELETE_ID}.")
    else:
        c.execute("DELETE FROM defects WHERE id=?", (DELETE_ID,))
        conn.commit()
        print(f"[OK] Defect ID {DELETE_ID} ({row['defect_type']} - {row['product_code']}) deleted.")

else:
    print("[ERROR] DELETE_TYPE must be 'user' or 'defect'.")

conn.close()
