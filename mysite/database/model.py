from .db import Base
from sqlalchemy import String, Integer, ForeignKey, DateTime, Text, Boolean, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from typing import List
import enum


class RoleChoices(str, enum.Enum):
    owner = 'owner'
    client = 'client'
    manager = 'manager'


class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(100), unique=True)
    phone_number: Mapped[str] = mapped_column(String(20), unique=True)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), default=RoleChoices.client)
    registered_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    taxi_parks: Mapped[List['TaxiPark']] = relationship(back_populates='park_owner',
                                                        cascade='all, delete-orphan')
    orders: Mapped[List['Order']] = relationship(back_populates='order_user',
                                                 cascade='all, delete-orphan')


class TaxiPark(Base):
    __tablename__ = 'taxi_parks'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100))
    city: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(Text)
    owner_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete='CASCADE'))
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    park_owner: Mapped['User'] = relationship('User', back_populates='taxi_parks')
    cars: Mapped[List['Car']] = relationship(back_populates='car_park',
                                             cascade='all, delete-orphan')


class Car(Base):
    __tablename__ = 'cars'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    car_name: Mapped[str] = mapped_column(String(100))
    car_make: Mapped[str] = mapped_column(String(100))
    car_model: Mapped[str] = mapped_column(String(100))
    car_number: Mapped[str] = mapped_column(String(20), unique=True)
    car_photo: Mapped[str] = mapped_column(String)
    is_actual: Mapped[bool] = mapped_column(Boolean, default=True)
    description: Mapped[str] = mapped_column(Text)
    taxi_park_id: Mapped[int] = mapped_column(ForeignKey('taxi_parks.id', ondelete='CASCADE'))
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    car_park: Mapped['TaxiPark'] = relationship('TaxiPark', back_populates='cars')
    orders: Mapped[List['Order']] = relationship(back_populates='order_car',
                                                 cascade='all, delete-orphan')


class Order(Base):
    __tablename__ = 'orders'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    order_number: Mapped[str] = mapped_column(String(50), unique=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete='CASCADE'))
    car_id: Mapped[int] = mapped_column(ForeignKey('cars.id', ondelete='CASCADE'))
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    order_user: Mapped['User'] = relationship('User', back_populates='orders')
    order_car: Mapped['Car'] = relationship('Car', back_populates='orders')
    rent_sums: Mapped[List['RentSum']] = relationship(back_populates='rent_order',
                                                      cascade='all, delete-orphan')


class RentSum(Base):
    __tablename__ = 'rent_sums'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    order_id: Mapped[int] = mapped_column(ForeignKey('orders.id', ondelete='CASCADE'))
    photo: Mapped[str] = mapped_column(String, nullable=False)
    total_sum: Mapped[int] = mapped_column(Integer)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    rent_order: Mapped['Order'] = relationship('Order', back_populates='rent_sums')