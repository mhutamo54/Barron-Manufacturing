from flask import Flask, render_template, request, jsonify, redirect, url_for, session
from database import init_db, get_db, close_db, redis_client
from datetime import datetime
import hashlib
import os
import time
from functools import lru_cache
import json

from decimal import Decimal

class SafeEncoder(json.JSONEncoder):
    def default(self, o):
        if isinstance(o, Decimal):
            return float(o)
        return super().default(o)

app = Flask(__name__)
app.secret_key = "barron-defects-secret-key-2024"

init_db()

@app.before_request
def start_timer():
    request._start_time = time.time()

@app.after_request
def log_request(response):
    duration = (time.time() - request._start_time) * 1000
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {request.method} {request.path} → {response.status_code} | {duration:.1f}ms")
    return response

@app.teardown_appcontext
def teardown_db(e=None):
    close_db()

# ── Helpers ───────────────────────────────────────────────────────────────────

def hash_password(pw):
    return hashlib.sha256(pw.encode()).hexdigest()

def query(sql, params=(), one=False, commit=False):
    t = time.time()
    db = get_db()
    c = db.cursor(dictionary=True)
    c.execute(sql, params)
    if commit:
        db.commit()
        duration = (time.time() - t) * 1000
        print(f"  [DB] {sql[:60]}... | {duration:.1f}ms")
        return None
    result = c.fetchone() if one else c.fetchall()
    duration = (time.time() - t) * 1000
    print(f"  [DB] {sql[:60]}... | {duration:.1f}ms")
    return result

# ── Auth ──────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    if "user_id" not in session:
        return redirect(url_for("login"))
    return redirect(url_for("dashboard"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        data = request.get_json()
        user = query(
            "SELECT * FROM users WHERE username=%s AND password=%s",
            (data["username"], hash_password(data["password"])),
            one=True
        )
        if user:
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]
            return jsonify({"success": True})
        return jsonify({"success": False, "message": "Invalid credentials"}), 401
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# ── Pages ─────────────────────────────────────────────────────────────────────

@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))
    return render_template("dashboard.html", username=session["username"], role=session["role"])

@app.route("/defects")
def defects_page():
    if "user_id" not in session:
        return redirect(url_for("login"))
    return render_template("defects.html", username=session["username"], role=session["role"])

@app.route("/reports")
def reports_page():
    if "user_id" not in session:
        return redirect(url_for("login"))
    return render_template("reports.html", username=session["username"], role=session["role"])

@app.route("/admin")
def admin_page():
    if "user_id" not in session or session["role"] != "admin":
        return redirect(url_for("dashboard"))
    return render_template("admin.html", username=session["username"], role=session["role"])

# ── Defects API ───────────────────────────────────────────────────────────────

@app.route("/api/defects", methods=["GET"])
def get_defects():
    if "user_id" not in session:
        return jsonify({"error": "Unauthorized"}), 401
    defect_type = request.args.get("type")
    if defect_type:
        rows = query("SELECT * FROM defects WHERE defect_type=%s ORDER BY date_logged DESC", (defect_type,))
    else:
        rows = query("SELECT * FROM defects ORDER BY date_logged DESC")
    for r in rows:
        if isinstance(r.get("date_logged"), datetime):
            r["date_logged"] = r["date_logged"].strftime("%Y-%m-%d %H:%M:%S")
    return jsonify(rows)

