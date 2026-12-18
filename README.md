# Small Business Management System

Backend API for managing products, customers, and orders.

## Technologies

- Python 3.12
- FastAPI
- SQLAlchemy
- Alembic
- PostgreSQL 17
- Docker & Docker Compose
- Pytest
- GitHub Actions

## Features

- Full CRUD for products
- Customer management
- Orders linked to customers
- Order creation with product_ids (auto-calculated total)
- Database migrations with Alembic
- Persistent PostgreSQL storage via Docker Volume
- Automated tests with pytest
- CI pipeline with GitHub Actions

## Run with Docker Compose

1. Copy environment template and set values:
```bash
cp .env.example .env