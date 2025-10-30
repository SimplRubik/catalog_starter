from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import select, func, or_
from app.api.deps import get_db, api_key_auth
from app.schemas.organization import OrganizationOut
from app.models import Organization, Building, Activity, Phone, OrganizationActivity
from app.services.geo import haversine_km, bbox
from app.services.activities import get_descendant_ids

router = APIRouter(prefix="/organizations", tags=["organizations"], dependencies=[Depends(api_key_auth)])

@router.get("/{org_id}", response_model=OrganizationOut)
def get_org(org_id: int, db: Session = Depends(get_db)):
    org = db.execute(
        select(Organization).options(
            joinedload(Organization.building),
            joinedload(Organization.phones),
            joinedload(Organization.activities)
        ).where(Organization.id == org_id)
    ).scalar_one_or_none()
    if not org:
        raise HTTPException(404, "Organization not found")
    return org

@router.get("", response_model=list[OrganizationOut])
def list_orgs(
    db: Session = Depends(get_db),
    building_id: int | None = None,
    activity_id: int | None = None,
    activity_name: str | None = None,
    q: str | None = None,
    near_lat: float | None = None,
    near_lon: float | None = None,
    radius_km: float = 1.0,
    bbox_lat1: float | None = None,
    bbox_lon1: float | None = None,
    bbox_lat2: float | None = None,
    bbox_lon2: float | None = None,
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
):
    stmt = select(Organization).options(
        joinedload(Organization.building),
        joinedload(Organization.phones),
        joinedload(Organization.activities)
    )

    if building_id:
        stmt = stmt.where(Organization.building_id == building_id)

    if activity_id or activity_name:
        if activity_name and not activity_id:
            aid = db.execute(select(Activity.id).where(func.lower(Activity.name) == func.lower(activity_name))).scalar_one_or_none()
            if not aid:
                return []
            activity_id = aid
        ids = get_descendant_ids(db, activity_id)  # include subtree
        stmt = stmt.join(OrganizationActivity, OrganizationActivity.organization_id == Organization.id)\
                   .where(OrganizationActivity.activity_id.in_(ids))

    if q:
        stmt = stmt.where(func.lower(Organization.name).like(f"%{q.lower()}%"))

    if near_lat is not None and near_lon is not None and radius_km is not None:
        lat1, lon1, lat2, lon2 = bbox(near_lat, near_lon, radius_km)
        stmt = stmt.join(Building, Building.id == Organization.building_id)\
                   .where(Building.latitude.between(lat1, lat2), Building.longitude.between(lon1, lon2))
        # client-side precise filter after bbox
        orgs = db.execute(stmt).scalars().all()
        res = [o for o in orgs if haversine_km(near_lat, near_lon, o.building.latitude, o.building.longitude) <= radius_km]
        return res[offset: offset+limit]

    if all(v is not None for v in [bbox_lat1, bbox_lon1, bbox_lat2, bbox_lon2]):
        stmt = stmt.join(Building, Building.id == Organization.building_id)\
                   .where(Building.latitude.between(min(bbox_lat1, bbox_lat2), max(bbox_lat1, bbox_lat2)))\
                   .where(Building.longitude.between(min(bbox_lon1, bbox_lon2), max(bbox_lon1, bbox_lon2)))

    stmt = stmt.limit(limit).offset(offset)
    return db.execute(stmt).scalars().all()