@app.route("/api/defects", methods=["POST"])
def log_defect():
    if "user_id" not in session:
        return jsonify({"error": "Unauthorized"}), 401
    data = request.get_json()
    for field in ["defect_type", "product_code", "description", "quantity", "cost_per_unit"]:
        if not data.get(field):
            return jsonify({"error": f"{field} is required"}), 400
    query(
        """INSERT INTO defects
           (defect_type, product_code, description, quantity, cost_per_unit,
            root_cause, corrective_action, logged_by, date_logged, status)
           VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
        (
            data["defect_type"], data["product_code"], data["description"],
            int(data["quantity"]), float(data["cost_per_unit"]),
            data.get("root_cause", ""), data.get("corrective_action", ""),
            session["username"], datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "Open"
        ),
        commit=True
    )
    if redis_client:
        redis_client.delete("stats")
    return jsonify({"success": True}), 201

@app.route("/api/defects/<int:defect_id>", methods=["PUT"])
def update_defect(defect_id):
    if "user_id" not in session:
        return jsonify({"error": "Unauthorized"}), 401
    data = request.get_json()
    query(
        "UPDATE defects SET root_cause=%s, corrective_action=%s, status=%s WHERE id=%s",
        (data.get("root_cause", ""), data.get("corrective_action", ""),
         data.get("status", "Open"), defect_id),
        commit=True
    )
    if redis_client:
        redis_client.delete("stats")
    return jsonify({"success": True})

@app.route("/api/defects/<int:defect_id>", methods=["DELETE"])
def delete_defect(defect_id):
    if "user_id" not in session or session["role"] != "admin":
        return jsonify({"error": "Unauthorized"}), 401
    query("DELETE FROM defects WHERE id=%s", (defect_id,), commit=True)
    if redis_client:
        redis_client.delete("stats")
    return jsonify({"success": True})

# ── Dashboard Stats API ───────────────────────────────────────────────────────

STATS_TTL = 30

@app.route("/api/stats")
def get_stats():
    if "user_id" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    cached = redis_client.get("stats") if redis_client else None
    if cached:
        print("  [REDIS] stats cache hit")
        return jsonify(json.loads(cached))

    summary = query("""
        SELECT COUNT(*) as total,
               SUM(defect_type='internal') as internal,
               SUM(defect_type='customer_return') as customer_returns,
               SUM(status='Open') as open_count,
               COALESCE(SUM(quantity*cost_per_unit),0) as total_cost,
               (SELECT JSON_ARRAYAGG(JSON_OBJECT('month',m,'count',c,'cost',s))
                FROM (SELECT DATE_FORMAT(date_logged,'%Y-%m') as m,
                             COUNT(*) as c, SUM(quantity*cost_per_unit) as s
                      FROM defects GROUP BY m ORDER BY m DESC LIMIT 12) t) as monthly,
               (SELECT JSON_ARRAYAGG(JSON_OBJECT('product_code',p,'count',c,'cost',s))
                FROM (SELECT product_code as p, COUNT(*) as c,
                             SUM(quantity*cost_per_unit) as s
                      FROM defects GROUP BY p ORDER BY c DESC LIMIT 5) t) as products
        FROM defects
    """, one=True)

    data = {
        "total":            int(summary["total"] or 0),
        "internal":         int(summary["internal"] or 0),
        "customer_returns": int(summary["customer_returns"] or 0),
        "open":             int(summary["open_count"] or 0),
        "total_cost":       round(float(summary["total_cost"] or 0), 2),
        "monthly_trend":    json.loads(summary["monthly"]) if summary["monthly"] else [],
        "top_products":     json.loads(summary["products"]) if summary["products"] else [],
    }
    if redis_client:
        redis_client.setex("stats", STATS_TTL, json.dumps(data, cls=SafeEncoder))
        print(f"  [REDIS] stats cached for {STATS_TTL}s")
    else:
        print("  [CACHE] Redis unavailable, skipping cache")
    return jsonify(data)

# ── Users API (admin only) ────────────────────────────────────────────────────

@app.route("/api/users", methods=["GET"])
def get_users():
    if "user_id" not in session or session["role"] != "admin":
        return jsonify({"error": "Unauthorized"}), 401
    rows = query("SELECT id, username, email, role, created_at FROM users")
    for r in rows:
        if isinstance(r.get("created_at"), datetime):
            r["created_at"] = r["created_at"].strftime("%Y-%m-%d %H:%M:%S")
    return jsonify(rows)

@app.route("/api/users", methods=["POST"])
def create_user():
    if "user_id" not in session or session["role"] != "admin":
        return jsonify({"error": "Unauthorized"}), 401
    data = request.get_json()
    try:
        query(
            "INSERT INTO users (username, email, password, role, created_at) VALUES (%s,%s,%s,%s,%s)",
            (data["username"], data["email"], hash_password(data["password"]),
             data.get("role", "user"), datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
            commit=True
        )
        return jsonify({"success": True}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
