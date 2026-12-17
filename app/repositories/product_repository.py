from typing import List, Optional
from sqlalchemy.orm import Session
from app.models import Product

def get_all(db: Session) -> List[Product]:
    return db.query(Product).all()

def get_by_id(db: Session, product_id: int) -> Optional[Product]:
    return db.get(Product, product_id)

def create(db: Session, name: str, price: float, description: str = "") -> Product:
    product = Product(name=name, price=price, description=description)
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

def update(db: Session, product: Product, data: dict) -> Product:
    for key, value in data.items():
        if value is not None:
            setattr(product, key, value)
    db.commit()
    db.refresh(product)
    return product

def delete(db: Session, product: Product) -> Product:
    db.delete(product)
    db.commit()
    return product