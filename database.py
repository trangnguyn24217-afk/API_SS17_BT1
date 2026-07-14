from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Bước 1: Tạo URL kết nối tới database
# Đổi thông tin user/password/host/port/tên_database cho đúng với môi trường của bạn
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:Son2006@127.0.0.1:3306/supply_chain_db"

# Bước 2: Tạo engine - cầu nối giữa SQLAlchemy và database thật
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Bước 3: Tạo SessionLocal - factory để tạo các phiên làm việc (session) với DB
SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

# Bước 4: Tạo Base - lớp cha để các Model kế thừa, dùng để SQLAlchemy nhận diện bảng
Base = declarative_base()


# Bước 5: Hàm dependency cung cấp session cho từng thao tác
def get_database():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
