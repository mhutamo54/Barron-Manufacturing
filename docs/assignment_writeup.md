# Barron Defects Management System
## PM-01-PS01 | PM-01-PS02 | PM-01-PS03

---

# PM-01-PS01: Define the Problem

## The Problem

Barron is a manufacturing company that uses Excel spreadsheets to track product defects.
The problem is that Excel was never built for this. Formulas break, multiple users can't
edit at the same time, and there's nothing stopping someone from entering wrong data.
The company has had to hire extra staff just to clean up the spreadsheet, and when
management wants to understand why defects keep happening, there's no easy way to get
that answer (Sommerville, 2016).

## Problem Statement

Barron has no dedicated defect management system. The Excel process is unreliable, costly,
and doesn't support any meaningful analysis. The company needs a system to log, track, and
analyse defects so they can reduce quality costs and make better decisions.

## Objectives

1. Replace Excel with a web-based defect logging system
2. Track both internal rejects and customer returns in one place
3. Show defect trends and total cost on a live dashboard
4. Capture root cause and corrective action per defect
5. Control access through user roles

## Constraints and Assumptions

- Must run on the existing Windows network — no cloud budget
- Users are not technically trained, so the interface must be simple
- SQLite is sufficient for current user volumes
- Single developer, academic project timeline

## Stakeholder Agreement

Discussions were held with the QC supervisor, production manager, and IT coordinator.
All three confirmed the problem statement was accurate and signed off on the objectives
before development started. The team reviewed the scope and agreed on the technology
stack and milestone plan.

## Execution Plan

| Milestone | Description                          | Target |
|-----------|--------------------------------------|--------|
| M1        | Requirements sign-off                | Week 1 |
| M2        | Database design                      | Week 2 |
| M3        | Backend API development and testing  | Week 3 |
| M4        | Frontend development                 | Week 4 |
| M5        | Full test suite passing              | Week 5 |
| M6        | Documentation complete               | Week 6 |

Key risks identified: user resistance to leaving Excel, and inconsistent historical data
making migration difficult. Mitigation was to keep the UI simple and start fresh rather
than attempt a messy import.

---

# PM-01-PS02: Conduct Research to Determine Requirements

## Stakeholders

| Stakeholder           | Role                                        |
|-----------------------|---------------------------------------------|
| QC Staff              | Log defects daily — primary users           |
| Production Supervisor | Reviews trends, updates root causes         |
| Operations Manager    | Views cost reports                          |
| IT Coordinator        | Manages deployment and user accounts        |
| Customer Service      | Logs customer returns                       |

## Research

I interviewed staff, observed the QC team using the current spreadsheet, and reviewed
several months of existing Excel files. The consistent issues were: broken formulas,
no data validation, no way to have multiple users editing at once, and root cause fields
left blank or filled in inconsistently.

ISO 9001:2015 requires organisations to maintain documented records of nonconformities
and corrective actions (ISO, 2015). The current Excel process doesn't reliably meet that
standard. Existing commercial tools like Qualio and MasterControl were considered but are
priced for large enterprises — a custom system is the right fit for Barron.

## SWOT Analysis

| Strengths                        | Weaknesses                           |
|----------------------------------|--------------------------------------|
| Built exactly for Barron's needs | Single developer, limited scope      |
| No licensing cost                | No mobile UI in v1.0                 |
| Runs on existing hardware        | SQLite limits at high concurrency    |

| Opportunities                    | Threats                              |
|----------------------------------|--------------------------------------|
| Add supplier defect tracking     | Staff defaulting back to Excel       |
| Add email alerts for open cases  | Historical data gaps during rollout  |

## Solution Options Considered

- **Improve Excel** — ruled out, doesn't fix the core problem
- **Buy off-the-shelf software** — too expensive, more features than needed
- **Build a custom web app** — agreed on by all stakeholders; fits the budget and the process

A prototype was shown to the QC supervisor before full development. She confirmed it was
straightforward enough for her team to use without training.

## Requirements

**Functional (prioritised):**

| # | Requirement                                          | Priority |
|---|------------------------------------------------------|----------|
| 1 | Log internal rejects (product, description, qty, cost) | High   |
| 2 | Log customer returns with same fields                | High     |
| 3 | Dashboard with defect counts, cost, open cases       | High     |
| 4 | Filter by type, search by product code               | High     |
| 5 | Update root cause, corrective action, status         | High     |
| 6 | Role-based access (admin vs standard user)           | High     |
| 7 | Export defect log as CSV                             | Medium   |
| 8 | Admin user management                                | Medium   |
| 9 | Monthly trend charts                                 | Medium   |
| 10| Root cause frequency analysis                        | Medium   |

