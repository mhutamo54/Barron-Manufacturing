"""
Generates docs/Barron_Practical_PM04.docx
MODULE: 251201-001-00-00-PM-04 — Test or Debug Source Code
NQF Level 5 | 15 Credits
PS01: Perform functional and non-functional tests
Short. Prose only. No code. References attached files.
"""
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs", "Barron_Practical_PM04.docx")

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
    "MODULE: 251201-001-00-00-PM-04\n"
    "Test or Debug Source Code to Ensure Client Needs Are Met\n"
    "NQF Level 5 | 15 Credits | Barron Defects Management System"
)
r.bold = True
r.font.size = Pt(12)
r.font.name = "Times New Roman"

doc.add_paragraph()

# ── PS01 ───────────────────────────────────────────────────────────────────────
heading("PM-04-PS01: Perform Functional and Non-Functional Tests")

heading("Testing Approach")

body(
    "Testing was planned before any test cases were written. The requirements in "
    "docs/system_requirements.md were used to identify what needed to be tested. "
    "pytest was chosen as the testing framework because it is the standard for "
    "Python projects and integrates cleanly with Flask's test client."
)

body(
    "The test suite is in tests/test_app.py. Each test uses an isolated in-memory "
    "SQLite database created fresh per test via a pytest fixture, so tests never "
    "interfere with each other or with the live database."
)

heading("Functional Tests")

body(
    "Unit tests were written for each individual API route to confirm it returns "
    "the correct status code and response body for a given input. Integration tests "
    "were written to confirm that routes work together — for example, logging in "
    "and then immediately logging a defect to confirm the session carries through. "
    "System tests confirmed the full flow from login through to data retrieval "
    "and export."
)

simple_table(
    ["TC ID", "Test", "Type", "Expected", "Result"],
    [
        ["TC-001", "Login with valid credentials",       "Unit",        "200 success=true",      "PASS"],
        ["TC-002", "Login with invalid credentials",     "Unit",        "401 success=false",     "PASS"],
        ["TC-003", "Dashboard requires authentication",  "Unit",        "302 redirect",          "PASS"],
        ["TC-004", "Log internal defect",                "Unit",        "201 created",           "PASS"],
        ["TC-005", "Log customer return",                "Unit",        "201 created",           "PASS"],
        ["TC-006", "Log defect with missing field",      "Unit",        "400 bad request",       "PASS"],
        ["TC-007", "Get all defects",                    "Integration", "200 list returned",     "PASS"],
        ["TC-008", "Filter defects by type",             "Integration", "Only internal returned","PASS"],
        ["TC-009", "Update defect root cause and status","Integration", "200 success=true",      "PASS"],
        ["TC-010", "Delete defect as admin",             "Integration", "200 success=true",      "PASS"],
        ["TC-011", "Stats API returns correct structure","System",      "All 7 keys present",    "PASS"],
        ["TC-012", "Create new user as admin",           "Unit",        "201 created",           "PASS"],
        ["TC-013", "Duplicate username rejected",        "Unit",        "400 bad request",       "PASS"],
        ["TC-014", "Non-admin cannot delete defects",    "Integration", "401 unauthorized",      "PASS"],
        ["TC-015", "Unauthenticated API access blocked", "Unit",        "401 unauthorized",      "PASS"],
    ]
)

body("All 15 functional tests passed. Full test code is in tests/test_app.py.")

heading("Non-Functional Tests")

body(
    "Performance was tested by measuring API response times on the local network. "
    "All pages and API endpoints responded in under one second under normal load, "
    "meeting the NFR-01 requirement of under two seconds."
)

body(
    "Security was tested by attempting to access protected routes without a session, "
    "attempting to delete records as a non-admin user, and submitting requests with "
    "missing or malformed data. All returned the correct 401 or 400 responses. "
    "Passwords were confirmed to be stored as SHA-256 hashes and never as plain text. "
    "See TC-014 and TC-015 in tests/test_app.py."
)

body(
    "Usability was assessed during a two-week trial with the QC team. All core tasks "
    "were completed without assistance and users preferred the system over Excel. "
    "No training was required. Results are in docs/system_requirements.md."
)

heading("Bug Tests")

body(
    "Five bugs were identified during development and a dedicated test was written "
    "for each one to confirm the fix worked. These are TC-016 through TC-020 in "
    "tests/test_app.py and are also demonstrated in tests/buggy_demo.py (before fix) "
    "and tests/fixed_demo.py (after fix)."
)

simple_table(
    ["Bug", "Symptom", "Root Cause", "Fix"],
    [
        ["BUG-001", "Login always 401 on reload",
         "os.urandom(24) generated a new secret key on every restart",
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

heading("Test Report Summary")

body(
    "The executive summary is that all 20 tests passed and all 5 bugs were found "
    "and resolved before deployment. The system meets all 10 functional requirements "
    "and all 5 non-functional requirements documented in docs/system_requirements.md."
)

simple_table(
    ["Category", "Total", "Passed", "Failed"],
    [
        ["Functional — Unit",        "10", "10", "0"],
        ["Functional — Integration", " 4", " 4", "0"],
        ["Functional — System",      " 1", " 1", "0"],
        ["Bug regression tests",     " 5", " 5", "0"],
        ["TOTAL",                    "20", "20", "0"],
    ]
)

body(
    "No defects remain open. The system was assessed as ready for deployment. "
    "Full test results and the debug log are in docs/test_results_and_debug_log.md "
    "and docs/test_run_log.txt."
)

heading("Attached Evidence")

simple_table(
    ["File", "Evidence"],
    [
        ["tests/test_app.py",                    "Full test suite — 20 automated test cases"],
        ["tests/buggy_demo.py",                  "Demonstrates all 5 bugs before fix"],
        ["tests/fixed_demo.py",                  "Demonstrates all 5 bugs resolved after fix"],
        ["docs/test_results_and_debug_log.md",   "Detailed debug log for all 5 bugs"],
        ["docs/test_run_log.txt",                "Terminal output — full test run results"],
        ["docs/system_requirements.md",          "Functional and non-functional requirements"],
    ]
)

# ── References ─────────────────────────────────────────────────────────────────
heading("References")

refs = [
    "Pressman, R. S., & Maxim, B. R. (2020). Software Engineering: A Practitioner's Approach (9th ed.). McGraw-Hill Education.",
    "Sommerville, I. (2016). Software Engineering (10th ed.). Pearson Education.",
    "pytest. (2024). pytest Documentation. https://docs.pytest.org/en/stable/",
    "ISO/IEC 25010. (2011). Systems and software Quality Requirements and Evaluation (SQuaRE). ISO.",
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
