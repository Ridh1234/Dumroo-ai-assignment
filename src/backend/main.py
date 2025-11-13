from __future__ import annotations
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .models import QueryRequest, QueryResponse, ErrorResponse, ActionFilters
from .query_parser import parse_query
from .access_control import enforce_scope, filter_rows_by_scope
from .data_loader import data
from typing import Tuple, Any

CACHE: dict[Tuple[Any, ...], dict] = {}

app = FastAPI(title="Dumroo Admin AI Query API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

ACTION_TO_METHOD = {
    "homework_pending": data.homework_pending,
    "performance_window": data.performance_window,
    "upcoming_quizzes": data.upcoming_quizzes,
    "generic_list": data.generic_list,
}

@app.post("/query", response_model=QueryResponse, responses={400: {"model": ErrorResponse}})
def query_endpoint(body: QueryRequest):
    # Cache key based on query and user scope
    key = (body.query, body.user.scope.grade, body.user.scope.cls, body.user.scope.region)
    if key in CACHE:
        cached = CACHE[key]
        return QueryResponse(**cached)

    filters: ActionFilters = parse_query(body.query, history=str(body.history or ""))
    filters = enforce_scope(body.user, filters)
    method = ACTION_TO_METHOD.get(filters.action, data.generic_list)
    df = method(
        grade=filters.grade,
        cls=filters.cls,
        region=filters.region,
        start_date=filters.start_date,
        end_date=filters.end_date,
    )
    rows = data.to_rows(df)
    rows = filter_rows_by_scope(body.user, rows)
    # Normalize row value types for Pydantic serialization (ensure ints & ISO date strings)
    for r in rows:
        if "grade" in r and r["grade"] is not None:
            try:
                r["grade"] = int(r["grade"])  # pandas may give numpy types
            except Exception:
                pass
        if "quiz_score" in r and r["quiz_score"] is not None:
            try:
                r["quiz_score"] = int(r["quiz_score"])
            except Exception:
                pass
        for date_field in ["homework_due_date", "quiz_date", "upcoming_quiz_date"]:
            if date_field in r and r[date_field]:
                # Convert date/datetime to ISO string
                val = r[date_field]
                try:
                    if hasattr(val, 'isoformat'):
                        r[date_field] = val.isoformat()
                except Exception:
                    pass
    summary = f"Action={filters.action}, Returned {len(rows)} rows within scope." if rows else "No data found within scope."
    resp = QueryResponse(filters=filters, rows=rows, summary=summary)
    CACHE[key] = resp.dict()
    return resp

@app.get("/health")
def health():
    return {"status": "ok"}
