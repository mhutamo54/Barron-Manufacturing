import mysql.connector
import hashlib
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta
import random

load_dotenv()

conn = mysql.connector.connect(
    host=os.getenv("MYSQL_HOST"),
    port=int(os.getenv("MYSQL_PORT", 3306)),
    user=os.getenv("MYSQL_USER"),
    password=os.getenv("MYSQL_PASSWORD"),
    database=os.getenv("MYSQL_DATABASE"),
)
c = conn.cursor()

def h(pw):
    return hashlib.sha256(pw.encode()).hexdigest()

# ── Users ─────────────────────────────────────────────────────────────────────
users = [
    ("jsmith",   "jsmith@barron.com",   h("password1"), "user",    "2024-01-15 08:00:00"),
    ("lwilson",  "lwilson@barron.com",  h("password2"), "user",    "2024-02-01 09:00:00"),
    ("mthomas",  "mthomas@barron.com",  h("password3"), "manager", "2024-02-10 10:00:00"),
    ("aproctor", "aproctor@barron.com", h("password4"), "user",    "2024-03-05 08:30:00"),
]
for u in users:
    c.execute("SELECT id FROM users WHERE username=%s", (u[0],))
    if not c.fetchone():
        c.execute(
            "INSERT INTO users (username, email, password, role, created_at) VALUES (%s,%s,%s,%s,%s)", u
        )
print(f"Users seeded.")

# ── Defects ───────────────────────────────────────────────────────────────────
defect_types   = ["internal", "customer_return", "supplier", "process"]
product_codes  = ["PRD-001", "PRD-002", "PRD-003", "PRD-004", "PRD-005", "PRD-006"]
root_causes    = ["Operator error", "Machine calibration", "Raw material fault",
                  "Design specification gap", "Process deviation", "Supplier non-conformance"]
actions        = ["Retrain operator", "Recalibrate machine", "Return to supplier",
                  "Update design spec", "Revise SOP", "Issue supplier corrective action"]
statuses       = ["Open", "Open", "In Progress", "Resolved", "Resolved"]
logged_by_list = ["jsmith", "lwilson", "mthomas", "aproctor", "admin"]

descriptions = [
    "Surface scratch on finished panel",
    "Incorrect dimensions on machined part",
    "Paint adhesion failure on exterior coat",
    "Weld porosity detected during inspection",
    "Thread damage on fastener batch",
    "Dimensional out-of-tolerance on bore",
    "Contamination found in raw material batch",
    "Label misalignment on packaged unit",
    "Electrical short in wiring harness",
    "Crack detected in cast housing",
    "Missing component in assembly kit",
    "Corrosion on untreated surface",
    "Incorrect part number shipped",
    "Seal failure under pressure test",
    "Burr left on machined edge",
]

random.seed(42)
base_date = datetime(2024, 1, 10)

defects = []
for i in range(40):
    days_offset = random.randint(0, 365)
    date_logged = (base_date + timedelta(days=days_offset)).strftime("%Y-%m-%d %H:%M:%S")
    defects.append((
        random.choice(defect_types),
        random.choice(product_codes),
        random.choice(descriptions),
        random.randint(1, 50),
        round(random.uniform(5.0, 500.0), 2),
        random.choice(root_causes),
        random.choice(actions),
        random.choice(logged_by_list),
        date_logged,
        random.choice(statuses),
    ))

c.executemany(
    """INSERT INTO defects
       (defect_type, product_code, description, quantity, cost_per_unit,
        root_cause, corrective_action, logged_by, date_logged, status)
       VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
    defects
)
print(f"Defects seeded: {len(defects)} records.")

conn.commit()
conn.close()
print("Done.")
