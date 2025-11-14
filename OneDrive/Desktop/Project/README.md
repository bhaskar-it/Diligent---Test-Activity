# Synthetic E-Commerce Data Pipeline

This repo implements the Cursor A-SDLC exercise end-to-end: generate synthetic e-commerce data, ingest it into SQLite, and run an analytical SQL query over multiple tables.

## Overview
- **Data generation**: scripts/generate_data.py creates five relational CSVs (users, products, orders, order_items, payments) with consistent foreign keys and deterministic randomness.
- **Data ingest**: scripts/load_to_sqlite.py recreates data/ecom.db, defines normalized tables, and bulk-loads the CSVs.
- **Analysis**: scripts/run_analysis.py executes sql/segment_monthly_revenue.sql, which joins the tables to summarize paid revenue per user segment per month.

## Prerequisites
- Python 3.11+
- sqlite3 CLI (optional, for ad-hoc checks)

## Quick Start
1. (Optional) create and activate a virtualenv.
2. Generate data:
   `
   python scripts/generate_data.py
   `
3. Load data into SQLite:
   `
   python scripts/load_to_sqlite.py
   `
4. Run the analytics query:
   `
   python scripts/run_analysis.py
   `

Each step prints status (row counts or query results). Re-run the commands anytime; outputs are deterministic because the generator seeds 
andom.

## Files
- data/: generated CSVs plus the ecom.db database.
- scripts/: Python helpers for generation, loading, and analysis.
- sql/segment_monthly_revenue.sql: query that joins users, orders, order_items, and payments to compute monthly collected revenue and average ticket by user segment.

## Verification Tips
- After loading, you can run sqlite3 data/ecom.db "SELECT COUNT(*) FROM orders;" to sanity-check counts.
- Feel free to add new queries under sql/ and point 
un_analysis.py to them for additional insights.

## Next Steps
- Push this project to GitHub as required by the exercise.
- Extend the pipeline with more metrics (e.g., top products, country breakdowns) or wrap the scripts in a Makefile for one-command execution.



1. Generate Synthetic E-Commerce Data

Prompt:

Generate 5 synthetic e-commerce datasets as CSV files: customers.csv, products.csv, orders.csv, order_items.csv, and payments.csv.
Each file must contain realistic fields, valid foreign keys, and at least 100 rows.
Ensure consistency between customers → orders → order_items → products → payments.

2. Ingest Data into SQLite (Python)

Prompt:

Write clean Python scripts that:

Create a SQLite database named ecommerce.db with proper schemas for all 5 e-commerce tables.

Read the generated CSV files.

Insert the data into the corresponding tables.
Use pandas for CSV parsing and sqlite3 for database operations.
Include error handling and idempotent table creation.

3. Generate SQL Join Query

Prompt:

Write an SQL query that joins customers, orders, order_items, products, and payments to produce a consolidated sales report.
The output should include: customer name, product name, quantity, price, total amount paid, and order date.
Ensure correct join relationships and alias all tables.

4. GitHub Push Instructions

Prompt:

Provide clean and minimal Git commands to initialize a repo, add all project files, commit them with a meaningful message, set a remote GitHub repository, and push to the main branch.
