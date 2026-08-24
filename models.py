from sqlalchemy import Boolean, Column, Integer, String
from sqlalchemy.orm import declarative_base
from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, Integer, String, ForeignKey

Base = declarative_base()


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    description = Column(String(1000), nullable=True)
    priority = Column(String(20), nullable=False)
    status = Column(String(20), nullable=False, default="OPEN")
    resolved = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    created_by = Column(
    Integer,
    ForeignKey("users.id"),
    nullable=True
)

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)