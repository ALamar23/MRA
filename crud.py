# crud.py
from sqlalchemy.orm import Session

import models, schemas


# ---------- USERS ----------

def create_user(db: Session, user: schemas.UserCreate) -> models.User:
    db_user = models.User(
        email=user.email,
        password=user.password,  # hash later if you want
        name=user.name,
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


# ---------- VEHICLES ----------

def create_vehicle(db: Session, vehicle: schemas.VehicleCreate) -> models.Vehicle:
    db_vehicle = models.Vehicle(
        user_id=vehicle.user_id,
        make=vehicle.make,
        model=vehicle.model,
        year=vehicle.year,
        vin=vehicle.vin,
        license_plate=vehicle.license_plate,
    )
    db.add(db_vehicle)
    db.commit()
    db.refresh(db_vehicle)
    return db_vehicle


def get_vehicle(db: Session, vehicle_id: int):
    return db.query(models.Vehicle).filter(models.Vehicle.id == vehicle_id).first()


def get_vehicles_by_user(db: Session, user_id: int):
    return db.query(models.Vehicle).filter(models.Vehicle.user_id == user_id).all()


def delete_vehicle(db: Session, vehicle_id: int) -> bool:
    vehicle = get_vehicle(db, vehicle_id)
    if not vehicle:
        return False
    db.delete(vehicle)
    db.commit()
    return True


# ---------- MAINTENANCE RECORDS ----------

def create_record(db: Session, record: schemas.MaintenanceRecordCreate) -> models.MaintenanceRecord:
    db_record = models.MaintenanceRecord(
        vehicle_id=record.vehicle_id,
        service_type=record.service_type,
        service_date=record.service_date,
        mileage=record.mileage,
        cost=record.cost,
        notes=record.notes,
        next_service_date=record.next_service_date,
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record


def get_record(db: Session, record_id: int):
    return db.query(models.MaintenanceRecord).filter(models.MaintenanceRecord.id == record_id).first()


def get_records_by_vehicle(db: Session, vehicle_id: int):
    return (
        db.query(models.MaintenanceRecord)
        .filter(models.MaintenanceRecord.vehicle_id == vehicle_id)
        .order_by(models.MaintenanceRecord.service_date.desc())
        .all()
    )


def update_record(db: Session, record_id: int, update: schemas.MaintenanceRecordUpdate):
    db_record = get_record(db, record_id)
    if not db_record:
        return None

    update_data = update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_record, key, value)

    db.commit()
    db.refresh(db_record)
    return db_record


def delete_record(db: Session, record_id: int) -> bool:
    db_record = get_record(db, record_id)
    if not db_record:
        return False
    db.delete(db_record)
    db.commit()
    return True
