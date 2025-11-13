from __future__ import annotations
from typing import List, Optional, Literal, Dict, Any
from pydantic import BaseModel, Field

# Role and scope models
class AdminScope(BaseModel):
    grade: Optional[int] = None
    cls: Optional[str] = Field(default=None, alias="class")
    region: Optional[str] = None

class AdminUser(BaseModel):
    admin_id: str
    name: str
    role: Literal["admin"] = "admin"
    scope: AdminScope

# Query and parsing models
class QueryRequest(BaseModel):
    user: AdminUser
    query: str
    history: Optional[List[Dict[str, Any]]] = None

class ActionFilters(BaseModel):
    action: Literal[
        "homework_pending",
        "performance_window",
        "upcoming_quizzes",
        "generic_list",
    ]
    grade: Optional[int] = None
    cls: Optional[str] = Field(default=None, alias="class")
    region: Optional[str] = None
    start_date: Optional[str] = None  # ISO date
    end_date: Optional[str] = None    # ISO date

class QueryResponse(BaseModel):
    filters: ActionFilters
    rows: List[Dict[str, Any]]
    summary: str

class ErrorResponse(BaseModel):
    error: str

