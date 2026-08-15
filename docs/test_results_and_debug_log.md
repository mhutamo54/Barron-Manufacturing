# Test Results & Debug Log
# Barron Defects Management System
# Version 1.0 | 2024

---

## Test Environment

| Item        | Detail                                                              |
|-------------|---------------------------------------------------------------------|
| OS          | Windows 10/11                                                       |
| Python      | 3.14.3                                                              |
| Flask       | 3.0.3                                                               |
| pytest      | 9.1.1                                                               |
| Database    | SQLite (isolated temp file per test via pytest fixture)             |
| Run command | `python -m pytest tests/test_app.py -v`                             |

---

## Test Results

| TC ID  | Test Name                           | Expected Result        | Actual Result          | Status |
|--------|-------------------------------------|------------------------|------------------------|--------|
| TC-001 | Login with valid credentials        | 200, success=true      | 200, success=true      | PASS   |
| TC-002 | Login with invalid credentials      | 401, success=false     | 401, success=false     | PASS   |
| TC-003 | Dashboard requires authentication   | 302 redirect to login  | 302 redirect to login  | PASS   |
| TC-004 | Log internal defect                 | 201 created            | 201 created            | PASS   |
| TC-005 | Log customer return defect          | 201 created            | 201 created            | PASS   |
| TC-006 | Log defect with missing field       | 400 bad request        | 400 bad request        | PASS   |
| TC-007 | Get all defects                     | 200, list returned     | 200, list returned     | PASS   |
| TC-008 | Filter defects by type              | Only internal returned | Only internal returned | PASS   |
| TC-009 | Update defect root cause and status | 200, success=true      | 200, success=true      | PASS   |
| TC-010 | Delete defect as admin              | 200, success=true      | 200, success=true      | PASS   |
| TC-011 | Stats API returns correct structure | All 7 keys present     | All 7 keys present     | PASS   |
| TC-012 | Create new user as admin            | 201 created            | 201 created            | PASS   |
| TC-013 | Duplicate username rejected         | 400 bad request        | 400 bad request        | PASS   |
| TC-014 | Non-admin cannot delete defects     | 401 unauthorized       | 401 unauthorized       | PASS   |
| TC-015 | Unauthenticated API access blocked  | 401 unauthorized       | 401 unauthorized       | PASS   |

**Result: 15 / 15 PASSED — completed in 8.68s**

---

## Debug Log

### BUG-001 — Login always returning 401 (live app)
- **Date:** 2024-06-10
- **Symptom:** Every POST to /login returned 401 even with correct credentials.
  The test suite passed fine but the running app would not accept any login.
- **Root Cause:** `app.secret_key = os.urandom(24)` generates a new random key
  every time the process starts. Flask's debug mode runs a stat reloader that
  restarts the process automatically on startup, which changed the secret key
  mid-session and invalidated any session that had just been created.
- **Fix:** Replaced `os.urandom(24)` with a fixed string secret key so the key
  stays the same across reloads.
- **Status:** Resolved

---

### BUG-002 — `sqlite3.OperationalError: no such table: users`
- **Date:** 2024-06-10
- **Symptom:** After fixing BUG-001, login started throwing a 500 error with
  `no such table: users` in the traceback.
- **Root Cause:** `init_db()` was called inside `with app.app_context()` which
  pushed a Flask application context. Inside that context, `get_db()` uses
  Flask's `g` object to cache the connection. However, `init_db()` was using
  its own direct `sqlite3.connect(DATABASE)` call — a separate connection that
  wrote the schema and admin user to the db file, then closed. When a real
  request came in, `get_db()` opened a fresh connection via `g`, but because
  `DATABASE` was set as a relative path (`"barron_defects.db"`), the path
  resolved differently depending on the working directory at the time of the
  call. The tables existed in one file but `get_db()` was connecting to another.
- **Fix:** Changed `DATABASE` to use `os.path.abspath(__file__)` so both
  `init_db()` and `get_db()` always resolve to the same absolute file path
  regardless of where Python is run from. Also moved `init_db()` out of the
  app context block and called it directly at module level, since it no longer
  needs Flask's `g`.
- **Status:** Resolved

---

### BUG-003 — Monthly trend chart displaying months in reverse order
- **Date:** 2024-06-11
- **Symptom:** The dashboard trend chart showed the most recent month on the
  left and the oldest on the right — the opposite of what you'd expect.
- **Root Cause:** The SQL query used `ORDER BY month DESC LIMIT 12` to get the
  last 12 months, which returns them newest-first. The JavaScript was passing
  this array directly to Chart.js without reversing it.
- **Fix:** Added `.reverse()` on the months array in the dashboard JavaScript
  before building the chart labels and data arrays.
- **Status:** Resolved

---

### BUG-004 — CSV export breaking on multi-line descriptions
- **Date:** 2024-06-12
- **Symptom:** Exported CSV files opened incorrectly in Excel when any defect
  description contained a comma or a line break — the row would split across
  multiple lines.
- **Root Cause:** The description, root_cause, and corrective_action fields
  were being written to the CSV without being wrapped in double quotes, so
  any special characters in those fields broke the CSV format.
- **Fix:** Wrapped those three fields in double quotes in the `exportCSV()`
  JavaScript function so they are treated as a single CSV value regardless
  of their content.
- **Status:** Resolved

---

### BUG-005 — 500 error instead of 401 for unauthenticated API requests
- **Date:** 2024-06-12
- **Symptom:** Calling `/api/defects` without being logged in returned a 500
  server error instead of a clean 401 unauthorized response.
- **Root Cause:** The route was accessing `session["username"]` to set the
  `logged_by` field before checking whether the user was actually logged in.
  When no session existed, `session["username"]` raised a `KeyError` which
  Flask converted to a 500.
- **Fix:** Moved the `if "user_id" not in session` guard to the very top of
  every API route handler, before any session key is accessed.
- **Status:** Resolved
