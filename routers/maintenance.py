# routers/maintenance.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
import schemas, crud

router = APIRouter(prefix="/records", tags=["maintenance"])


@router.post("/", response_model=schemas.MaintenanceRecord)
def add_record(record: schemas.MaintenanceRecordCreate, db: Session = Depends(get_db)):
    vehicle = crud.get_vehicle(db, record.vehicle_id)
    if not vehicle:
        raise HTTPException(status_code=400, detail="Vehicle does not exist")
    return crud.create_record(db, record)


@router.get("/{record_id}", response_model=schemas.MaintenanceRecord)
def get_record(record_id: int, db: Session = Depends(get_db)):
    db_record = crud.get_record(db, record_id)
    if not db_record:
        raise HTTPException(status_code=404, detail="Record not found")
    return db_record


@router.get("/by-vehicle/{vehicle_id}", response_model=list[schemas.MaintenanceRecord])
def get_history(vehicle_id: int, db: Session = Depends(get_db)):
    return crud.get_records_by_vehicle(db, vehicle_id)


@router.put("/{record_id}", response_model=schemas.MaintenanceRecord)
def update_record(
    record_id: int,
    update: schemas.MaintenanceRecordUpdate,
    db: Session = Depends(get_db),
):
    updated = crud.update_record(db, record_id, update)
    if not updated:
        raise HTTPException(status_code=404, detail="Record not found")
    return updated


@router.delete("/{record_id}")
def delete_record(record_id: int, db: Session = Depends(get_db)):
    ok = crud.delete_record(db, record_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Record not found")
    return {"detail": "Record deleted"}