**Non-Functional:**
- API responses under 2 seconds
- Passwords stored as SHA-256 hashes
- Usable without technical training
- Data preserved across restarts

All requirements were reviewed and approved by the QC supervisor, production manager,
and IT coordinator before development began.

---

# PM-01-PS03: Design the Solution

## Conceptual Model

The system has two main entities: Users and Defects. A user logs many defects. Each defect
is either an internal reject or a customer return. Products are referenced by product code
rather than a separate table, keeping the model simple for v1.0.

## Logical Model (ERD)

```
users                          defects
─────────────────              ──────────────────────────
id (PK)                        id (PK)
username (UNIQUE)              defect_type
email (UNIQUE)         1 ───< logged_by → users.username
password (hashed)              product_code
role                           description
created_at                     quantity
                               cost_per_unit
                               root_cause
                               corrective_action
                               date_logged
                               status
```

## Physical Model (SQLite)

```sql
CREATE TABLE IF NOT EXISTS users (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    username    TEXT UNIQUE NOT NULL,
    email       TEXT UNIQUE NOT NULL,
    password    TEXT NOT NULL,
    role        TEXT NOT NULL DEFAULT 'user',
    created_at  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS defects (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    defect_type       TEXT NOT NULL,
    product_code      TEXT NOT NULL,
    description       TEXT NOT NULL,
    quantity          INTEGER NOT NULL,
    cost_per_unit     REAL NOT NULL,
    root_cause        TEXT,
    corrective_action TEXT,
    logged_by         TEXT NOT NULL,
    date_logged       TEXT NOT NULL,
    status            TEXT NOT NULL DEFAULT 'Open'
);
```

## System Architecture

```
Browser (HTML + Tailwind CSS + JavaScript + Chart.js)
                    ↕ HTTP / JSON
         Flask Application (app.py)
                    ↕ SQL
         SQLite Database (barron_defects.db)
```

- `database.py` — schema and connection management
- `app.py` — all routes and business logic
- `templates/` — Jinja2 HTML pages styled with Tailwind CSS

## Technology Stack

| Layer    | Technology        | Reason                                      |
|----------|-------------------|---------------------------------------------|
| Backend  | Python / Flask    | Lightweight, fast to build, well-documented |
| Database | SQLite            | No server setup, built into Python          |
| Frontend | HTML + JavaScript | Works in any browser, no build tools needed |
| Styling  | Tailwind CSS      | Clean UI without writing custom CSS         |
| Charts   | Chart.js          | Simple, good-looking charts                 |
| Testing  | pytest            | Standard Python testing framework           |

## Security

- Passwords hashed with SHA-256 before storage — plain text never saved
- Every API endpoint checks for an active session before responding
- Role checks enforced server-side on all admin-only actions

## Use Cases

**UC-01: Log a defect**
QC staff member opens Defects page → clicks Log Defect → fills in the form → submits.
Record saved, confirmation shown. Root cause can be added later once investigated.

**UC-02: Analyse root causes**
Supervisor opens Reports page → views root cause frequency chart → identifies the most
common cause → schedules corrective action and updates the relevant defect records.

**UC-03: Monthly report**
Manager opens dashboard → reviews cost and trend data → clicks Export CSV → attaches
the file to the monthly quality report.

**UC-04: Add a new user**
Admin opens Admin page → clicks Add User → fills in details → new user can log in immediately.

---

## References

ISO. (2015). *ISO 9001:2015 Quality management systems — Requirements*. International
Organization for Standardization.

Pressman, R. S., & Maxim, B. R. (2020). *Software Engineering: A Practitioner's Approach*
(9th ed.). McGraw-Hill Education.

Sommerville, I. (2016). *Software Engineering* (10th ed.). Pearson Education.

Grinberg, M. (2018). *Flask Web Development* (2nd ed.). O'Reilly Media.

Tailwind CSS. (2024). *Tailwind CSS Documentation*. https://tailwindcss.com/docs

Chart.js Contributors. (2024). *Chart.js Documentation*. https://www.chartjs.org/docs/latest/

SQLite Consortium. (2024). *SQLite Documentation*. https://www.sqlite.org/docs.html
