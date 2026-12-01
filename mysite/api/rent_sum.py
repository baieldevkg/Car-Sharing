from fastapi import APIRouter, HTTPException, Depends
from mysite.database.model import RentSum
from mysite.database.schema import RentSumCreateSchema, RentSumUpdateSchema, RentSumOutputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

rent_sum_router = APIRouter(prefix='/rent_sums', tags=['RentSums'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@rent_sum_router.post('/', response_model=RentSumOutputSchema)
async def create_rent_sum(rent_sum: RentSumCreateSchema, db: Session = Depends(get_db)):
    rent_sum_db = RentSum(**rent_sum.dict())
    db.add(rent_sum_db)
    db.commit()
    db.refresh(rent_sum_db)
    return rent_sum_db


@rent_sum_router.get('/', response_model=List[RentSumOutputSchema])
async def list_rent_sums(db: Session = Depends(get_db)):
    return db.query(RentSum).all()


@rent_sum_router.get('/{rent_sum_id}/', response_model=RentSumOutputSchema)
async def detail_rent_sum(rent_sum_id: int, db: Session = Depends(get_db)):
    rent_sum_db = db.query(RentSum).filter(RentSum.id == rent_sum_id).first()
    if not rent_sum_db:
        raise HTTPException(detail='Эсеп табылган жок', status_code=404)
    return rent_sum_db


@rent_sum_router.put('/{rent_sum_id}/', response_model=dict)
async def update_rent_sum(rent_sum_id: int, rent_sum: RentSumUpdateSchema, db: Session = Depends(get_db)):
    rent_sum_db = db.query(RentSum).filter(RentSum.id == rent_sum_id).first()
    if not rent_sum_db:
        raise HTTPException(detail='Эсеп табылган жок', status_code=404)

    for key, value in rent_sum.dict().items():
        setattr(rent_sum_db, key, value)

    db.commit()
    db.refresh(rent_sum_db)
    return {'message': 'Эсеп озгортулду'}


@rent_sum_router.delete('/{rent_sum_id}/', response_model=dict)
async def delete_rent_sum(rent_sum_id: int, db: Session = Depends(get_db)):
    rent_sum_db = db.query(RentSum).filter(RentSum.id == rent_sum_id).first()
    if not rent_sum_db:
        raise HTTPException(detail='Эсеп табылган жок', status_code=404)

    db.delete(rent_sum_db)
    db.commit()
    return {'message': 'Эсеп өчүрүлдү'}