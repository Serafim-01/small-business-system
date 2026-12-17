from typing import List, Optional
from sqlalchemy.orm import Session
from app.models import Product
from app.schemas import ProductCreate, ProductUpdate
from app.repositories import product_repository as repo

def list_products(db: Session) -> List[Product]:
    return repo.get_all(db)

def get_product(db: Session, product_id: int) -> Optional[Product]:
    return repo.get_by_id(db, product_id)

def create_product(db: Session, data: ProductCreate) -> Product:
    return repo.create(db, data.name, data.price, data.description or "")

def update_product(db: Session, product_id: int, data: ProductUpdate) -> Optional[Product]:
    product = repo.get_by_id(db, product_id)
    if not product:
        return None
    update_data = data.model_dump(exclude_unset=True)
    return repo.update(db, product, update_data)

def delete_product(db: Session, product_id: int) -> Optional[Product]:
    product = repo.get_by_id(db, product_id)
    if not product:
        return None
    return repo.delete(db, product)