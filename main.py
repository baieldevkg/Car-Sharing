from fastapi import FastAPI
import uvicorn
from mysite.admin.setup import setup_admin
from mysite.api import user, taxi_park, car, order, rent_sum


car_sharing = FastAPI()
car_sharing.include_router(user.user_router)
car_sharing.include_router(taxi_park.taxi_park_router)
car_sharing.include_router(car.car_router)
car_sharing.include_router(order.order_router)
car_sharing.include_router(rent_sum.rent_sum_router)

setup_admin(car_sharing)


if __name__ == '__main__':
    uvicorn.run(car_sharing, host='127.0.0.1', port=8001)