from pydantic import BaseModel, Field
from datetime import datetime
from .model import RoleChoices


class UserCreateSchema(BaseModel):
    username: str = Field(min_length=1, max_length=100)
    phone_number: str = Field(min_length=1, max_length=20)
    role: RoleChoices = RoleChoices.client

class UserUpdateSchema(BaseModel):
    username: str = Field(min_length=1, max_length=100)
    phone_number: str = Field(min_length=1, max_length=20)
    role: RoleChoices

class UserOutputSchema(BaseModel):
    id: int
    username: str
    phone_number: str
    role: RoleChoices
    registered_date: datetime


class TaxiParkCreateSchema(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    city: str = Field(min_length=1, max_length=100)
    description: str
    owner_id: int

class TaxiParkUpdateSchema(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    city: str = Field(min_length=1, max_length=100)
    description: str

class TaxiParkOutputSchema(BaseModel):
    id: int
    name: str
    city: str
    description: str
    owner_id: int
    created_date: datetime


class CarCreateSchema(BaseModel):
    car_name: str = Field(min_length=1, max_length=100)
    car_make: str
    car_model: str
    car_number: str = Field(min_length=1, max_length=20)
    car_photo: str
    is_actual: bool = True
    description: str
    taxi_park_id: int

class CarUpdateSchema(BaseModel):
    car_name: str = Field(min_length=1, max_length=100)
    car_make: str
    car_model: str
    car_number: str = Field(min_length=1, max_length=20)
    car_photo: str
    is_actual: bool
    description: str

class CarOutputSchema(BaseModel):
    id: int
    car_name: str
    car_make: str
    car_model: str
    car_number: str
    car_photo: str
    is_actual: bool
    description: str
    taxi_park_id: int
    created_date: datetime


class OrderCreateSchema(BaseModel):
    order_number: str = Field(min_length=1, max_length=50)
    user_id: int
    car_id: int

class OrderOutputSchema(BaseModel):
    id: int
    order_number: str
    user_id: int
    car_id: int
    created_date: datetime


class RentSumCreateSchema(BaseModel):
    order_id: int
    photo: str
    total_sum: int = Field(gt=0)

class RentSumUpdateSchema(BaseModel):
    photo: str
    total_sum: int = Field(gt=0)

class RentSumOutputSchema(BaseModel):
    id: int
    order_id: int
    photo: str
    total_sum: int
    created_date: datetime

class OrderUpdateSchema(BaseModel):
    order_number: str = Field(min_length=1, max_length=50)
    car_id: int