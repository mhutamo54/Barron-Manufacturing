"""
Generates docs/Barron_Assessment_PM02.docx
MODULE: 251201-001-00-00-PM-02  Design and Manipulate Databases
NQF Level 5 | 5 Credits
Short. Prose only. No code. Short paragraphs. References attached files.
"""
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs", "Barron_Assessment_PM02.docx")

doc = Document()

for section in doc.sections:
    section.top_margin    = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin   = Cm(3)
    section.right_margin  = Cm(2.54)

doc.styles["Normal"].font.name = "Times New Roman"
doc.styles["Normal"].font.size = Pt(12)

def heading(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after  = Pt(4)
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(12)
    run.font.name = "Times New Roman"
    return p

def body(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(5)
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    return p

def simple_table(headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        for run in cell.paragraphs[0].runs:
            run.bold = True
            run.font.name = "Times New Roman"
            run.font.size = Pt(10)
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = table.rows[ri + 1].cells[ci]
            cell.text = str(val)
            for run in cell.paragraphs[0].runs:
                run.font.name = "Times New Roman"
                run.font.size = Pt(10)
    doc.add_paragraph()

# ── Cover ──────────────────────────────────────────────────────────────────────
cover = doc.add_paragraph()
cover.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = cover.add_run(
    "MODULE: 251201-001-00-00-PM-02 — Design and Manipulate Databases\n"
    "NQF Level 5 | 5 Credits | Barron Defects Management System"
)
r.bold = True
r.font.size = Pt(12)
r.font.name = "Times New Roman"

doc.add_paragraph()

# ── PS01 ───────────────────────────────────────────────────────────────────────
heading("PM-02-PS01: Design a Database")

body("The Barron system uses a SQLite database with two tables: users and defects.")

body("The users table stores each staff member's username, email, hashed password, role, and date created.")

body("The defects table stores every logged product defect — type, product code, description, quantity, cost, root cause, corrective action, who logged it, date, and status.")

body("The relationship is one-to-many. One user can log many defects, but each defect belongs to one user.")

body("This is implemented through the logged_by column in the defects table, which references the username in the users table.")

body("Both tables are created automatically by init_db() in database.py when the application starts.")

body("The database connects to Flask through get_db() in database.py. It opens one connection per request and closes it automatically when the request ends.")

body("All queries use parameterised statements to prevent SQL injection. The full schema is in database.py and the ERD is in barron_diagrams.pdf.")

# ── PS02 ───────────────────────────────────────────────────────────────────────
heading("PM-02-PS02: Manipulate Data in the Database")

body("All five SQL operations are demonstrated in the attached scripts and used in the live API routes in app.py.")

body("SELECT retrieves records. The system uses it to fetch defects and run COUNT, SUM, and GROUP BY queries for the dashboard. See retrieve_data.py.")

body("INSERT adds new records. POST /api/defects inserts a defect and POST /api/users inserts a new user with a hashed password. See insert_user.py.")

body("DELETE removes a record by ID. The DELETE /api/defects/<id> route is restricted to admin users only. See delete_data.py.")

body("UPDATE modifies existing records. PUT /api/defects/<id> updates the root cause, corrective action, and status of a defect. See update_data.py.")

body("JOIN combines the users and defects tables on the logged_by column. INNER JOIN returns defects with a matching user. LEFT JOIN returns all users including those with no defects. See join_data.py.")

# ── Evidence ───────────────────────────────────────────────────────────────────
heading("Attached Evidence")

simple_table(
    ["File", "Evidence"],
    [
        ["database.py",        "Schema (CREATE TABLE), init_db(), get_db()"],
        ["app.py",             "All five SQL operations in live API routes"],
        ["insert_user.py",     "INSERT — add a new user"],
        ["retrieve_data.py",   "SELECT — retrieve users and defects"],
        ["delete_data.py",     "DELETE — remove a record by ID"],
        ["update_data.py",     "UPDATE — modify fields on a record"],
        ["join_data.py",       "JOIN — combine users and defects tables"],
        ["barron_diagrams.pdf","ERD — tables, columns, keys, relationship"],
        ["tests/test_app.py",  "20 automated tests covering all CRUD operations"],
    ]
)

# ── Save ───────────────────────────────────────────────────────────────────────
os.makedirs(os.path.dirname(OUT), exist_ok=True)
doc.save(OUT)
print(f"[OK] Saved to: {OUT}")
