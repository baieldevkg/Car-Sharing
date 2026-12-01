from fastapi import FastAPI
from sqladmin import Admin
from mysite.database.db import engine
from .views import UserAdmin, TaxiParkAdmin, CarAdmin, OrderAdmin, RentSumAdmin


def setup_admin(car_app: FastAPI):
    admin = Admin(car_app, engine)
    admin.add_view(UserAdmin)
    admin.add_view(TaxiParkAdmin)
    admin.add_view(CarAdmin)
    admin.add_view(OrderAdmin)
    admin.add_view(RentSumAdmin)