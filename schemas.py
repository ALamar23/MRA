# schemas.py
from datetime import date
from pydantic import BaseModel, EmailStr
from typing import Optional, List


# ---------- USERS ----------

class UserBase(BaseModel):
    email: EmailStr
    name: Optional[str] = None


class UserCreate(UserBase):
    password: str


class User(UserBase):
    id: int

    class Config:
        orm_mode = True


# ---------- VEHICLES ----------

class VehicleBase(BaseModel):
    make: str
    model: str
    year: int
    vin: str
    license_plate: str


class VehicleCreate(VehicleBase):
    user_id: int  # link to owner


class Vehicle(VehicleBase):
    id: int
    user_id: int

    class Config:
        orm_mode = True


# ---------- MAINTENANCE RECORDS ----------

class MaintenanceRecordBase(BaseModel):
    vehicle_id: int
    service_type: str
    service_date: date
    mileage: Optional[int] = None
    cost: Optional[float] = None
    notes: Optional[str] = None
    next_service_date: Optional[date] = None


class MaintenanceRecordCreate(MaintenanceRecordBase):
    pass


class MaintenanceRecordUpdate(BaseModel):
    service_type: Optional[str] = None
    service_date: Optional[date] = None
    mileage: Optional[int] = None
    cost: Optional[float] = None
    notes: Optional[str] = None
    next_service_date: Optional[date] = None


class MaintenanceRecord(MaintenanceRecordBase):
    id: int

    class Config:
        orm_mode = True


