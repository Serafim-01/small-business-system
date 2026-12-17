from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from main import app

engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)

def reset_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

def test_home():
    reset_db()
    response = client.get("/")
    assert response.status_code == 200

def test_create_product():
    reset_db()
    response = client.post(
        "/products",
        json={"name": "Laptop", "price": 900, "description": "Gaming"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Laptop"
    assert data["price"] == 900

def test_product_crud():
    reset_db()
    r = client.post(
        "/products",
        json={"name": "Mouse", "price": 25, "description": "Wireless"}
    )
    assert r.status_code == 201
    pid = r.json()["id"]

    r = client.get(f"/products/{pid}")
    assert r.status_code == 200

    r = client.patch(f"/products/{pid}", json={"price": 30})
    assert r.status_code == 200
    assert r.json()["price"] == 30

    r = client.delete(f"/products/{pid}")
    assert r.status_code == 200

    r = client.get(f"/products/{pid}")
    assert r.status_code == 404

def test_customer_and_order():
    reset_db()
    r = client.post(
        "/customers",
        json={"name": "Alex", "email": "alex@example.com"}
    )
    assert r.status_code == 201
    cid = r.json()["id"]

    r = client.post(
        "/orders",
        json={"customer_id": cid, "total": 150, "status": "created"}
    )
    assert r.status_code == 201

    r = client.post(
        "/orders",
        json={"customer_id": 999, "total": 150, "status": "created"}
    )
    assert r.status_code == 404