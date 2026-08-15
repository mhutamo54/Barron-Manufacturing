"""
Generates docs/Barron_Practical_PM01.docx
MODULE: PM-01 — Define, Research, and Design
PS01 | PS02 | PS03
Short. Prose only. No code. References attached files.
"""
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs", "Barron_Practical_PM01.docx")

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
    "MODULE: PM-01 — Define, Research, and Design\n"
    "Practical Assessment | Barron Defects Management System"
)
r.bold = True
r.font.size = Pt(12)
r.font.name = "Times New Roman"

doc.add_paragraph()

# ── PS01 ───────────────────────────────────────────────────────────────────────
heading("PM-01-PS01: Define the Problem")

body(
    "Barron was tracking product defects in Excel. The spreadsheet broke regularly, "
    "multiple users couldn't edit at the same time, and there was nothing stopping "
    "someone from entering wrong data. Management had no reliable way to understand "
    "why defects kept happening."
)

body(
    "Discussions were held with the QC supervisor, production manager, and IT coordinator "
    "to confirm the problem. All three agreed the Excel process wasn't working and signed "
    "off on the objectives before any development started."
)

body(
    "The agreed objectives were: replace Excel with a web-based system, track internal "
    "rejects and customer returns in one place, show live cost and trend data, capture "
    "root cause and corrective action, and control access by user role."
)

body(
    "Constraints were that the system had to run on the existing Windows network with no "
    "cloud budget, be simple enough to use without training, and be built by one developer "
    "within an academic timeline. The full problem statement and milestone plan are in "
    "docs/assignment_writeup.md."
)

simple_table(
    ["Milestone", "Description", "Target"],
    [
        ["M1", "Requirements sign-off",               "Week 1"],
        ["M2", "Database design",                     "Week 2"],
        ["M3", "Backend API development and testing", "Week 3"],
        ["M4", "Frontend development",                "Week 4"],
        ["M5", "Full test suite passing",             "Week 5"],
        ["M6", "Documentation complete",              "Week 6"],
    ]
)

# ── PS02 ───────────────────────────────────────────────────────────────────────
heading("PM-01-PS02: Conduct Research to Determine Requirements")

body(
    "The QC team was observed using the current spreadsheet and several months of Excel "
    "files were reviewed. The same issues came up every time — broken formulas, no "
    "validation, and root cause fields left blank. ISO 9001:2015 requires documented "
    "records of nonconformities, which the Excel process didn't reliably provide (ISO, 2015)."
)

body(
    "Commercial tools like Qualio and MasterControl were looked at but ruled out — too "
    "expensive and far more than Barron needs. Improving Excel was also ruled out because "
    "it doesn't fix the core problem. A custom web app was the agreed solution."
)

body("A SWOT analysis was done to weigh up the approach before committing to it.")

simple_table(
    ["Strengths", "Weaknesses", "Opportunities", "Threats"],
    [
        [
            "Built for Barron's exact needs; no licensing cost",
            "Single developer; no mobile UI in v1.0",
            "Supplier tracking and email alerts in future",
            "Staff defaulting back to Excel",
        ]
    ]
)

body(
    "Ten functional and five non-functional requirements were gathered, prioritised, and "
    "approved by all stakeholders before development began. The full requirements "
    "specification is in docs/system_requirements.md."
)

# ── PS03 ───────────────────────────────────────────────────────────────────────
heading("PM-01-PS03: Design the Solution")

body(
    "The system has two entities: users and defects. One user can log many defects. "
    "Each defect belongs to one user. Products are referenced by product code — no "
    "separate table needed for v1.0. The ERD is in barron_diagrams.pdf."
)

body(
    "The physical model uses SQLite. Both tables are created automatically by init_db() "
    "in database.py on first run. The full schema is in database.py."
)

body(
    "The architecture is three layers — browser, Flask app, and SQLite database. "
    "The browser handles the UI using Tailwind CSS and Chart.js. app.py handles all "
    "routes and business logic. database.py manages the connection and schema."
)

body(
    "Passwords are hashed with SHA-256 before storage. Every API route checks for an "
    "active session. Admin-only actions are enforced server-side. All queries use "
    "parameterised statements. Security is implemented in app.py and database.py."
)

heading("Attached Evidence")

simple_table(
    ["File", "Evidence"],
    [
        ["docs/assignment_writeup.md",  "Problem statement, objectives, constraints, milestone plan"],
        ["docs/system_requirements.md", "Full SRS — requirements, use cases, stakeholder sign-off"],
        ["database.py",                 "Physical model — schema, init_db(), get_db()"],
        ["app.py",                      "All routes, business logic, security checks"],
        ["barron_diagrams.pdf",         "ERD — entities, relationships, keys"],
        ["tests/test_app.py",           "20 automated tests covering all functional requirements"],
    ]
)

# ── References ─────────────────────────────────────────────────────────────────
heading("References")

refs = [
    "ISO. (2015). ISO 9001:2015 Quality management systems — Requirements. International Organization for Standardization.",
    "Pressman, R. S., & Maxim, B. R. (2020). Software Engineering: A Practitioner's Approach (9th ed.). McGraw-Hill Education.",
    "Sommerville, I. (2016). Software Engineering (10th ed.). Pearson Education.",
    "Grinberg, M. (2018). Flask Web Development (2nd ed.). O'Reilly Media.",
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
