from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Lưu ý: database "product_db" phải được tạo thủ công trước (CREATE DATABASE product_db;)
# create_all() ở main.py chỉ tạo TABLE, không tạo DATABASE.
URL = "mysql+pymysql://root:21072007@localhost:3306/product_db"

engine = create_engine(URL)

Base = declarative_base()

LocalSession = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)

def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()
