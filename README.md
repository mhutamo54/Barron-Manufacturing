# Barron Defects Management System

A web-based defect tracking system built with Python (Flask), SQLite, HTML, JavaScript, and Tailwind CSS.

---

## Requirements

- Python 3.10 or higher
- pip
- A modern web browser (Chrome, Edge, or Firefox)
- Windows machine on the factory LAN (or any machine for local use)

---

## Deployment — Step by Step

### Step 1 — Copy the project to the server

Copy the entire `barron-defects-system` folder to the server machine. Place it somewhere stable, for example:

```
C:\Apps\barron-defects-system
```

### Step 2 — Open a terminal in the project folder

```bash
cd C:\Apps\barron-defects-system
```

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

This installs Flask and all other required packages. Only needs to be done once, or after a requirements update.

### Step 4 — Run the application

```bash
python app.py
```

The database file `barron_defects.db` is created automatically on first run. No manual setup needed.

### Step 5 — Access the system

On the server machine:
```
http://127.0.0.1:5000
```

From any other machine on the same network, replace `127.0.0.1` with the server's IP address:
```
http://<server-ip>:5000
```

### Step 6 — Log in and change the default password

Default credentials:

| Username | Password |
|----------|----------|
| admin    | admin123 |

> **Important:** Log in as admin immediately after first deployment and change the password via the Admin page.

---

## Updating to a New Version

1. Stop the running application (`Ctrl+C` in the terminal).
2. Replace the project files with the new version. **Do not delete `barron_defects.db`** — this is your data.
3. Run `pip install -r requirements.txt` again in case dependencies changed.
4. Start the application again with `python app.py`.

---

## Run Tests

Run the full test suite before any deployment to confirm everything is working:

```bash
python -m pytest tests/test_app.py -v
```

All 20 tests should pass. If any fail, do not deploy until the issue is resolved.

---

## Troubleshooting

| Problem | Cause | Fix |
|---------|-------|-----|
| `no such table: users` on startup | Database path issue | Ensure you are running `python app.py` from inside the project folder |
| Login always fails | Secret key changed on restart | The secret key in app.py must be a fixed string, not `os.urandom()` |
| Port 5000 already in use | Another process is using the port | Change the port in app.py: `app.run(port=5001)` |
| Page not accessible from other machines | Firewall blocking port 5000 | Allow port 5000 through Windows Firewall |

---

## Project Structure

```
barron-defects-system/
├── app.py                  # Flask routes and API
├── database.py             # SQLite schema and connection
├── requirements.txt        # Python dependencies
├── barron_defects.db       # SQLite database (auto-created on first run)
├── templates/
│   ├── base.html           # Shared layout with sidebar navigation
│   ├── login.html          # Login page
│   ├── dashboard.html      # KPI cards and charts
│   ├── defects.html        # Defect log and management
│   ├── reports.html        # Reports and CSV export
│   └── admin.html          # User management (admin only)
├── tests/
│   └── test_app.py         # 20 automated test cases
└── docs/
    ├── system_requirements.md
    ├── test_results_and_debug_log.md
    ├── assignment_writeup.md
    ├── barron_diagrams.pdf
    └── diagrams.html
```

---

## Features

- Log internal rejects and customer returns
- Dashboard with KPI cards, trend charts, and cost tracking
- Root cause and corrective action tracking
- Filter and search defects
- Export full defect log to CSV
- Role-based access (admin / user)
- User management for admins
