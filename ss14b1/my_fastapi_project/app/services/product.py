from sqlalchemy.orm import Session
from app.models.product import ProductModel
from app.schemas.product import CreateProduct


def create_product_service(db: Session, new_product: CreateProduct):
    product = ProductModel(**new_product.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def get_all_products_service(db: Session):
    return db.query(ProductModel).all()


def get_product_service(db: Session, product_id: int):
    return db.query(ProductModel).filter(ProductModel.id == product_id).first()


def update_product_service(db: Session, product_id: int, update_product: CreateProduct):
    product = db.query(ProductModel).filter(ProductModel.id == product_id).first()
    if product is None:
        return product
    for key, value in update_product.model_dump().items():
        setattr(product, key, value)
    db.commit()
    db.refresh(product)
    return product


def delete_product_service(db: Session, product_id: int):
    product = db.query(ProductModel).filter(ProductModel.id == product_id).first()
    if product is None:
        return product
    db.delete(product)
    db.commit()
    return product
