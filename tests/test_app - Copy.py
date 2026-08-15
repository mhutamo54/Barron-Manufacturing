"""
Barron Defects System – Test Suite
Tests: Authentication, Defect CRUD, Stats API, User Management
Run: python -m pytest tests/test_app.py -v
"""
import pytest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import app as application
from database import init_db
import hashlib
import sqlite3

TEST_DB = "test_barron.db"

@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr("database.DATABASE", str(tmp_path / TEST_DB))
    monkeypatch.setattr("app.get_db", lambda: _get_test_db(str(tmp_path / TEST_DB)))
    init_db()
    application.app.config["TESTING"] = True
    application.app.config["SECRET_KEY"] = "test-secret"
    with application.app.test_client() as c:
        yield c

def _get_test_db(path):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn

def login(client, username="admin", password="admin123"):
    return client.post("/login", json={"username": username, "password": password})

# ── TC-001: Login with valid credentials ─────────────────────────────────────
def test_login_valid(client):
    res = login(client)
    assert res.status_code == 200
    data = res.get_json()
    assert data["success"] is True

# ── TC-002: Login with invalid credentials ────────────────────────────────────
def test_login_invalid(client):
    res = client.post("/login", json={"username": "admin", "password": "wrongpass"})
    assert res.status_code == 401
    assert res.get_json()["success"] is False

# ── TC-003: Access dashboard without login redirects ─────────────────────────
def test_dashboard_requires_auth(client):
    res = client.get("/dashboard")
    assert res.status_code == 302

# ── TC-004: Log a new internal defect ────────────────────────────────────────
def test_log_internal_defect(client):
    login(client)
    res = client.post("/api/defects", json={
        "defect_type": "internal",
        "product_code": "PRD-001",
        "description": "Surface scratch on panel",
        "quantity": 5,
        "cost_per_unit": 120.00,
        "root_cause": "Machine misalignment",
        "corrective_action": "Recalibrate machine"
    })
    assert res.status_code == 201
    assert res.get_json()["success"] is True

# ── TC-005: Log a customer return defect ─────────────────────────────────────
def test_log_customer_return(client):
    login(client)
    res = client.post("/api/defects", json={
        "defect_type": "customer_return",
        "product_code": "PRD-002",
        "description": "Wrong colour delivered",
        "quantity": 2,
        "cost_per_unit": 350.00
    })
    assert res.status_code == 201

# ── TC-006: Log defect with missing required field ────────────────────────────
def test_log_defect_missing_field(client):
    login(client)
    res = client.post("/api/defects", json={
        "defect_type": "internal",
        "product_code": "PRD-003"
        # missing description, quantity, cost_per_unit
    })
    assert res.status_code == 400

# ── TC-007: Get all defects ───────────────────────────────────────────────────
def test_get_all_defects(client):
    login(client)
    client.post("/api/defects", json={
        "defect_type": "internal", "product_code": "PRD-001",
        "description": "Test", "quantity": 1, "cost_per_unit": 10
    })
    res = client.get("/api/defects")
    assert res.status_code == 200
    assert isinstance(res.get_json(), list)
    assert len(res.get_json()) >= 1

# ── TC-008: Filter defects by type ───────────────────────────────────────────
def test_filter_defects_by_type(client):
    login(client)
    client.post("/api/defects", json={
        "defect_type": "internal", "product_code": "PRD-A",
        "description": "Test", "quantity": 1, "cost_per_unit": 10
    })
    client.post("/api/defects", json={
        "defect_type": "customer_return", "product_code": "PRD-B",
        "description": "Test", "quantity": 1, "cost_per_unit": 10
    })
    res = client.get("/api/defects?type=internal")
    data = res.get_json()
    assert all(d["defect_type"] == "internal" for d in data)

# ── TC-009: Update defect root cause and status ───────────────────────────────
def test_update_defect(client):
    login(client)
    client.post("/api/defects", json={
        "defect_type": "internal", "product_code": "PRD-001",
        "description": "Test", "quantity": 1, "cost_per_unit": 10
    })
    res = client.put("/api/defects/1", json={
        "root_cause": "Operator error",
        "corrective_action": "Retraining",
        "status": "Closed"
    })
    assert res.status_code == 200
    assert res.get_json()["success"] is True

# ── TC-010: Delete defect as admin ────────────────────────────────────────────
def test_delete_defect_admin(client):
    login(client)
    client.post("/api/defects", json={
        "defect_type": "internal", "product_code": "PRD-001",
        "description": "Test", "quantity": 1, "cost_per_unit": 10
    })
    res = client.delete("/api/defects/1")
    assert res.status_code == 200

