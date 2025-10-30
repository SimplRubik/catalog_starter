from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import select
from app.api.deps import get_db, api_key_auth
from app.schemas.building import BuildingOut
from app.schemas.organization import OrganizationOut
from app.models import Building, Organization

router = APIRouter(prefix="/buildings", tags=["buildings"], dependencies=[Depends(api_key_auth)])

@router.get("", response_model=list[BuildingOut])
def list_buildings(db: Session = Depends(get_db), limit: int = Query(100, ge=1, le=500), offset: int = Query(0, ge=0)):
    stmt = select(Building).limit(limit).offset(offset)
    return db.execute(stmt).scalars().all()

@router.get("/{building_id}/organizations", response_model=list[OrganizationOut])
def list_orgs_in_building(building_id: int, db: Session = Depends(get_db)):
    stmt = select(Organization).options(joinedload(Organization.building), joinedload(Organization.phones), joinedload(Organization.activities))\
        .where(Organization.building_id == building_id)
    return db.execute(stmt).scalars().all()
