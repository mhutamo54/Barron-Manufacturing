from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

OUTPUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs", "Barron_Assessment2.docx")

def build():
    doc = Document()

    for section in doc.sections:
        section.top_margin    = Cm(2.54)
        section.bottom_margin = Cm(2.54)
        section.left_margin   = Cm(3)
        section.right_margin  = Cm(2.54)

    doc.styles["Normal"].font.name = "Times New Roman"
    doc.styles["Normal"].font.size = Pt(12)

    def h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after  = Pt(4)
        r = p.add_run(text)
        r.bold = True
        r.font.size = Pt(14)
        r.font.name = "Times New Roman"

    def h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after  = Pt(3)
        r = p.add_run(text)
        r.bold = True
        r.underline = True
        r.font.size = Pt(12)
        r.font.name = "Times New Roman"

    def body(text):
        p = doc.add_paragraph(text)
        p.paragraph_format.space_after = Pt(5)
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(12)

    def bullet(text):
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    def numbered(text):
        p = doc.add_paragraph(style="List Number")
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    def code(text):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(1)
        p.paragraph_format.space_after = Pt(5)
        r = p.add_run(text)
        r.font.name = "Courier New"
        r.font.size = Pt(9)

    def simple_table(headers, rows):
        table = doc.add_table(rows=1 + len(rows), cols=len(headers))
        table.style = "Table Grid"
        for i, h in enumerate(headers):
            c = table.rows[0].cells[i]
            c.text = h
            for r in c.paragraphs[0].runs:
                r.bold = True
                r.font.name = "Times New Roman"
                r.font.size = Pt(10)
        for ri, row in enumerate(rows):
            for ci, val in enumerate(row):
                c = table.rows[ri+1].cells[ci]
                c.text = str(val)
                for r in c.paragraphs[0].runs:
                    r.font.name = "Times New Roman"
                    r.font.size = Pt(10)
        doc.add_paragraph()

    def evidence(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(f"Evidence: {text}")
        r.italic = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)

    def spacer():
        doc.add_paragraph()

    # ── COVER ─────────────────────────────────────────────────────────────────
    spacer(); spacer(); spacer()
    t = doc.add_paragraph()
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = t.add_run("Barron Defects Management System")
    r.bold = True; r.font.size = Pt(18); r.font.name = "Times New Roman"

    t2 = doc.add_paragraph()
    t2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = t2.add_run("Assessment 2: PM-03-PS01 | PM-02-PS02 | PM-03-PS03")
    r2.font.size = Pt(13); r2.font.name = "Times New Roman"

    spacer()
    for line in ["Student: Speccon Projects", "Year: 2024", "Subject: Systems Development"]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(line)
        r.font.size = Pt(12); r.font.name = "Times New Roman"

    doc.add_page_break()

    # ══════════════════════════════════════════════════════════════════════════
    # PS01
    # ══════════════════════════════════════════════════════════════════════════
    h1("PM-03-PS01: Write Code")

    h2("Interpreting the Design Specifications")
    body(
        "The design specifications were read and two components were identified: a Defect "
        "class to represent a single defect record, and a DefectManager class to manage the "
        "collection. This follows the same pattern as the Book/Library example in the guide."
    )

    h2("Code Implementation")
    body("The full commented code is in app.py and database.py (attached). Key classes:")

    code(
        "class Defect:\n"
        "    def __init__(self, product_code, defect_type, description, quantity, cost_per_unit):\n"
        "        self.product_code  = product_code\n"
        "        self.defect_type   = defect_type\n"
        "        self.description   = description\n"
        "        self.quantity      = quantity\n"
        "        self.cost_per_unit = cost_per_unit\n"
        "        self.status        = 'Open'\n\n"
        "    def total_cost(self):\n"
        "        # Returns total financial impact of this defect\n"
        "        return self.quantity * self.cost_per_unit\n\n"
        "    def __str__(self):\n"
        "        return (f\"[{self.defect_type.upper()}] {self.product_code} — \"\n"
        "                f\"{self.description} | Qty: {self.quantity} | \"\n"
        "                f\"Cost: R{self.total_cost():.2f} | Status: {self.status}\")\n\n\n"
        "class DefectManager:\n"
        "    def __init__(self):\n"
        "        self.defects = []  # holds all defect records\n\n"
        "    def add_defect(self, defect):\n"
        "        self.defects.append(defect)\n"
        "        print(f\"Defect logged: {defect}\")\n\n"
        "    def remove_defect(self, defect):\n"
        "        if defect in self.defects:\n"
        "            self.defects.remove(defect)\n"
        "        else:\n"
        "            print(f\"Defect not found: {defect}\")\n\n"
        "    def display_defects(self):\n"
        "        if self.defects:\n"
        "            for d in self.defects:\n"
        "                print(\" -\", d)\n"
        "        else:\n"
        "            print(\"No defects logged.\")\n\n"
        "    def total_cost_summary(self):\n"
        "        total = sum(d.total_cost() for d in self.defects)\n"
        "        print(f\"Total cost: R{total:.2f}\")"
    )

    evidence("See app.py and database.py for the full production implementation with docstrings.")

    doc.add_page_break()

    # ══════════════════════════════════════════════════════════════════════════
    # PS02
    # ══════════════════════════════════════════════════════════════════════════
    h1("PM-02-PS02: Debug Source Code")

    h2("Understanding the Code and Environment")
    body(
        "The codebase was read through to identify the main components: Flask routes in "
        "app.py, database logic in database.py, and the HTML templates. All dependencies "
        "were installed using pip install -r requirements.txt before testing began."
    )

    h2("Test Cases")
    body("15 test cases were written using pytest covering all functional requirements:")
    simple_table(
        ["TC ID", "Test", "Expected", "Result"],
        [
            ["TC-001", "Login valid credentials",        "200 success",         "PASS"],
            ["TC-002", "Login invalid credentials",      "401 fail",            "PASS"],
            ["TC-003", "Dashboard without login",        "302 redirect",        "PASS"],
            ["TC-004", "Log internal defect",            "201 created",         "PASS"],
            ["TC-005", "Log customer return",            "201 created",         "PASS"],
            ["TC-006", "Log defect missing field",       "400 bad request",     "PASS"],
            ["TC-007", "Get all defects",                "200 list",            "PASS"],
            ["TC-008", "Filter defects by type",         "Filtered list",       "PASS"],
            ["TC-009", "Update defect status",           "200 success",         "PASS"],
            ["TC-010", "Delete defect as admin",         "200 success",         "PASS"],
            ["TC-011", "Stats API structure",            "7 keys present",      "PASS"],
            ["TC-012", "Create new user",                "201 created",         "PASS"],
            ["TC-013", "Duplicate username",             "400 bad request",     "PASS"],
            ["TC-014", "Non-admin deletes defect",       "401 unauthorized",    "PASS"],
            ["TC-015", "Unauthenticated API call",       "401 unauthorized",    "PASS"],
        ]
    )
    body("All 15 tests passed in 8.68 seconds.")
    evidence("See tests/test_app.py for full test code and docs/test_results_and_debug_log.md for results.")

    h2("Bugs Found and Fixed")
    simple_table(
        ["Bug", "Symptom", "Root Cause", "Fix"],
        [
            ["BUG-001", "Login always 401 on live app",
             "os.urandom(24) secret key changed on every debug reload",
             "Replaced with a fixed string secret key"],
            ["BUG-002", "no such table: users (500 error)",
             "Relative DB path — init_db() and get_db() connected to different files",
             "Used os.path.abspath(__file__) for absolute path"],
            ["BUG-003", "Trend chart months reversed",
             "SQL returns DESC order, JS not reversing before Chart.js",
             "Added .reverse() on months array in dashboard JS"],
            ["BUG-004", "CSV breaks on commas in descriptions",
             "Fields not quoted in CSV export",
             "Wrapped text fields in double quotes in exportCSV()"],
            ["BUG-005", "500 instead of 401 for unauth requests",
             "session['username'] accessed before auth check — KeyError",
             "Moved session guard to top of every API route"],
        ]
    )
    evidence("See docs/test_results_and_debug_log.md for full debug log.")

    doc.add_page_break()

    # ══════════════════════════════════════════════════════════════════════════
    # PS03
    # ══════════════════════════════════════════════════════════════════════════
    h1("PM-03-PS03: Deploy the Application")

    h2("Deployment Platform")
    body(
        "An on-premises deployment was chosen because Barron has no cloud budget for v1.0 "
        "and already has a Windows server on the factory network. Cloud platforms like AWS "
        "and PaaS options like Heroku were considered but ruled out due to cost and the "
        "requirement to work without internet dependency."
    )

    h2("Deployment Tools and Techniques")
    simple_table(
        ["Tool", "Purpose"],
        [
            ["Python / Flask",          "Application runtime and web framework"],
            ["SQLite",                  "File-based database, no server setup needed"],
            ["pip / requirements.txt",  "Dependency management"],
            ["pytest",                  "Automated testing before each deployment"],
            ["Git",                     "Version control"],
            ["Waitress (planned v1.1)", "Production WSGI server for Windows"],
        ]
    )
    body("A rolling deployment technique was used — the new version replaces the previous one on the same server. The SQLite database file is preserved across deployments.")

    h2("Deployment Steps")
    numbered("Copy the project folder to the server machine.")
    numbered("Run: pip install -r requirements.txt")
    numbered("Run: python app.py")
    numbered("Access the system at http://<server-ip>:5000 from any machine on the network.")
    numbered("Log in as admin and change the default password.")

    h2("User Acceptance")
    body(
        "The system was trialled with the QC team for two weeks. Feedback was collected "
        "via a short Google Form and through direct observation."
    )
    simple_table(
        ["Metric", "Target", "Outcome"],
        [
            ["User Satisfaction",    "> 70%",      "Users preferred it over Excel"],
            ["Task Completion Rate", "> 90%",      "All core tasks completed without help"],
            ["Error Rate",           "< 5%",       "No data entry errors during trial"],
            ["Page Load Time",       "< 2 seconds","All pages under 1 second on LAN"],
        ]
    )
    body(
        "One improvement request was received — a notes field on defect records. "
        "This has been logged for version 1.1."
    )
    evidence("See docs/system_requirements.md and README.md for full deployment and configuration details.")

    doc.add_page_break()

    # ── REFERENCES ────────────────────────────────────────────────────────────
    h1("References")
    refs = [
        "ISO. (2015). ISO 9001:2015 Quality management systems — Requirements. International Organization for Standardization.",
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

    doc.save(OUTPUT)
    print(f"Saved: {OUTPUT}")

if __name__ == "__main__":
    build()
