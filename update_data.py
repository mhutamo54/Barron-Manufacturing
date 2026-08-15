import sqlite3
import hashlib
import os

DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "barron_defects.db")

# ── Edit these fields ─────────────────────────────────────────────────────────
UPDATE_TYPE = "user"   # "user" or "defect"
UPDATE_ID   = 2        # ID of the record to update

# Fields for UPDATE_TYPE = "user" (set to None to skip that field)
USER_FIELDS = {
    "username" : None,
    "email"    : None,
    "password" : None,   # plain text — will be hashed automatically
    "role"     : None,   # "admin" or "user"
}

# Fields for UPDATE_TYPE = "defect" (set to None to skip that field)
DEFECT_FIELDS = {
    "defect_type"       : None,
    "product_code"      : None,
    "description"       : None,
    "quantity"          : None,
    "cost_per_unit"     : None,
    "root_cause"        : None,
    "corrective_action" : None,
    "status"            : None,   # "Open", "In Progress", "Closed"
}
# ─────────────────────────────────────────────────────────────────────────────

conn = sqlite3.connect(DATABASE)
conn.row_factory = sqlite3.Row
c = conn.cursor()

if UPDATE_TYPE == "user":
    row = c.execute("SELECT id, username FROM users WHERE id=?", (UPDATE_ID,)).fetchone()
    if not row:
        print(f"[SKIP] No user found with ID {UPDATE_ID}.")
    else:
        fields = {k: v for k, v in USER_FIELDS.items() if v is not None}
        if not fields:
            print("[SKIP] No fields to update. Set at least one value in USER_FIELDS.")
        else:
            if "password" in fields:
                fields["password"] = hashlib.sha256(fields["password"].encode()).hexdigest()
            set_clause = ", ".join(f"{k}=?" for k in fields)
            values = list(fields.values()) + [UPDATE_ID]
            c.execute(f"UPDATE users SET {set_clause} WHERE id=?", values)
            conn.commit()
            print(f"[OK] User ID {UPDATE_ID} ('{row['username']}') updated: {list(fields.keys())}")

elif UPDATE_TYPE == "defect":
    row = c.execute("SELECT id, product_code, defect_type FROM defects WHERE id=?", (UPDATE_ID,)).fetchone()
    if not row:
        print(f"[SKIP] No defect found with ID {UPDATE_ID}.")
    else:
        fields = {k: v for k, v in DEFECT_FIELDS.items() if v is not None}
        if not fields:
            print("[SKIP] No fields to update. Set at least one value in DEFECT_FIELDS.")
        else:
            set_clause = ", ".join(f"{k}=?" for k in fields)
            values = list(fields.values()) + [UPDATE_ID]
            c.execute(f"UPDATE defects SET {set_clause} WHERE id=?", values)
            conn.commit()
            print(f"[OK] Defect ID {UPDATE_ID} ({row['defect_type']} - {row['product_code']}) updated: {list(fields.keys())}")

else:
    print("[ERROR] UPDATE_TYPE must be 'user' or 'defect'.")

conn.close()
