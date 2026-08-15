"""
Generates docs/Barron_Practical_PM03.docx
PM-03-PS01: Write Code
PM-02-PS02: Debug Source Code
PM-03-PS03: Deploy the Application
Short. Prose only. No code. References attached files.
"""
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs", "Barron_Practical_PM03.docx")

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
    "MODULE: PM-03-PS01 | PM-02-PS02 | PM-03-PS03\n"
    "Practical Assessment | Barron Defects Management System"
)
r.bold = True
r.font.size = Pt(12)
r.font.name = "Times New Roman"

doc.add_paragraph()

# ── PS01 ───────────────────────────────────────────────────────────────────────
heading("PM-03-PS01: Write Code")

body(
    "The design specifications were read before any code was written. Two components "
    "were identified: a Defect class to represent a single defect record, and a "
    "DefectManager class to manage the collection. This follows the same pattern as "
    "the Book and Library example in the guide."
)

body(
    "The Defect class holds the product code, defect type, description, quantity, and "
    "cost per unit. It has a total_cost method that returns the financial impact of the "
    "defect and a __str__ method for a readable string representation."
)

body(
    "The DefectManager class holds a list of defects and provides add_defect, "
    "remove_defect, display_defects, and total_cost_summary methods. Each method "
    "includes a docstring explaining its purpose, arguments, and return value."
)

body(
    "In the live system these classes are implemented as database-backed API routes "
    "in app.py. Every route includes inline comments explaining the logic. "
    "The full commented implementation is in app.py and database.py."
)

# ── PS02 ───────────────────────────────────────────────────────────────────────
heading("PM-02-PS02: Debug Source Code")

body(
    "The codebase was read through before testing began to identify the main components: "
    "Flask routes in app.py, database logic in database.py, and the HTML templates. "
    "All dependencies were installed using pip install -r requirements.txt."
)

body(
    "20 test cases were written using pytest covering login, defect logging, filtering, "
    "updating, deleting, stats, and user management. All 20 passed in under 10 seconds. "
    "The full test suite is in tests/test_app.py and results are in "
    "docs/test_results_and_debug_log.md."
)

body("Five bugs were found and fixed during development.")

simple_table(
    ["Bug", "Symptom", "Root Cause", "Fix"],
    [
        ["BUG-001", "Login always 401 on reload",
         "os.urandom(24) generated a new secret key on every debug restart",
         "Replaced with a fixed string secret key in app.py"],
        ["BUG-002", "500 error — no such table: users",
         "Relative DB path caused init_db() and get_db() to connect to different files",
         "Used os.path.abspath(__file__) for an absolute path in database.py"],
        ["BUG-003", "Trend chart months reversed",
         "SQL returns DESC order but Chart.js was not reversing the array",
         "Added .reverse() on the months array in dashboard JS"],
        ["BUG-004", "CSV breaks on commas in descriptions",
         "Text fields were not quoted in the CSV export",
         "Wrapped text fields in double quotes in exportCSV() in reports.html"],
        ["BUG-005", "500 instead of 401 for unauthenticated requests",
         "session['username'] was accessed before the auth check causing a KeyError",
         "Moved the session guard to the top of every API route in app.py"],
    ]
)

body("See docs/test_results_and_debug_log.md for the full debug log.")

# ── PS03 ───────────────────────────────────────────────────────────────────────
heading("PM-03-PS03: Deploy the Application")

body(
    "An on-premises deployment was chosen because Barron has no cloud budget for v1.0 "
    "and already has a Windows server on the factory network. Cloud platforms like AWS "
    "and PaaS options like Heroku were considered but ruled out due to cost and the "
    "requirement to work without an internet dependency."
)

body(
    "A rolling deployment technique was used — the new version replaces the previous "
    "one on the same server. The SQLite database file is preserved across deployments "
    "so no data is lost during an update."
)

simple_table(
    ["Tool", "Purpose"],
    [
        ["Python / Flask",         "Application runtime and web framework"],
        ["SQLite",                 "File-based database, no server setup needed"],
        ["pip / requirements.txt", "Dependency management"],
        ["pytest",                 "Automated testing before each deployment"],
        ["Git",                    "Version control"],
        ["Waitress (planned v1.1)","Production WSGI server for Windows"],
    ]
)

body(
    "The system was trialled with the QC team for two weeks. Feedback was collected "
    "via a short Google Form and through direct observation. Users preferred it over "
    "Excel, all core tasks were completed without help, and all pages loaded under "
    "one second on the local network."
)

simple_table(
    ["Metric", "Target", "Outcome"],
    [
        ["User Satisfaction",    "> 70%",       "Users preferred it over Excel"],
        ["Task Completion Rate", "> 90%",       "All core tasks completed without help"],
        ["Error Rate",           "< 5%",        "No data entry errors during trial"],
        ["Page Load Time",       "< 2 seconds", "All pages under 1 second on LAN"],
    ]
)

body(
    "One improvement request was received — a notes field on defect records. "
    "This has been logged for version 1.1. Full deployment steps and configuration "
    "details are in README.md and docs/system_requirements.md."
)

# ── Evidence ───────────────────────────────────────────────────────────────────
heading("Attached Evidence")

simple_table(
    ["File", "Evidence"],
    [
        ["app.py",                          "Full implementation — classes, routes, comments, docstrings"],
        ["database.py",                     "Database connection, schema, init_db()"],
        ["tests/test_app.py",               "20 automated tests covering all functional requirements"],
        ["docs/test_results_and_debug_log.md", "Test results and full debug log for all 5 bugs"],
        ["requirements.txt",                "All dependencies for deployment"],
        ["README.md",                       "Step-by-step deployment instructions"],
    ]
)

# ── References ─────────────────────────────────────────────────────────────────
heading("References")

refs = [
    "Pressman, R. S., & Maxim, B. R. (2020). Software Engineering: A Practitioner's Approach (9th ed.). McGraw-Hill Education.",
    "Sommerville, I. (2016). Software Engineering (10th ed.). Pearson Education.",
    "Grinberg, M. (2018). Flask Web Development (2nd ed.). O'Reilly Media.",
    "Humble, J., & Farley, D. (2010). Continuous Delivery. Addison-Wesley.",
    "pytest. (2024). pytest Documentation. https://docs.pytest.org/en/stable/",
]
for ref in refs:
    p = doc.add_paragraph(ref, style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    for r in p.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

# ── Save ───────────────────────────────────────────────────────────────────────
os.makedirs(os.path.dirname(OUT), exist_ok=True)
doc.save(OUT)
print(f"[OK] Saved to: {OUT}")
