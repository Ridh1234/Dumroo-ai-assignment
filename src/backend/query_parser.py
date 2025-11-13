from __future__ import annotations
import json
import re
from typing import Optional, Dict, Any
from .models import ActionFilters
from ..llm.gemini_client import parse_query_with_llm
from ..common.config import get_settings

JSON_PATTERN = re.compile(r"\{.*?\}", re.DOTALL)

FALLBACK_KEYWORDS = {
    "homework_pending": ["haven't submitted", "not submitted", "pending homework", "missing homework"],
    "performance_window": ["performance", "scores", "results"],
    "upcoming_quizzes": ["upcoming quiz", "next quiz", "scheduled quiz", "quizzes scheduled"],
}


def keyword_intent(query: str) -> str:
    q = query.lower()
    for intent, kws in FALLBACK_KEYWORDS.items():
        if any(k in q for k in kws):
            return intent
    return "generic_list"


def extract_dates_phrase(query: str) -> Dict[str, Optional[str]]:
    q = query.lower()
    # Simple phrase detection
    if "last week" in q:
        return {"start_date": "last week", "end_date": "last week"}
    if "next week" in q:
        return {"start_date": "next week", "end_date": "next week"}
    return {"start_date": None, "end_date": None}


def safe_int(value: Any) -> Optional[int]:
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def parse_query(query: str, history: Optional[str] = "") -> ActionFilters:
    # Try LLM only if we have a plausible API key; otherwise fall back to keyword parser
    settings = get_settings()
    llm_raw = ""
    if settings.USE_LLM and settings.GEMINI_API_KEY and not settings.GEMINI_API_KEY.startswith("YOUR_"):
        try:
            llm_raw = parse_query_with_llm(query, history or "", timeout_seconds=settings.LLM_TIMEOUT_SECONDS)
        except Exception:
            llm_raw = ""
    json_match = JSON_PATTERN.search(llm_raw)
    data: Dict[str, Any] = {}
    if json_match:
        try:
            data = json.loads(json_match.group(0))
        except json.JSONDecodeError:
            data = {}
    # Fallbacks
    if not data.get("action"):
        data["action"] = keyword_intent(query)
    dates = extract_dates_phrase(query)
    for k, v in dates.items():
        data.setdefault(k, v)
    return ActionFilters(
        action=data.get("action", "generic_list"),
        grade=safe_int(data.get("grade")),
        cls=data.get("class"),
        region=data.get("region"),
        start_date=data.get("start_date"),
        end_date=data.get("end_date"),
    )
