from app.schemas.common import ORMBase

class BuildingOut(ORMBase):
    id: int
    address: str
    latitude: float
    longitude: float