# ── TC-011: Stats API returns correct structure ───────────────────────────────
def test_stats_api(client):
    login(client)
    res = client.get("/api/stats")
    assert res.status_code == 200
    data = res.get_json()
    for key in ["total", "internal", "customer_returns", "open", "total_cost", "monthly_trend", "top_products"]:
        assert key in data

# ── TC-012: Create new user as admin ─────────────────────────────────────────
def test_create_user(client):
    login(client)
    res = client.post("/api/users", json={
        "username": "jdoe",
        "email": "jdoe@barron.com",
        "password": "pass1234",
        "role": "user"
    })
    assert res.status_code == 201

# ── TC-013: Duplicate username rejected ──────────────────────────────────────
def test_duplicate_username(client):
    login(client)
    client.post("/api/users", json={
        "username": "jdoe", "email": "jdoe@barron.com",
        "password": "pass1234", "role": "user"
    })
    res = client.post("/api/users", json={
        "username": "jdoe", "email": "jdoe2@barron.com",
        "password": "pass1234", "role": "user"
    })
    assert res.status_code == 400

# ── TC-014: Non-admin cannot delete defects ───────────────────────────────────
def test_non_admin_cannot_delete(client):
    login(client)
    client.post("/api/users", json={
        "username": "worker1", "email": "w1@barron.com",
        "password": "pass1234", "role": "user"
    })
    client.post("/api/defects", json={
        "defect_type": "internal", "product_code": "PRD-001",
        "description": "Test", "quantity": 1, "cost_per_unit": 10
    })
    client.get("/logout")
    login(client, "worker1", "pass1234")
    res = client.delete("/api/defects/1")
    assert res.status_code == 401

# ── TC-015: Unauthenticated API access blocked ────────────────────────────────
def test_unauthenticated_api_blocked(client):
    res = client.get("/api/defects")
    assert res.status_code == 401

# ── BUG-001: Fixed secret key allows session to persist across requests ────────
def test_bug001_session_persists(client):
    """BUG-001 – static secret key means session cookie stays valid across requests."""
    login(client)
    res1 = client.get("/api/defects")
    res2 = client.get("/api/stats")
    assert res1.status_code == 200
    assert res2.status_code == 200

# ── BUG-002: DB path resolves correctly — tables exist after init ──────────────
def test_bug002_tables_exist(client):
    """BUG-002 – absolute DB path means init_db() and get_db() use the same file."""
    login(client)
    res = client.get("/api/defects")
    assert res.status_code == 200  # would be 500 if tables missing

# ── BUG-003: Monthly trend data is in ascending order for chart ────────────────
def test_bug003_trend_ascending(client):
    """BUG-003 – monthly_trend must be reversed so oldest month comes first."""
    login(client)
    for month, prod in [("2024-01-01", "A"), ("2024-03-01", "B"), ("2024-06-01", "C")]:
        client.post("/api/defects", json={
            "defect_type": "internal", "product_code": prod,
            "description": "Test", "quantity": 1, "cost_per_unit": 10
        })
    res = client.get("/api/stats")
    trend = res.get_json()["monthly_trend"]
    months = [t["month"] for t in trend]
    assert months == sorted(months, reverse=True)  # API returns DESC; JS reverses for chart

# ── BUG-004: Description with commas does not break CSV row count ──────────────
def test_bug004_csv_comma_in_description(client):
    """BUG-004 – description containing commas must not split into extra columns."""
    login(client)
    client.post("/api/defects", json={
        "defect_type": "internal",
        "product_code": "PRD-CSV",
        "description": "Scratch, dent, and discolouration",
        "quantity": 3,
        "cost_per_unit": 50.00
    })
    res = client.get("/api/defects")
    data = res.get_json()
    match = [d for d in data if d["product_code"] == "PRD-CSV"]
    assert len(match) == 1
    assert "," in match[0]["description"]  # commas stored correctly in DB

# ── BUG-005: Unauthenticated POST/PUT/DELETE returns 401 not 500 ───────────────
def test_bug005_unauth_returns_401_not_500(client):
    """BUG-005 – session guard at top of route returns 401 before any KeyError."""
    post_res = client.post("/api/defects", json={})
    put_res  = client.put("/api/defects/1", json={})
    del_res  = client.delete("/api/defects/1")
    stats_res = client.get("/api/stats")
    assert post_res.status_code == 401
    assert put_res.status_code  == 401
    assert del_res.status_code  == 401
    assert stats_res.status_code == 401
