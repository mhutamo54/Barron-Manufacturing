"""
buggy_demo.py
Demonstrates all 5 bugs with symptom, root cause, error, and fix.
Run: python tests/buggy_demo.py
"""

SEP = "-" * 70

# ── BUG-001 ───────────────────────────────────────────────────────────────────
print(SEP)
print("BUG-001")
print("Symptom    : Login always 401 on reload")
print("Root Cause : os.urandom(24) generates a new secret key on every restart")
print("             Sessions are invalidated on every debug reload")
print()

import os
SECRET_KEY = os.urandom(24)   # BUG: changes on every restart
print(f"Generated secret key: {SECRET_KEY}")
print("ERROR: Session cookie signed with old key is now invalid — user gets 401")
print()
print("Fix        : Replaced with a fixed string secret key in app.py")
print("             SECRET_KEY = 'barron-defects-secret-key-2024'")

# ── BUG-002 ───────────────────────────────────────────────────────────────────
print()
print(SEP)
print("BUG-002")
print("Symptom    : 500 error — no such table: users")
print("Root Cause : Relative DB path caused init_db() and get_db() to connect")
print("             to different files depending on working directory")
print()

try:
    import sqlite3
    DB_PATH = "wrong_path/barron_defects.db"   # BUG: wrong/relative path
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    print(cursor.fetchall())
    conn.close()
except Exception as e:
    print(f"ERROR: {e}")
print()
print("Fix        : Used os.path.abspath(__file__) for an absolute path in database.py")

# ── BUG-003 ───────────────────────────────────────────────────────────────────
print()
print(SEP)
print("BUG-003")
print("Symptom    : Trend chart months reversed")
print("Root Cause : SQL returns DESC order but Chart.js was not reversing the array")
print()

try:
    monthly_trend = [
        {"month": "2024-06", "count": 8},
        {"month": "2024-05", "count": 5},
        {"month": "2024-04", "count": 3},
    ]
    months = [t["month"] for t in monthly_trend]
    print(f"Months received from SQL (DESC): {months}")
    assert months == sorted(months), f"months are in wrong order for chart: {months}"
except AssertionError as e:
    print(f"ERROR: {e}")
print()
print("Fix        : Added .reverse() on the months array in dashboard JS")

# ── BUG-004 ───────────────────────────────────────────────────────────────────
print()
print(SEP)
print("BUG-004")
print("Symptom    : CSV breaks on commas in descriptions")
print("Root Cause : Text fields were not quoted in the CSV export")
print()

try:
    description = "Scratch, dent, and discolouration"
    row = [1, "internal", "PRD-001", description, 3, 50.00]
    csv_row = ",".join(str(v) for v in row)   # BUG: no quoting
    print(f"CSV row (unquoted): {csv_row}")
    column_count = len(csv_row.split(","))
    expected = 6
    assert column_count == expected, (
        f"expected {expected} columns but got {column_count} "
        f"— commas in description split the row"
    )
except AssertionError as e:
    print(f"ERROR: {e}")
print()
print("Fix        : Wrapped text fields in double quotes in exportCSV() in reports.html")

# ── BUG-005 ───────────────────────────────────────────────────────────────────
print()
print(SEP)
print("BUG-005")
print("Symptom    : 500 instead of 401 for unauthenticated requests")
print("Root Cause : session['username'] was accessed before the auth check")
print("             causing a KeyError which Flask returns as 500")
print()

try:
    session = {}   # BUG: no active session
    print("Accessing session['username'] without auth check...")
    username = session["username"]   # BUG: KeyError
    print(f"Logged in as: {username}")
except KeyError as e:
    print(f"ERROR: KeyError {e} — unhandled, Flask returns 500 instead of 401")
print()
print("Fix        : Moved the session guard to the top of every API route in app.py")
print("             if 'username' not in session: return jsonify(...), 401")

print()
print(SEP)
print("All 5 bugs demonstrated.")
print(SEP)
