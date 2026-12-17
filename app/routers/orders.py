from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import OrderCreate, OrderCreateWithProducts, OrderResponse
from app.services import order_service

router = APIRouter(prefix="/orders", tags=["orders"])

@router.get("", response_model=list[OrderResponse])
def list_orders(db: Session = Depends(get_db)):
    return order_service.list_orders(db)

@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):
    order = order_service.get_order(db, order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@router.post("", response_model=OrderResponse, status_code=201)
def create_order(data: OrderCreate, db: Session = Depends(get_db)):
    order = order_service.create_order(db, data)
    if order is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return order

@router.post("/with-products", response_model=OrderResponse, status_code=201)
def create_order_with_products(data: OrderCreateWithProducts, db: Session = Depends(get_db)):
    order, error = order_service.create_order_with_products(db, data)
    if order is None:
        status = 404 if error == "Customer not found" else 400
        raise HTTPException(status_code=status, detail=error)
    return order