from typing import Iterable, List
from sqlalchemy.orm import Session
from sqlalchemy import select, union_all
from sqlalchemy.sql import Alias
from app.models import Activity

def get_descendant_ids(db: Session, activity_id: int) -> List[int]:
    # Recursive CTE to collect all descendants (including self)
    base = select(Activity.id).where(Activity.id == activity_id).cte(name="act_tree", recursive=True)
    child = select(Activity.id).where(Activity.parent_id == base.c.id)
    act_tree = base.union_all(child)
    ids = [row[0] for row in db.execute(select(act_tree.c.id)).all()]
    return ids
