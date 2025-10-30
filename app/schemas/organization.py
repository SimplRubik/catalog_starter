from typing import List
from app.schemas.common import ORMBase
from app.schemas.building import BuildingOut
from app.schemas.activity import ActivityOut

class PhoneOut(ORMBase):
    id: int
    number: str

class OrganizationOut(ORMBase):
    id: int
    name: str
    building: BuildingOut
    phones: List[PhoneOut]
    activities: List[ActivityOut]
