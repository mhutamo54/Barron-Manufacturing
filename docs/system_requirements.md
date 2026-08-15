# System Requirements Specification (SRS)
# Barron Defects Management System
# Version 1.0 | 2024

---

## 1. Introduction

### 1.1 Purpose
This document defines the functional and non-functional requirements for the Barron Defects
Management System (BDMS). It serves as the authoritative reference for development, testing,
and stakeholder sign-off.

### 1.2 Scope
The BDMS replaces the existing Excel-based defect tracking process. It covers:
- Logging of internal production rejects
- Logging of customer returns
- Trend analysis and cost tracking
- Root cause analysis support
- Role-based user access

### 1.3 Definitions
| Term             | Meaning                                              |
|------------------|------------------------------------------------------|
| Internal Reject  | A defective product identified before shipment       |
| Customer Return  | A defective product returned by the customer         |
| Root Cause       | The underlying reason a defect occurred              |
| Corrective Action| Steps taken to prevent recurrence of a defect        |
| Admin            | A user with full system access including user mgmt   |
| User             | A standard user who can log and update defects       |

---

## 2. Overall Description

### 2.1 Product Perspective
The BDMS is a standalone web application built with Python (Flask), SQLite, HTML, JavaScript,
and Tailwind CSS. It runs locally on the company network and is accessed via a web browser.

### 2.2 User Characteristics
- Quality control staff: log defects daily
- Supervisors/managers: review trends and reports
- IT admin: manage users and system configuration

### 2.3 Constraints
- Must run on Windows without internet dependency (except CDN for Tailwind/Chart.js on first load)
- SQLite used for simplicity; can be migrated to PostgreSQL if scale requires
- No mobile-specific design required in v1.0

### 2.4 Assumptions
- All users have access to a modern web browser (Chrome, Edge, Firefox)
- The server machine runs Python 3.10+
- Network access is available within the factory LAN

---

## 3. Functional Requirements

### FR-01: User Authentication
- The system shall allow users to log in with a username and password
- Passwords shall be stored as SHA-256 hashes
- Sessions shall expire on logout
- Unauthenticated users shall be redirected to the login page

### FR-02: Log Internal Reject
- Users shall be able to log an internal reject with:
  - Product code (required)
  - Description (required)
  - Quantity (required, integer > 0)
  - Cost per unit in ZAR (required, decimal)
  - Root cause (optional at time of logging)
  - Corrective action (optional at time of logging)

### FR-03: Log Customer Return
- Users shall be able to log a customer return with the same fields as FR-02
- Defect type shall be stored as "customer_return"

### FR-04: Update Defect Record
- Users shall be able to update root cause, corrective action, and status of any defect
- Status options: Open, In Progress, Closed

### FR-05: Delete Defect Record
- Only admin users shall be able to delete defect records

### FR-06: View Defects List
- Users shall be able to view all defects in a paginated table
- Users shall be able to filter by defect type (internal / customer return)
- Users shall be able to search by product code

### FR-07: Dashboard KPIs
- The dashboard shall display:
  - Total defects count
  - Internal rejects count
  - Customer returns count
  - Open cases count
  - Total cost of defects in ZAR

### FR-08: Trend Charts
- The dashboard shall display a monthly defect trend line chart
- The dashboard shall display a top 5 defective products bar chart
- The dashboard shall display a defect type split doughnut chart

### FR-09: Reports Page
- The reports page shall display a cost-by-product bar chart
- The reports page shall display a root cause frequency breakdown
- Users shall be able to export the full defect log as a CSV file

### FR-10: User Management (Admin)
- Admin users shall be able to view all system users
- Admin users shall be able to create new users with username, email, password, and role
- Duplicate usernames and emails shall be rejected

---

## 4. Non-Functional Requirements

### NFR-01: Performance
- All API responses shall complete within 2 seconds under normal load (< 50 concurrent users)

### NFR-02: Security
- All passwords shall be hashed before storage (SHA-256)
- All API endpoints shall require an active session
- Role-based access control shall be enforced server-side

### NFR-03: Usability
- The interface shall be navigable without training for users familiar with basic web apps
- All forms shall validate required fields before submission
- Success and error feedback shall be shown via toast notifications

### NFR-04: Reliability
- The system shall not lose data on normal shutdown
- SQLite WAL mode ensures data integrity during writes

### NFR-05: Maintainability
- Code shall follow PEP 8 style guidelines
- All routes and database functions shall be separated into distinct modules

---

## 5. Database Schema

### Table: users
| Column     | Type    | Constraints              |
|------------|---------|--------------------------|
| id         | INTEGER | PRIMARY KEY AUTOINCREMENT|
| username   | TEXT    | UNIQUE NOT NULL          |
| email      | TEXT    | UNIQUE NOT NULL          |
| password   | TEXT    | NOT NULL (SHA-256 hash)  |
| role       | TEXT    | NOT NULL DEFAULT 'user'  |
| created_at | TEXT    | NOT NULL                 |

### Table: defects
| Column            | Type    | Constraints              |
|-------------------|---------|--------------------------|
| id                | INTEGER | PRIMARY KEY AUTOINCREMENT|
| defect_type       | TEXT    | NOT NULL                 |
| product_code      | TEXT    | NOT NULL                 |
| description       | TEXT    | NOT NULL                 |
| quantity          | INTEGER | NOT NULL                 |
| cost_per_unit     | REAL    | NOT NULL                 |
| root_cause        | TEXT    |                          |
| corrective_action | TEXT    |                          |
| logged_by         | TEXT    | NOT NULL                 |
| date_logged       | TEXT    | NOT NULL                 |
| status            | TEXT    | NOT NULL DEFAULT 'Open'  |

---

## 6. Use Cases

### UC-01: Log a Defect
- Actor: Quality Control Staff
- Precondition: User is logged in
- Steps: Navigate to Defects → Click "Log Defect" → Fill form → Submit
- Postcondition: Defect record saved; toast confirmation shown

### UC-02: Analyse Root Cause
- Actor: Supervisor
- Precondition: Defects have been logged
- Steps: Navigate to Reports → View Root Cause Frequency chart
- Postcondition: Supervisor identifies top recurring root causes

### UC-03: Export Report
- Actor: Manager
- Precondition: Defects exist in the system
- Steps: Navigate to Reports → Click "Export CSV"
- Postcondition: CSV file downloaded with all defect data

### UC-04: Create User
- Actor: Admin
- Precondition: Logged in as admin
- Steps: Navigate to Admin → Click "Add User" → Fill form → Submit
- Postcondition: New user can log in with provided credentials

---

## 7. Dependencies

| Dependency     | Version | Purpose                        |
|----------------|---------|--------------------------------|
| Python         | 3.10+   | Backend runtime                |
| Flask          | 3.0.3   | Web framework                  |
| SQLite         | Built-in| Database                       |
| Tailwind CSS   | CDN     | UI styling                     |
| Chart.js       | CDN     | Dashboard charts               |
| Font Awesome   | CDN     | Icons                          |
| pytest         | Latest  | Test runner                    |
