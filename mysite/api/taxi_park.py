from fastapi import APIRouter, HTTPException, Depends
from mysite.database.model import TaxiPark
from mysite.database.schema import TaxiParkCreateSchema, TaxiParkUpdateSchema, TaxiParkOutputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

taxi_park_router = APIRouter(prefix='/taxi_parks', tags=['TaxiParks'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@taxi_park_router.post('/', response_model=TaxiParkOutputSchema)
async def create_taxi_park(taxi_park: TaxiParkCreateSchema, db: Session = Depends(get_db)):
    taxi_park_db = TaxiPark(**taxi_park.dict())
    db.add(taxi_park_db)
    db.commit()
    db.refresh(taxi_park_db)
    return taxi_park_db


@taxi_park_router.get('/', response_model=List[TaxiParkOutputSchema])
async def list_taxi_parks(db: Session = Depends(get_db)):
    return db.query(TaxiPark).all()


@taxi_park_router.get('/{taxi_park_id}/', response_model=TaxiParkOutputSchema)
async def detail_taxi_park(taxi_park_id: int, db: Session = Depends(get_db)):
    taxi_park_db = db.query(TaxiPark).filter(TaxiPark.id == taxi_park_id).first()
    if not taxi_park_db:
        raise HTTPException(detail='Такси парк табылган жок', status_code=404)
    return taxi_park_db


@taxi_park_router.put('/{taxi_park_id}/', response_model=dict)
async def update_taxi_park(taxi_park_id: int, taxi_park: TaxiParkUpdateSchema, db: Session = Depends(get_db)):
    taxi_park_db = db.query(TaxiPark).filter(TaxiPark.id == taxi_park_id).first()
    if not taxi_park_db:
        raise HTTPException(detail='Такси парк табылган жок', status_code=404)

    for key, value in taxi_park.dict().items():
        setattr(taxi_park_db, key, value)

    db.commit()
    db.refresh(taxi_park_db)
    return {'message': 'Такси парк озгортулду'}


@taxi_park_router.delete('/{taxi_park_id}/', response_model=dict)
async def delete_taxi_park(taxi_park_id: int, db: Session = Depends(get_db)):
    taxi_park_db = db.query(TaxiPark).filter(TaxiPark.id == taxi_park_id).first()
    if not taxi_park_db:
        raise HTTPException(detail='Такси парк табылган жок', status_code=404)

    db.delete(taxi_park_db)
    db.commit()
    return {'message': 'Такси парк өчүрүлдү'}