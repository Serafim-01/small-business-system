from typing import List, Optional
from sqlalchemy.orm import Session
from app.models import Order
from app.schemas import OrderCreate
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