from typing import List, Optional
from sqlalchemy.orm import Session
from app.models import Order, Product

def get_all(db: Session) -> List[Order]:
    return db.query(Order).all()

def get_by_id(db: Session, order_id: int) -> Optional[Order]:
    return db.get(Order, order_id)

def create(db: Session, customer_id: int, total: float, status: str = "created") -> Order:
    order = Order(customer_id=customer_id, total=total, status=status)
    db.add(order)
    db.commit()
    db.refresh(order)
    return order

def create_with_products(db: Session, customer_id: int, products: List[Product], status: str = "created") -> Order:
    total = sum(p.price for p in products)
    order = Order(customer_id=customer_id, total=total, status=status)
    order.products.extend(products)
    db.add(order)
    db.commit()
    db.refresh(order)
    return order