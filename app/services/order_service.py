from typing import List, Optional
from sqlalchemy.orm import Session
from app.models import Order, Product
from app.schemas import OrderCreate, OrderCreateWithProducts
from app.repositories import order_repository as order_repo
from app.repositories import customer_repository as customer_repo

def list_orders(db: Session) -> List[Order]:
    return order_repo.get_all(db)

def get_order(db: Session, order_id: int) -> Optional[Order]:
    return order_repo.get_by_id(db, order_id)

def create_order(db: Session, data: OrderCreate) -> Optional[Order]:
    customer = customer_repo.get_by_id(db, data.customer_id)
    if not customer:
        return None
    return order_repo.create(db, data.customer_id, data.total, data.status)

def create_order_with_products(db: Session, data: OrderCreateWithProducts) -> tuple[Optional[Order], str]:
    customer = customer_repo.get_by_id(db, data.customer_id)
    if not customer:
        return None, "Customer not found"

    products = db.query(Product).filter(Product.id.in_(data.product_ids)).all()
    found_ids = {p.id for p in products}
    missing = [pid for pid in data.product_ids if pid not in found_ids]
    if missing:
        return None, f"Products not found: {missing}"

    order = order_repo.create_with_products(db, data.customer_id, products)
    return order, ""