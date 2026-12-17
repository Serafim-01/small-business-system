# Small Business Management System

Backend API for managing products, customers, and orders. Built with FastAPI, SQLAlchemy, Alembic, and SQLite.

## Architecture

- Routers — HTTP endpoints
- Services — business logic
- Repositories — database queries
- Models & Schemas — SQLAlchemy models and Pydantic validation

## Features

- Full CRUD for products (GET, POST, PATCH, DELETE)
- Customer registration and lookup
- Creating orders linked to customers
- Validation: price > 0, non-empty customer email, existing customer check for orders
- Transactional database operations
- Alembic migrations
- Automated tests with pytest

## Project Structure

small_business_system/
  app/
    routers/
    services/
    repositories/
    database.py
    models.py
    schemas.py
  alembic/
  tests/
  main.py
  alembic.ini
  requirements.txt

## Installation

python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

## Database Migrations

alembic upgrade head

## Run

python -m uvicorn main:app --reload

Swagger UI: http://127.0.0.1:8000/docs

## Tests

python -m pytest -v

## Planned Feature: Order with product_ids

Algorithm for POST /orders with payload {"customer_id": 1, "product_ids": [1, 2]}:
1. Validate customer exists (404 if not).
2. Fetch all products by product_ids and check all exist.
3. Calculate total as sum of product prices.
4. Create order in a transaction and flush to get order.id.
5. Insert records into order_products (order_id, product_id).
6. Commit transaction and return order with products.

## Order with product_ids

POST /orders/with-products with body {"customer_id": 1, "product_ids": [1, 2]}
- Checks customer exists (404 if not)
- Checks all products exist (400 if missing)
- Calculates total automatically
- Saves order_products relation