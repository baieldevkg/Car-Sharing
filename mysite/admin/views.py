from sqladmin import ModelView
from mysite.database.model import User, TaxiPark, Car, Order, RentSum


class UserAdmin(ModelView, model=User):
    column_list = [User.id, User.username, User.phone_number, User.role, User.registered_date]


class TaxiParkAdmin(ModelView, model=TaxiPark):
    column_list = [TaxiPark.id, TaxiPark.name, TaxiPark.city, TaxiPark.owner_id, TaxiPark.created_date]


class CarAdmin(ModelView, model=Car):
    column_list = [Car.id, Car.car_name, Car.car_make, Car.car_model, Car.car_number,
                   Car.is_actual, Car.taxi_park_id, Car.created_date]


class OrderAdmin(ModelView, model=Order):
    column_list = [Order.id, Order.order_number, Order.user_id, Order.car_id, Order.created_date]


class RentSumAdmin(ModelView, model=RentSum):
    column_list = [RentSum.id, RentSum.order_id, RentSum.total_sum, RentSum.created_date]