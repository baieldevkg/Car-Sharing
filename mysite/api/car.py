from fastapi import APIRouter, HTTPException, Depends
from mysite.database.model import Car
from mysite.database.schema import CarCreateSchema, CarUpdateSchema, CarOutputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

car_router = APIRouter(prefix='/cars', tags=['Cars'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@car_router.post('/', response_model=CarOutputSchema)
async def create_car(car: CarCreateSchema, db: Session = Depends(get_db)):
    car_db = Car(**car.dict())
    db.add(car_db)
    db.commit()
    db.refresh(car_db)
    return car_db


@car_router.get('/', response_model=List[CarOutputSchema])
async def list_cars(db: Session = Depends(get_db)):
    return db.query(Car).all()


@car_router.get('/{car_id}/', response_model=CarOutputSchema)
async def detail_car(car_id: int, db: Session = Depends(get_db)):
    car_db = db.query(Car).filter(Car.id == car_id).first()
    if not car_db:
        raise HTTPException(detail='Машина табылган жок', status_code=404)
    return car_db


@car_router.put('/{car_id}/', response_model=dict)
async def update_car(car_id: int, car: CarUpdateSchema, db: Session = Depends(get_db)):
    car_db = db.query(Car).filter(Car.id == car_id).first()
    if not car_db:
        raise HTTPException(detail='Машина табылган жок', status_code=404)

    for key, value in car.dict().items():
        setattr(car_db, key, value)

    db.commit()
    db.refresh(car_db)
    return {'message': 'Машина озгортулду'}


@car_router.delete('/{car_id}/', response_model=dict)
async def delete_car(car_id: int, db: Session = Depends(get_db)):
    car_db = db.query(Car).filter(Car.id == car_id).first()
    if not car_db:
        raise HTTPException(detail='Машина табылган жок', status_code=404)

    db.delete(car_db)
    db.commit()
    return {'message': 'Машина өчүрүлдү'}