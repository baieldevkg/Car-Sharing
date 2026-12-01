from fastapi import APIRouter, HTTPException, Depends
from mysite.database.model import Order
from mysite.database.schema import OrderCreateSchema, OrderUpdateSchema, OrderOutputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

order_router = APIRouter(prefix='/orders', tags=['Orders'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@order_router.post('/', response_model=OrderOutputSchema)
async def create_order(order: OrderCreateSchema, db: Session = Depends(get_db)):
    order_db = Order(**order.dict())
    db.add(order_db)
    db.commit()
    db.refresh(order_db)
    return order_db


@order_router.get('/', response_model=List[OrderOutputSchema])
async def list_orders(db: Session = Depends(get_db)):
    return db.query(Order).all()


@order_router.get('/{order_id}/', response_model=OrderOutputSchema)
async def detail_order(order_id: int, db: Session = Depends(get_db)):
    order_db = db.query(Order).filter(Order.id == order_id).first()
    if not order_db:
        raise HTTPException(detail='Заказ табылган жок', status_code=404)
    return order_db


@order_router.put('/{order_id}/', response_model=dict)
async def update_order(order_id: int, order: OrderUpdateSchema, db: Session = Depends(get_db)):
    order_db = db.query(Order).filter(Order.id == order_id).first()
    if not order_db:
        raise HTTPException(detail='Заказ табылган жок', status_code=404)

    for key, value in order.dict().items():
        setattr(order_db, key, value)

    db.commit()
    db.refresh(order_db)
    return {'message': 'Заказ озгортулду'}


@order_router.delete('/{order_id}/', response_model=dict)
async def delete_order(order_id: int, db: Session = Depends(get_db)):
    order_db = db.query(Order).filter(Order.id == order_id).first()
    if not order_db:
        raise HTTPException(detail='Заказ табылган жок', status_code=404)

    db.delete(order_db)
    db.commit()
    return {'message': 'Заказ өчүрүлдү'}