from fastapi import FastAPI
from app.database import Base, engine
from app.routers import product

app = FastAPI()

# Chỉ tạo TABLE trong database đã tồn tại (product_db phải được tạo thủ công trước)
Base.metadata.create_all(engine)

app.include_router(product.router)


@app.get('/')
def start():
    return {
        "message": "Server đang hoạt động"
    }
