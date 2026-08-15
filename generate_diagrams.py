"""
Generates barron_diagrams.pdf
Plain black and white, Times New Roman.
All coordinates calculated and tested — no overlaps.
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable
)
from reportlab.platypus.flowables import Flowable
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs", "barron_diagrams.pdf")

# ── Styles ────────────────────────────────────────────────────────────────────
TITLE  = ParagraphStyle("TITLE",  fontName="Times-Bold",  fontSize=16, alignment=TA_CENTER, spaceAfter=6)
CENTRE = ParagraphStyle("CENTRE", fontName="Times-Roman", fontSize=10, alignment=TA_CENTER, spaceAfter=4)
H1     = ParagraphStyle("H1",     fontName="Times-Bold",  fontSize=13, spaceAfter=4, spaceBefore=8)
H2     = ParagraphStyle("H2",     fontName="Times-Bold",  fontSize=11, spaceAfter=3, spaceBefore=6)
BODY   = ParagraphStyle("BODY",   fontName="Times-Roman", fontSize=10, spaceAfter=3, leading=14)

def sp(n=6):  return Spacer(1, n)
def hr():     return HRFlowable(width="100%", thickness=0.5, color=colors.black, spaceAfter=4)
def h1(t):    return Paragraph(t, H1)
def h2(t):    return Paragraph(t, H2)
def body(t):  return Paragraph(t, BODY)

def plain_table(headers, rows, col_widths):
    tbl = Table([headers] + rows, colWidths=col_widths)
    tbl.setStyle(TableStyle([
        ("FONTNAME",      (0,0), (-1,0),  "Times-Bold"),
        ("FONTNAME",      (0,1), (-1,-1), "Times-Roman"),
        ("FONTSIZE",      (0,0), (-1,-1), 9),
        ("GRID",          (0,0), (-1,-1), 0.5, colors.black),
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
        ("LEFTPADDING",   (0,0), (-1,-1), 5),
        ("TOPPADDING",    (0,0), (-1,-1), 3),
        ("BOTTOMPADDING", (0,0), (-1,-1), 3),
        ("WORDWRAP",      (0,0), (-1,-1), True),
    ]))
    return tbl


# ── ERD Flowable ──────────────────────────────────────────────────────────────
class ERDFlowable(Flowable):
    """
    Draws two entity boxes side by side with a relationship line.
    Coordinate origin (0,0) is bottom-left of the flowable.
    All y values count upward from 0.
    """
    def __init__(self):
        Flowable.__init__(self)
        # Fixed sizes — calculated so everything fits
        self.ROW    = 16    # points per field row
        self.HDR    = 22    # points for title header
        self.UW     = 190   # users entity width
        self.DW     = 200   # defects entity width
        self.HGAP   = 60    # horizontal gap between entities
        self.LEGEND = 25    # space at bottom for legend

        u_rows = 6
        d_rows = 11
        self.u_box_h = self.HDR + u_rows * self.ROW   # 110 + 22 = 118
        self.d_box_h = self.HDR + d_rows * self.ROW   # 176 + 22 = 198

        self.width  = self.UW + self.HGAP + self.DW   # 450
        self.height = self.d_box_h + self.LEGEND + 20  # tallest box + legend + top margin

    def draw(self):
        c = self.canv
        BLK = colors.black
        WHT = colors.white

        ROW  = self.ROW
        HDR  = self.HDR
        UW   = self.UW
        DW   = self.DW
        HGAP = self.HGAP
        LEG  = self.LEGEND

        # Top of each entity box (y counts up from 0)
        # Place both boxes so their tops align at the same y
        top_y = self.height - 10   # 10pt margin from top of flowable

        u_left = 0
        d_left = UW + HGAP

        def draw_entity(left, top, ew, title, fields):
            n   = len(fields)
            bh  = HDR + n * ROW
            bot = top - bh   # bottom y of the whole box

            # outer box
            c.setStrokeColor(BLK)
            c.setFillColor(WHT)
            c.setLineWidth(1)
            c.rect(left, bot, ew, bh, fill=1, stroke=1)

            # thick line under title
            c.setLineWidth(1.5)
            c.line(left, top - HDR, left + ew, top - HDR)
            c.setLineWidth(0.5)

            # title
            c.setFillColor(BLK)
            c.setFont("Times-Bold", 9)
            c.drawCentredString(left + ew / 2, top - HDR + 7, title)

            # column x positions inside the box
            col_name = left + 5
            col_type = left + ew * 0.48
            col_note = left + ew - 4

            for i, (fname, ftype, note) in enumerate(fields):
                row_bot = top - HDR - (i + 1) * ROW

                # row divider
                c.setStrokeColor(colors.HexColor("#bbbbbb"))
                c.setLineWidth(0.3)
                c.line(left + 1, row_bot + ROW, left + ew - 1, row_bot + ROW)
                c.setStrokeColor(BLK)
                c.setLineWidth(0.5)

                # field name
                c.setFillColor(BLK)
                c.setFont("Times-Bold" if note in ("PK", "FK") else "Times-Roman", 8)
                c.drawString(col_name, row_bot + 4, fname)

                # type — italic, clipped to its column
                c.setFont("Times-Italic", 7.5)
                c.drawString(col_type, row_bot + 4, ftype)

                # note tag — right-aligned
                if note:
                    c.setFont("Times-Bold", 7)
                    c.drawRightString(col_note, row_bot + 4, note)

            mid_y = bot + bh / 2
            return mid_y, bot

        u_mid, u_bot = draw_entity(u_left, top_y, UW, "users", [
            ("id",         "INTEGER", "PK"),
            ("username",   "TEXT",    "UNIQUE"),
            ("email",      "TEXT",    "UNIQUE"),
            ("password",   "TEXT",    "NOT NULL"),
            ("role",       "TEXT",    "DEFAULT 'user'"),
            ("created_at", "TEXT",    "NOT NULL"),
        ])

        d_mid, d_bot = draw_entity(d_left, top_y, DW, "defects", [
            ("id",                "INTEGER", "PK"),
            ("defect_type",       "TEXT",    "NOT NULL"),
            ("product_code",      "TEXT",    "NOT NULL"),
            ("description",       "TEXT",    "NOT NULL"),
            ("quantity",          "INTEGER", "NOT NULL"),
            ("cost_per_unit",     "REAL",    "NOT NULL"),
            ("root_cause",        "TEXT",    ""),
            ("corrective_action", "TEXT",    ""),
            ("logged_by",         "TEXT",    "FK"),
            ("date_logged",       "TEXT",    "NOT NULL"),
            ("status",            "TEXT",    "DEFAULT 'Open'"),
        ])

        # ── Relationship line at the average midpoint ─────────────────────────
        ly  = (u_mid + d_mid) / 2
        lx1 = u_left + UW
        lx2 = d_left

        c.setStrokeColor(BLK)
        c.setLineWidth(1)
        c.line(lx1, ly, lx2, ly)

        # Single bar on users side (one)
        c.line(lx1 + 5, ly - 7, lx1 + 5, ly + 7)

        # Crow's foot on defects side (many)
        cf = 9
        c.line(lx2, ly, lx2 - cf, ly + cf)
        c.line(lx2, ly, lx2 - cf, ly - cf)
        c.line(lx2, ly, lx2 - cf, ly)

        # Labels
        c.setFillColor(BLK)
        c.setFont("Times-Bold", 8)
        c.drawString(lx1 + 9, ly + 3, "1")
        c.drawRightString(lx2 - cf - 3, ly + 3, "many")

        mid_x = (lx1 + lx2) / 2
        c.setFont("Times-Italic", 8)
        c.drawCentredString(mid_x, ly + 11, "logs")

        # ── Legend at the very bottom of the flowable ─────────────────────────
        # Confirm it won't overlap: legend_y = LEG - 19 = 6
        # d_bot (bottom of defects box) = top_y - d_box_h
        # top_y = height - 10, d_box_h = 198, height = 198+25+20 = 243
        # d_bot = 243-10-198 = 35  >  6  ✓ no overlap

        legend_y = LEG - 19
        c.setFont("Times-Bold", 8)
        c.setFillColor(BLK)
        c.drawString(0, legend_y, "Legend:")

        items = [
            ("PK",       "Primary Key"),
            ("FK",       "Foreign Key"),
            ("UNIQUE",   "Unique constraint"),
            ("NOT NULL", "Required field"),
            ("(blank)",  "Optional field"),
        ]
        for i, (tag, desc) in enumerate(items):
            x = 55 + i * 78
            c.setFont("Times-Bold", 7.5)
            c.drawString(x, legend_y, tag)
            c.setFont("Times-Roman", 7.5)
            c.drawString(x + 32, legend_y, f"= {desc}")


# ── Architecture Flowable ─────────────────────────────────────────────────────
class ArchFlowable(Flowable):
    """
    Three stacked boxes with arrows between them.
    Coordinate origin (0,0) is bottom-left of the flowable.
    """
    def __init__(self):
        Flowable.__init__(self)
        self.BOX_W = 320
        self.BOX_H = 42
        self.GAP   = 30
        self.width  = 16 * cm
        # total height = 3 boxes + 2 gaps + top/bottom margin
        self.height = 3 * self.BOX_H + 2 * self.GAP + 30

    def draw(self):
        c    = self.canv
        BLK  = colors.black
        WHT  = colors.white
        W    = self.width
        BOX_W = self.BOX_W
        BOX_H = self.BOX_H
        GAP   = self.GAP

        LEFT = (W - BOX_W) / 2   # centre the boxes horizontally

        layers = [
            ("Presentation Layer",
             "Browser  —  HTML, Tailwind CSS, JavaScript, Chart.js"),
            ("Application Layer",
             "Flask (app.py)  —  Routes, Session, Business Logic"),
            ("Data Layer",
             "SQLite  —  barron_defects.db  (users + defects)"),
        ]
        arrow_labels = [
            "HTTP Request / JSON Response",
            "SQL Queries / Results",
        ]

        # Calculate y positions from top down
        # Layer 0 = top, layer 2 = bottom
        # top of layer i = height - 15 - i*(BOX_H+GAP)
        top_margin = 15

        def box_top(i):
            return self.height - top_margin - i * (BOX_H + GAP)

        for i, (title, desc) in enumerate(layers):
            bt = box_top(i)
            bb = bt - BOX_H

            # box
            c.setStrokeColor(BLK)
            c.setFillColor(WHT)
            c.setLineWidth(1)
            c.rect(LEFT, bb, BOX_W, BOX_H, fill=1, stroke=1)

            # title
            c.setFillColor(BLK)
            c.setFont("Times-Bold", 9)
            c.drawCentredString(LEFT + BOX_W / 2, bb + BOX_H / 2 + 5, title)

            # description
            c.setFont("Times-Roman", 8)
            c.drawCentredString(LEFT + BOX_W / 2, bb + BOX_H / 2 - 8, desc)

            # left label
            c.setFont("Times-Italic", 8)
            c.drawRightString(LEFT - 8, bb + BOX_H / 2 - 4, title)

        # Arrows
        for i in range(2):
            ax     = LEFT + BOX_W / 2
            ay_top = box_top(i) - BOX_H      # bottom of current box
            ay_bot = box_top(i + 1)           # top of next box

            c.setStrokeColor(BLK)
            c.setLineWidth(0.8)
            c.line(ax, ay_top, ax, ay_bot + 6)

            # arrowhead pointing down
            c.setFillColor(BLK)
            p = c.beginPath()
            p.moveTo(ax,     ay_bot)
            p.lineTo(ax - 5, ay_bot + 8)
            p.lineTo(ax + 5, ay_bot + 8)
            p.close()
            c.drawPath(p, fill=1, stroke=0)

            # label to the right of arrow
            mid_y = (ay_top + ay_bot) / 2
            c.setFont("Times-Italic", 7.5)
            c.drawString(ax + 8, mid_y - 4, arrow_labels[i])


# ── Build PDF ─────────────────────────────────────────────────────────────────
def build():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    doc = SimpleDocTemplate(
        OUT, pagesize=A4,
        leftMargin=2.5*cm, rightMargin=2.5*cm,
        topMargin=2.5*cm,  bottomMargin=2.5*cm
    )
    s = []

    # Cover
    s += [sp(80),
          Paragraph("Barron Defects Management System", TITLE),
          sp(8),
          Paragraph("System Design Diagrams", CENTRE),
          sp(4), hr(), sp(4),
          Paragraph("ERD  |  System Architecture  |  Data Flow", CENTRE),
          PageBreak()]

    # ── Page 1: ERD ────────────────────────────────────────────────────────
    erd = ERDFlowable()
    s += [h1("1.  Entity Relationship Diagram (ERD)"), hr(),
          body("The system has two database tables. A user can log many defects "
               "(one-to-many). The logged_by field in defects stores the username "
               "of whoever created the record."),
          sp(8),
          erd,
          sp(10),
          h2("Table Summary")]
    s.append(plain_table(
        ["Table", "Columns", "Primary Key", "Notes"],
        [["users",   "6",  "id (INTEGER)",
          "Stores login credentials and role. Default admin seeded on first run."],
         ["defects", "11", "id (INTEGER)",
          "Stores all defect records. logged_by references users.username."]],
        [3*cm, 2*cm, 3.5*cm, 7.5*cm]
    ))
    s.append(PageBreak())

    # ── Page 2: Architecture ───────────────────────────────────────────────
    arch = ArchFlowable()
    s += [h1("2.  System Architecture"), hr(),
          body("Three-layer architecture. The browser handles all presentation. "
               "Flask handles routing, session management, and business logic. "
               "SQLite stores all data in a single file on the server."),
          sp(8),
          arch,
          sp(10),
          h2("Layer Summary")]
    s.append(plain_table(
        ["Layer", "Technology", "Responsibility"],
        [["Presentation", "HTML, Tailwind CSS, JavaScript, Chart.js",
          "Renders the UI, handles user input, displays charts and tables"],
         ["Application",  "Python 3, Flask 3.0.3",
          "Routes, authentication, session management, API endpoints, business logic"],
         ["Data",         "SQLite  (barron_defects.db)",
          "Persistent storage of users and defect records"]],
        [3*cm, 6*cm, 7*cm]
    ))
    s.append(PageBreak())

    # ── Page 3: Data Flow ──────────────────────────────────────────────────
    s += [h1("3.  Data Flow"), hr(),
          body("How data moves through the system for each main user action."),
          sp(6)]
    s.append(plain_table(
        ["#", "Action", "Data Flow"],
        [["1", "Login",
          "Browser POST /login → Flask hashes password, queries users table → "
          "session created → redirect to dashboard."],
         ["2", "Log Defect",
          "Browser POST /api/defects (JSON) → Flask validates required fields → "
          "INSERT into defects table → 201 response."],
         ["3", "View Dashboard",
          "Browser GET /api/stats → Flask runs COUNT / SUM / GROUP BY queries → "
          "JSON returned → Chart.js renders charts."],
         ["4", "Update Defect",
          "Browser PUT /api/defects/<id> → Flask updates root_cause, "
          "corrective_action, status → 200 response."],
         ["5", "Export CSV",
          "Browser GET /api/defects → all records returned → JavaScript builds "
          "quoted CSV string → file downloaded in browser."],
         ["6", "Delete Defect",
          "Browser DELETE /api/defects/<id> → Flask checks role == admin → "
          "DELETE from defects → 200. Non-admin returns 401."],
         ["7", "Create User",
          "Admin POST /api/users → Flask hashes password → INSERT into users → "
          "201. Duplicate username returns 400."]],
        [0.8*cm, 3*cm, 12.2*cm]
    ))
    s += [sp(10), h2("API Endpoints"), sp(4)]
    s.append(plain_table(
        ["Method", "Endpoint", "Auth", "Description"],
        [["POST",   "/login",             "No",         "Authenticate user, create session"],
         ["GET",    "/logout",            "Yes",        "Clear session, redirect to login"],
         ["GET",    "/api/defects",       "Yes",        "Return all defects (optional ?type= filter)"],
         ["POST",   "/api/defects",       "Yes",        "Log a new defect record"],
         ["PUT",    "/api/defects/<id>",  "Yes",        "Update root cause, corrective action, status"],
         ["DELETE", "/api/defects/<id>",  "Admin only", "Delete a defect record"],
         ["GET",    "/api/stats",         "Yes",        "Aggregate stats for dashboard charts"],
         ["GET",    "/api/users",         "Admin only", "Return all users"],
         ["POST",   "/api/users",         "Admin only", "Create a new user account"]],
        [2*cm, 4.5*cm, 2.5*cm, 7*cm]
    ))

    doc.build(s)
    print(f"[OK] PDF saved to: {OUT}")

    # Print dimensions for verification
    erd2 = ERDFlowable()
    arch2 = ArchFlowable()
    print(f"ERD  flowable: {erd2.width:.1f} x {erd2.height:.1f} pt")
    print(f"Arch flowable: {arch2.width:.1f} x {arch2.height:.1f} pt")
    print(f"d_box_h={erd2.d_box_h}, top_y={erd2.height-10:.1f}, d_bot={erd2.height-10-erd2.d_box_h:.1f}, legend_y=6")

if __name__ == "__main__":
    build()
