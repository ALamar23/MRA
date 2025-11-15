# models.py
from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(120), unique=True, index=True, nullable=False)
    password = Column(String(128), nullable=False)  # plain for now (class project)
    name = Column(String(100), nullable=True)

    vehicles = relationship("Vehicle", back_populates="owner")


class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)  # vehicleID
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    make = Column(String(50), nullable=False)
    model = Column(String(50), nullable=False)
    year = Column(Integer, nullable=False)
    vin = Column(String(50), nullable=False)
    license_plate = Column(String(20), nullable=False)

    owner = relationship("User", back_populates="vehicles")
    maintenance_records = relationship(
        "MaintenanceRecord",
        back_populates="vehicle",
        cascade="all, delete-orphan",
    )


class MaintenanceRecord(Base):
    __tablename__ = "maintenance_records"

    id = Column(Integer, primary_key=True, index=True)  # recordID
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False)
    service_type = Column(String(50), nullable=False)      # maintenance / repair / cosmetic
    service_date = Column(Date, nullable=False)
    mileage = Column(Integer, nullable=True)
    cost = Column(Float, nullable=True)
    notes = Column(String(500), nullable=True)
    next_service_date = Column(Date, nullable=True)

    vehicle = relationship("Vehicle", back_populates="maintenance_records")
