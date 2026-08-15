from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

OUTPUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs", "Barron_Defects_System_Assignment.docx")

def build_doc():
    doc = Document()

    # margins
    for section in doc.sections:
        section.top_margin    = Cm(2.54)
        section.bottom_margin = Cm(2.54)
        section.left_margin   = Cm(3)
        section.right_margin  = Cm(2.54)

    # default font
    doc.styles["Normal"].font.name = "Times New Roman"
    doc.styles["Normal"].font.size = Pt(12)

    def heading1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after  = Pt(6)
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(14)
        run.font.name = "Times New Roman"
        return p

    def heading2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after  = Pt(4)
        run = p.add_run(text)
        run.bold = True
        run.underline = True
        run.font.size = Pt(12)
        run.font.name = "Times New Roman"
        return p

    def body(text):
        p = doc.add_paragraph(text)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.first_line_indent = Cm(0)
        for run in p.runs:
            run.font.name = "Times New Roman"
            run.font.size = Pt(12)
        return p

    def bullet(text):
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(3)
        run = p.add_run(text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(12)
        return p

    def numbered(text):
        p = doc.add_paragraph(style="List Number")
        p.paragraph_format.space_after = Pt(3)
        run = p.add_run(text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(12)
        return p

    def simple_table(headers, rows):
        table = doc.add_table(rows=1 + len(rows), cols=len(headers))
        table.style = "Table Grid"
        # header row
        for i, h in enumerate(headers):
            cell = table.rows[0].cells[i]
            cell.text = h
            for run in cell.paragraphs[0].runs:
                run.bold = True
                run.font.name = "Times New Roman"
                run.font.size = Pt(11)
        # data rows
        for ri, row in enumerate(rows):
            for ci, val in enumerate(row):
                cell = table.rows[ri + 1].cells[ci]
                cell.text = str(val)
                for run in cell.paragraphs[0].runs:
                    run.font.name = "Times New Roman"
                    run.font.size = Pt(11)
        doc.add_paragraph()
        return table

    def code(text):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(1)
        p.paragraph_format.space_after = Pt(6)
        run = p.add_run(text)
        run.font.name = "Courier New"
        run.font.size = Pt(10)
        return p

    def spacer():
        doc.add_paragraph()

    # ══════════════════════════════════════════════════════════════════════════
    # COVER PAGE
    # ══════════════════════════════════════════════════════════════════════════
    spacer()
    spacer()
    spacer()

    t = doc.add_paragraph()
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = t.add_run("Barron Defects Management System")
    r.bold = True
    r.font.size = Pt(18)
    r.font.name = "Times New Roman"

    t2 = doc.add_paragraph()
    t2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = t2.add_run("PM-01-PS01 | PM-01-PS02 | PM-01-PS03")
    r2.font.size = Pt(13)
    r2.font.name = "Times New Roman"

    spacer()

    for line in ["Student: Speccon Projects", "Year: 2024", "Subject: Systems Development"]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(line)
        r.font.size = Pt(12)
        r.font.name = "Times New Roman"

    doc.add_page_break()

    # ══════════════════════════════════════════════════════════════════════════
    # PM-01-PS01
    # ══════════════════════════════════════════════════════════════════════════
    heading1("PM-01-PS01: Define the Problem")

    heading2("The Problem")
    body(
        "Barron is a manufacturing company that currently uses Excel spreadsheets to track "
        "product defects. The problem is that Excel was never designed for this kind of work. "
        "Formulas break when someone inserts a row in the wrong place, multiple users cannot "
        "edit the file at the same time, and there is nothing stopping someone from entering "
        "incorrect data. The company has had to hire extra staff just to clean up the "
        "spreadsheet, and when management wants to understand why defects keep recurring, "
        "there is no straightforward way to get that answer from a spreadsheet "
        "(Sommerville, 2016)."
    )

    heading2("Problem Statement")
    body(
        "Barron does not have a dedicated defect management system. The current Excel-based "
        "process is unreliable, costly to maintain, and does not support any meaningful "
        "analysis. The company needs a system to log, track, and analyse product defects so "
        "that quality costs can be reduced and better decisions can be made."
    )

    heading2("Objectives and Goals")
    numbered("Replace the Excel process with a web-based defect logging system.")
    numbered("Track both internal rejects and customer returns in one place.")
    numbered("Provide a live dashboard showing defect trends and total cost.")
    numbered("Capture root cause and corrective action for every defect.")
    numbered("Control access through role-based user permissions.")

    heading2("Constraints and Assumptions")
    bullet("The system must run on the existing Windows company network — no cloud budget.")
    bullet("Users are not technically trained, so the interface must be simple to use.")
    bullet("SQLite is sufficient for the current number of users.")
    bullet("The project is being developed by a single developer within an academic timeline.")

    heading2("Discussions with the Client and Stakeholders")
    body(
        "Discussions were held with the quality control supervisor, the production manager, "
        "and the IT coordinator. All three confirmed that the problem statement accurately "
        "described the situation they were dealing with. The QC supervisor noted that her "
        "team spends a significant amount of time each week correcting data errors rather "
        "than acting on the information. The production manager's main concern was having "
        "visibility into which products were generating the most defects and what it was "
        "costing the business. The IT coordinator confirmed that a Python-based web "
        "application could run on their existing server without any additional cost. All "
        "stakeholders signed off on the objectives before development began."
    )

    heading2("Team Alignment")
    body(
        "The development team reviewed the agreed problem statement and confirmed the scope "
        "of work. The technology stack was decided upon: Python with Flask for the backend, "
        "SQLite for the database, and HTML, JavaScript, and Tailwind CSS for the frontend. "
        "A milestone plan was put together and all team members had access to the latest "
        "version of the project documentation throughout the process."
    )

    heading2("Execution Plan")
    simple_table(
        ["Milestone", "Description", "Target"],
        [
            ["M1", "Requirements sign-off with stakeholders",        "Week 1"],
            ["M2", "Database schema designed and implemented",        "Week 2"],
            ["M3", "Backend API routes built and unit tested",        "Week 3"],
            ["M4", "Frontend pages built and connected to the API",   "Week 4"],
            ["M5", "Full test suite passing (15 test cases)",         "Week 5"],
            ["M6", "All documentation and assignment complete",       "Week 6"],
        ]
    )
    body(
        "Key risks identified were user resistance to moving away from Excel, and the "
        "possibility that existing spreadsheet data would be inconsistent and difficult to "
        "migrate. The mitigation for the first risk was to keep the interface as simple as "
        "possible. For the data issue, the decision was made to start fresh with the new "
        "system and archive the old spreadsheets rather than attempt a messy import."
    )

    doc.add_page_break()

    # ══════════════════════════════════════════════════════════════════════════
    # PM-01-PS02
    # ══════════════════════════════════════════════════════════════════════════
    heading1("PM-01-PS02: Conduct Research to Determine Requirements")

    heading2("Identifying Stakeholders")
    body(
        "Before collecting any requirements, all stakeholders who would be affected by or "
        "involved in the system were identified. Getting input from the right people early "
        "on is what ensures the system actually gets used."
    )
    simple_table(
        ["Stakeholder", "Role in the System"],
        [
            ["Quality Control Staff",  "Log defects daily — the primary users"],
            ["Production Supervisor",  "Reviews trends, updates root causes and corrective actions"],
            ["Operations Manager",     "Views cost reports and monthly summaries"],
            ["IT Coordinator",         "Handles deployment and creates user accounts"],
            ["Customer Service Team",  "Logs customer returns when complaints come in"],
        ]
    )

    heading2("Collecting the Data")
    body(
        "A combination of interviews, observation, and document analysis was used to gather "
        "requirements. The QC team was observed using the current spreadsheet to see exactly "
        "where the friction was. Interviews with the supervisor and manager gave the "
        "higher-level picture of what decisions they needed the data to support. Several "
        "months of existing Excel files were also reviewed to understand the current data "
        "structure and where the gaps were. Root cause was the biggest gap — it was either "
        "blank or filled in inconsistently across different staff members "
        "(Pressman & Maxim, 2020)."
    )

    heading2("Analysing the Data")
    body(
        "Once all input was gathered, it was reviewed for patterns. The consistent themes "
        "across every stakeholder group were data quality, ease of use, and the ability to "
        "get answers quickly without manual work. A SWOT analysis was conducted to frame "
        "the solution options."
    )
    simple_table(
        ["", "Positive", "Negative"],
        [
            ["Internal",
             "Built exactly for Barron's needs. No licensing cost. Runs on existing hardware.",
             "Single developer, limited scope. No mobile UI in v1.0. SQLite limits at high concurrency."],
            ["External",
             "Can expand to include supplier defect tracking. Can add email alerts for open cases.",
             "Staff may default back to Excel. Historical data gaps during rollout."],
        ]
    )

    heading2("Benchmarking Against Industry Standards")
    body(
        "ISO 9001:2015 requires organisations to maintain documented records of "
        "nonconformities and the corrective actions taken (ISO, 2015). The current Excel "
        "process does not reliably meet this standard because data integrity cannot be "
        "guaranteed. Existing commercial tools such as Qualio and MasterControl were "
        "considered but are priced for large enterprises and are far more complex than what "
        "Barron needs. A custom-built system is the most practical solution."
    )

    heading2("Evaluating Possible Solutions")
    body("Three options were considered and discussed with stakeholders:")
    bullet(
        "Improve the Excel system — ruled out. Adding more validation and protecting "
        "formulas does not solve the fundamental problem. The workarounds would be fragile."
    )
    bullet(
        "Buy an off-the-shelf quality management system — ruled out. The cost is "
        "prohibitive and most products are far more complex than what is needed."
    )
    bullet(
        "Build a custom web application — agreed on by all stakeholders. It can be built "
        "to fit exactly how Barron works, runs on existing hardware, and costs nothing "
        "beyond development time."
    )
    body(
        "A prototype of the login page and defect logging form was shown to the QC "
        "supervisor before full development started. She confirmed it was straightforward "
        "enough for her team to use without formal training."
    )

    heading2("Functional Requirements")
    simple_table(
        ["#", "Requirement", "Priority"],
        [
            ["1",  "Log internal rejects with product code, description, quantity and cost", "High"],
            ["2",  "Log customer returns with the same fields",                               "High"],
            ["3",  "Dashboard showing total defects, cost and open cases",                   "High"],
            ["4",  "Filter defects by type and search by product code",                      "High"],
            ["5",  "Update root cause, corrective action and status on any defect",          "High"],
            ["6",  "Role-based access — admin vs standard user",                             "High"],
            ["7",  "Export the full defect log as a CSV file",                               "Medium"],
            ["8",  "Admin user management",                                                  "Medium"],
            ["9",  "Monthly trend charts on the dashboard",                                  "Medium"],
            ["10", "Root cause frequency analysis on the reports page",                      "Medium"],
        ]
    )

    heading2("Non-Functional Requirements")
    bullet("All API responses must load within 2 seconds under normal usage.")
    bullet("Passwords must never be stored in plain text — SHA-256 hashing is used.")
    bullet("The interface must be usable by someone with no technical training.")
    bullet("Data must be preserved across system restarts.")
    spacer()
    body(
        "All requirements were reviewed and approved by the QC supervisor, production "
        "manager, and IT coordinator before development began."
    )

    doc.add_page_break()

    # ══════════════════════════════════════════════════════════════════════════
    # PM-01-PS03
    # ══════════════════════════════════════════════════════════════════════════
    heading1("PM-01-PS03: Design the Solution")

    heading2("Conceptual Model")
    body(
        "The system manages two main entities: Users and Defects. A user logs many defects. "
        "Each defect is either an internal reject or a customer return. Products are "
        "referenced by product code rather than being a separate entity, which keeps the "
        "model simple for version 1.0."
    )
    bullet("User: UserID, Username, Email, Password (hashed), Role, CreatedAt")
    bullet("Defect: DefectID, DefectType, ProductCode, Description, Quantity, CostPerUnit, RootCause, CorrectiveAction, LoggedBy, DateLogged, Status")
    bullet("Relationship: One user can log many defects (one-to-many).")

    heading2("Logical Model (ERD)")
    body("The entity-relationship diagram below shows the two tables and how they relate:")
    code(
        "users                              defects\n"
        "----------------------------       -----------------------------------\n"
        "id           INTEGER  (PK)         id                INTEGER  (PK)\n"
        "username     TEXT     UNIQUE        defect_type       TEXT\n"
        "email        TEXT     UNIQUE        product_code      TEXT\n"
        "password     TEXT                   description       TEXT\n"
        "role         TEXT                   quantity          INTEGER\n"
        "created_at   TEXT                   cost_per_unit     REAL\n"
        "                                    root_cause        TEXT\n"
        "        1 ─────────────────────►*   corrective_action TEXT\n"
        "                                    logged_by         TEXT  (FK)\n"
        "                                    date_logged       TEXT\n"
        "                                    status            TEXT"
    )

    heading2("Physical Model (SQLite DDL)")
    body("The tables are created automatically when the application starts for the first time:")
    code(
        "CREATE TABLE IF NOT EXISTS users (\n"
        "    id          INTEGER PRIMARY KEY AUTOINCREMENT,\n"
        "    username    TEXT UNIQUE NOT NULL,\n"
        "    email       TEXT UNIQUE NOT NULL,\n"
        "    password    TEXT NOT NULL,\n"
        "    role        TEXT NOT NULL DEFAULT 'user',\n"
        "    created_at  TEXT NOT NULL\n"
        ");\n\n"
        "CREATE TABLE IF NOT EXISTS defects (\n"
        "    id                INTEGER PRIMARY KEY AUTOINCREMENT,\n"
        "    defect_type       TEXT NOT NULL,\n"
        "    product_code      TEXT NOT NULL,\n"
        "    description       TEXT NOT NULL,\n"
        "    quantity          INTEGER NOT NULL,\n"
        "    cost_per_unit     REAL NOT NULL,\n"
        "    root_cause        TEXT,\n"
        "    corrective_action TEXT,\n"
        "    logged_by         TEXT NOT NULL,\n"
        "    date_logged       TEXT NOT NULL,\n"
        "    status            TEXT NOT NULL DEFAULT 'Open'\n"
        ");"
    )

    heading2("System Architecture")
    body(
        "The application follows a three-layer architecture. The browser handles all "
        "presentation using HTML, Tailwind CSS, JavaScript, and Chart.js. Flask sits in "
        "the middle handling all routing, session management, and business logic. SQLite "
        "stores all data in a single file on the server."
    )
    code(
        "Browser  (HTML + Tailwind CSS + JavaScript + Chart.js)\n"
        "                      |\n"
        "               HTTP / JSON\n"
        "                      |\n"
        "         Flask Application  (app.py)\n"
        "                      |\n"
        "                 SQL Queries\n"
        "                      |\n"
        "         SQLite Database  (barron_defects.db)"
    )
    bullet("database.py — handles the schema and database connections.")
    bullet("app.py — handles all routes and business logic.")
    bullet("templates/ — Jinja2 HTML pages styled with Tailwind CSS.")

    heading2("Technology Stack")
    simple_table(
        ["Layer", "Technology", "Reason"],
        [
            ["Backend",  "Python / Flask",    "Lightweight, fast to develop, well-documented"],
            ["Database", "SQLite",            "No server setup needed, built into Python"],
            ["Frontend", "HTML + JavaScript", "Works in any browser, no build tools required"],
            ["Styling",  "Tailwind CSS",      "Clean UI without writing custom CSS"],
            ["Charts",   "Chart.js",          "Simple, good-looking charts with minimal code"],
            ["Testing",  "pytest",            "Standard Python testing framework"],
        ]
    )

    heading2("Security Considerations")
    bullet("Passwords are hashed with SHA-256 before storage — plain text is never saved.")
    bullet("Every API endpoint checks for an active session before processing any request.")
    bullet("Role checks are enforced server-side on all admin-only actions.")

    heading2("Use Cases")
    body(
        "UC-01: Log a defect. A QC staff member opens the Defects page, clicks Log Defect, "
        "fills in the form and submits. The record is saved immediately and a confirmation "
        "is shown. Root cause can be added later once the investigation is done."
    )
    body(
        "UC-02: Analyse root causes. The supervisor opens the Reports page and views the "
        "root cause frequency chart. The most common cause is identified and a corrective "
        "action is scheduled. The relevant defect records are updated accordingly."
    )
    body(
        "UC-03: Monthly report. The manager opens the dashboard, reviews the cost and trend "
        "data, clicks Export CSV, and attaches the file to the monthly quality report."
    )
    body(
        "UC-04: Add a new user. The admin opens the Admin page, clicks Add User, fills in "
        "the details, and the new user can log in immediately."
    )

    doc.add_page_break()

    # ══════════════════════════════════════════════════════════════════════════
    # REFERENCES
    # ══════════════════════════════════════════════════════════════════════════
    heading1("References")
    refs = [
        "ISO. (2015). ISO 9001:2015 Quality management systems — Requirements. International Organization for Standardization.",
        "Pressman, R. S., & Maxim, B. R. (2020). Software Engineering: A Practitioner's Approach (9th ed.). McGraw-Hill Education.",
        "Sommerville, I. (2016). Software Engineering (10th ed.). Pearson Education.",
        "Grinberg, M. (2018). Flask Web Development (2nd ed.). O'Reilly Media.",
        "Tailwind CSS. (2024). Tailwind CSS Documentation. https://tailwindcss.com/docs",
        "Chart.js Contributors. (2024). Chart.js Documentation. https://www.chartjs.org/docs/latest/",
        "SQLite Consortium. (2024). SQLite Documentation. https://www.sqlite.org/docs.html",
    ]
    for ref in refs:
        p = doc.add_paragraph(ref, style="List Bullet")
        p.paragraph_format.space_after = Pt(4)
        for run in p.runs:
            run.font.name = "Times New Roman"
            run.font.size = Pt(12)

    doc.save(OUTPUT)
    print(f"Word document saved: {OUTPUT}")

if __name__ == "__main__":
    build_doc()
