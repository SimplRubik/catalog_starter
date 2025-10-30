from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.api.deps import get_db, api_key_auth
from app.schemas.activity import ActivityOut
from app.schemas.organization import OrganizationOut
from app.models import Activity, Organization, OrganizationActivity
from app.services.activities import get_descendant_ids

router = APIRouter(prefix="/activities", tags=["activities"], dependencies=[Depends(api_key_auth)])

@router.get("", response_model=list[ActivityOut])
def list_activities(db: Session = Depends(get_db)):
    return db.execute(select(Activity)).scalars().all()

@router.get("/{activity_id}/organizations", response_model=list[OrganizationOut])
def orgs_by_activity(activity_id: int, deep: bool = True, db: Session = Depends(get_db)):
    if deep:
        ids = get_descendant_ids(db, activity_id)
    else:
        ids = [activity_id]
    stmt = select(Organization).join(OrganizationActivity, OrganizationActivity.organization_id == Organization.id)\
        .where(OrganizationActivity.activity_id.in_(ids))
    return db.execute(stmt).scalars().all()
