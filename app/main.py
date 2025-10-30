from fastapi import FastAPI
from app.api.routers.organizations import router as org_router
from app.api.routers.buildings import router as bld_router
from app.api.routers.activities import router as act_router
from app.core.config import settings
from app.db.session import engine, SessionLocal
from app.models import *

app = FastAPI(title="Organization Catalog API", version="1.0.0")

app.include_router(org_router)
app.include_router(bld_router)
app.include_router(act_router)

# Optional: seed on startup if env flag set
@app.on_event("startup")
def maybe_seed():
    if not settings.seed_on_startup:
        return
    db = SessionLocal()
    try:
        # if any org exists -> skip
        if db.query(Organization).first():
            return

        # Activities (depth <= 3)
        a_food = Activity(name="Еда", parent_id=None)
        a_meat = Activity(name="Мясная продукция", parent=a_food)
        a_milk = Activity(name="Молочная продукция", parent=a_food)

        a_auto = Activity(name="Автомобили", parent_id=None)
        a_truck = Activity(name="Грузовые", parent=a_auto)
        a_car = Activity(name="Легковые", parent=a_auto)
        a_parts = Activity(name="Запчасти", parent=a_car)
        a_acc = Activity(name="Аксессуары", parent=a_car)

        b1 = Building(address="г. Москва, ул. Ленина 1, офис 3", latitude=55.7522, longitude=37.6156)
        b2 = Building(address="г. Москва, ул. Тверская 5", latitude=55.7650, longitude=37.6040)
        b3 = Building(address="г. Санкт-Петербург, Невский пр., 10", latitude=59.9343, longitude=30.3351)

        o1 = Organization(name="ООО Рога и Копыта", building=b1, activities=[a_food, a_milk])
        o1.phones = [Phone(number="2-222-222"), Phone(number="3-333-333")]

        o2 = Organization(name="ИП Мясной двор", building=b2, activities=[a_food, a_meat])
        o2.phones = [Phone(number="8-923-666-13-13")]

        o3 = Organization(name="АвтоМир", building=b3, activities=[a_auto, a_parts, a_acc])
        o3.phones = [Phone(number="8-800-555-35-35")]

        db.add_all([a_food, a_meat, a_milk, a_auto, a_truck, a_car, a_parts, a_acc, b1, b2, b3, o1, o2, o3])
        db.commit()
    finally:
        db.close()
