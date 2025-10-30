from typing import Optional, List
from app.schemas.common import ORMBase

class ActivityOut(ORMBase):
    id: int
    name: str
    parent_id: int | None = None

class ActivityTreeNode(ActivityOut):
    children: List["ActivityTreeNode"] = []  # will be resolved with update_forward_refs
