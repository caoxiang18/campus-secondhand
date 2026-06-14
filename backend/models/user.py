from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String

from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    username = Column(String(50), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)

    phone = Column(String(20), nullable=True)
    email = Column(String(100), nullable=True)
    avatar = Column(String(255), nullable=True)

    role = Column(String(20), nullable=False, default="user")
    status = Column(String(20), nullable=False, default="normal")

    created_at = Column(DateTime, default=datetime.utcnow)