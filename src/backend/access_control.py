from __future__ import annotations
from typing import List, Dict, Any
from .models import AdminUser, ActionFilters

class AccessDenied(Exception):
    pass

def enforce_scope(user: AdminUser, filters: ActionFilters) -> ActionFilters:
    # Override filters with user scope if provided, never allow expansion beyond scope.
    scope = user.scope
    if scope.grade is not None:
        filters.grade = scope.grade
    if scope.cls is not None:
        filters.cls = scope.cls
    if scope.region is not None:
        filters.region = scope.region
    return filters

def filter_rows_by_scope(user: AdminUser, rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    scope = user.scope
    def in_scope(r: Dict[str, Any]) -> bool:
        if scope.grade is not None and int(r.get("grade", -1)) != scope.grade:
            return False
        if scope.cls is not None and str(r.get("class")) != scope.cls:
            return False
        if scope.region is not None and str(r.get("region")) != scope.region:
            return False
        return True
    return [r for r in rows if in_scope(r)]
