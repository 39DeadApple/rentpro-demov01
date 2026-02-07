
from sqlalchemy import Column, Integer, String
from .db import Base

class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)
    brand = Column(String, nullable=False)
    model = Column(String, nullable=False)
    plate = Column(String, unique=True, nullable=False)
    status = Column(String, default="available")
