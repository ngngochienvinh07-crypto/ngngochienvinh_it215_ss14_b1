from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.product import CreateProduct
from app.services.product import (
    create_product_service,
    get_all_products_service,
    get_product_service,
    update_product_service,
    delete_product_service
)

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("")
def get_all_products(db: Session = Depends(get_db)):
    products = get_all_products_service(db)
    return {
        "message": "Lấy danh sách sản phẩm thành công",
        "data": products
    }


@router.get("/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = get_product_service(db, product_id)
    if product is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Không tìm thấy sản phẩm")
    return {
        "message": "Lấy sản phẩm theo id thành công",
        "data": product
    }


@router.post("", status_code=status.HTTP_201_CREATED)
def create_product(new_product: CreateProduct, db: Session = Depends(get_db)):
    product = create_product_service(db, new_product)
    return {
        "message": "Thêm sản phẩm thành công",
        "data": product
    }


@router.put("/{product_id}")
def update_product(product_id: int, update_product: CreateProduct, db: Session = Depends(get_db)):
    product = update_product_service(db, product_id, update_product)
    if product is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Không tìm thấy sản phẩm")
    return {
        "message": "Cập nhật sản phẩm thành công",
        "data": product
    }


@router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = delete_product_service(db, product_id)
    if product is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Không tìm thấy sản phẩm")
    return {
        "message": "Xóa sản phẩm thành công",
        "data": product
    }
