from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.product import Product
from app.schemas.product import ProductCreate
from app.schemas.product import ProductUpdate


def get_products(db: Session):
    return db.query(Product).all()


def get_product(product_id: int, db: Session):
    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


def create_product(product: ProductCreate, db: Session):
    new_product = Product(
        name=product.name,
        price=product.price
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


def update_product(product_id: int, product: ProductUpdate, db: Session):
    update_data = db.query(Product).filter(Product.id == product_id).first()

    if not update_data:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    update_data.name = product.name
    update_data.price = product.price

    db.commit()
    db.refresh(update_data)

    return update_data


def delete_product(product_id: int, db: Session):
    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    db.delete(product)
    db.commit()

    return {
        "message": "Delete successfully"
    }