from fastapi import FastAPI

from app.database import Base, engine
from app import models
from app.routers import products, customers, orders

app = FastAPI(
    title="Small Business Management System",
    version="1.0"
)


app.include_router(products.router)
app.include_router(customers.router)
app.include_router(orders.router)

@app.get("/")
def home():
    return {"message": "Small Business Management System API is running"}