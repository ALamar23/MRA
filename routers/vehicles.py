# routers/vehicles.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
import schemas, crud

router = APIRouter(prefix="/vehicles", tags=["vehicles"])


@router.post("/", response_model=schemas.Vehicle)
def add_vehicle(vehicle: schemas.VehicleCreate, db: Session = Depends(get_db)):
    # optionally: check user exists
    user = crud.get_user(db, vehicle.user_id)
    if not user:
        raise HTTPException(status_code=400, detail="User does not exist")
    return crud.create_vehicle(db, vehicle)


@router.get("/{vehicle_id}", response_model=schemas.Vehicle)
def get_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    db_vehicle = crud.get_vehicle(db, vehicle_id)
    if not db_vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return db_vehicle


@router.get("/by-user/{user_id}", response_model=list[schemas.Vehicle])
def get_user_vehicles(user_id: int, db: Session = Depends(get_db)):
    return crud.get_vehicles_by_user(db, user_id)


@router.delete("/{vehicle_id}")
def delete_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    ok = crud.delete_vehicle(db, vehicle_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return {"detail": "Vehicle deleted"}
