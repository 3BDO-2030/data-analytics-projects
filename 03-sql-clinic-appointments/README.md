# Project 3: SQL Analysis of Clinic Appointments (SQLite)

> Personal sample project on a **synthetic database** generated for practice (fixed seed). Patients are anonymous IDs. No real patient or clinic data. Not client work.

![SQL summary](sql_summary.svg)

## Problem
A small clinic wants to understand visit volume, revenue by department, waiting times and no-shows, to plan staffing and reminders.

## Data
SQLite database `clinic.db` with 4 related tables: `departments`, `doctors`, `patients`, `appointments` (4,500 appointments, 900 patients, 10 doctors, 5 departments, year 2025). Built by `build_db.py`. The clinic is set up as closed on Fridays, so Friday bookings move to Saturday, which is why Saturday looks busiest in Q8.

## Method
Ten documented queries in `queries.sql`: JOINs across 3 tables, GROUP BY and HAVING, CASE, CTEs, subqueries, and window functions (running total with `SUM() OVER`, `RANK() OVER (PARTITION BY ...)`, share of total). Output of every query is in `results.md`.

## Findings (synthetic data)
- 78% of appointments are completed, 12.9% no-show, 9% cancelled.
- Cardiology earns the most (28% of revenue), General Medicine the least (14%), driven by fee level more than visit count (all departments have 665-719 completed visits).
- No-show rate is similar across departments (12.1% to 13.8%), so reminders should be clinic-wide rather than targeted to one department.
- Within departments, the fastest and slowest doctor differ by up to 9 minutes of average wait (Dermatology: 21.6 vs 30.5).
- 10 patients have 3 or more no-shows, a short call list for reminders.

## Tools
SQL (SQLite), Python for building the database.

## Files
`build_db.py` (creates `clinic.db`), `queries.sql`, `results.md`, `sql_summary.svg`

Note: the database file is not stored in the repository. Run `python build_db.py` to create `clinic.db`, then run the queries in `queries.sql`.
