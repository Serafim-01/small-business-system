from typing import List, Optional
from sqlalchemy.orm import Session
from app.models import Customer

def get_all(db: Session) -> List[Customer]:
    return db.query(Customer).all()

def get_by_id(db: Session, customer_id: int) -> Optional[Customer]:
    return db.get(Customer, customer_id)

def create(db: Session, name: str, email: str) -> Customer:
    customer = Customer(name=name, email=email)
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer