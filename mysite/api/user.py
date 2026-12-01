from fastapi import APIRouter, HTTPException, Depends
from mysite.database.model import User
from mysite.database.schema import UserCreateSchema, UserUpdateSchema, UserOutputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

user_router = APIRouter(prefix='/users', tags=['Users'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@user_router.post('/', response_model=UserOutputSchema)
async def create_user(user: UserCreateSchema, db: Session = Depends(get_db)):
    user_db = User(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db


@user_router.get('/', response_model=List[UserOutputSchema])
async def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()


@user_router.get('/{user_id}/', response_model=UserOutputSchema)
async def detail_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(User).filter(User.id == user_id).first()
    if not user_db:
        raise HTTPException(detail='Колдонуучу табылган жок', status_code=404)
    return user_db


@user_router.put('/{user_id}/', response_model=dict)
async def update_user(user_id: int, user: UserUpdateSchema, db: Session = Depends(get_db)):
    user_db = db.query(User).filter(User.id == user_id).first()
    if not user_db:
        raise HTTPException(detail='Колдонуучу табылган жок', status_code=404)

    for key, value in user.dict().items():
        setattr(user_db, key, value)

    db.commit()
    db.refresh(user_db)
    return {'message': 'Колдонуучу озгортулду'}


@user_router.delete('/{user_id}/', response_model=dict)
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(User).filter(User.id == user_id).first()
    if not user_db:
        raise HTTPException(detail='Колдонуучу табылган жок', status_code=404)

    db.delete(user_db)
    db.commit()
    return {'message': 'Колдонуучу өчүрүлдү'}