from typing import List, Optional
from sqlalchemy.orm import Session
from app.models import Customer
from app.schemas import CustomerCreate
from app.repositories import customer_repository as repo

def list_customers(db: Session) -> List[Customer]:
    return repo.get_all(db)

def get_customer(db: Session, customer_id: int) -> Optional[Customer]:
    return repo.get_by_id(db, customer_id)

def create_customer(db: Session, data: CustomerCreate) -> Customer:
    return repo.create(db, data.name, data.email)