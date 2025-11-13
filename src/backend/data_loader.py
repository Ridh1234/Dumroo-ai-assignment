from __future__ import annotations
import pandas as pd
from typing import List, Dict, Any, Optional
from ..common.config import get_settings
from ..common.date_utils import phrase_to_range

settings = get_settings()

class StudentData:
    def __init__(self) -> None:
        self._df = pd.read_csv(settings.DATA_PATH)
        # Normalize columns
        self._df.rename(columns={"cls": "class"}, inplace=True, errors="ignore")
        # Parse dates
        for col in ["homework_due_date", "quiz_date", "upcoming_quiz_date"]:
            if col in self._df.columns:
                self._df[col] = pd.to_datetime(self._df[col], errors="coerce").dt.date

    @property
    def df(self) -> pd.DataFrame:
        return self._df.copy()

    def homework_pending(self, grade=None, cls=None, region=None) -> pd.DataFrame:
        df = self.df
        if grade is not None:
            df = df[df.grade == grade]
        if cls is not None:
            df = df[df["class"] == cls]
        if region is not None:
            df = df[df.region == region]
        return df[df.homework_submitted == False]

    def performance_window(self, start_date: Optional[str]=None, end_date: Optional[str]=None, grade=None, cls=None, region=None) -> pd.DataFrame:
        df = self.df
        if grade is not None:
            df = df[df.grade == grade]
        if cls is not None:
            df = df[df["class"] == cls]
        if region is not None:
            df = df[df.region == region]
        # Date handling
        start, end = None, None
        if start_date in ("last week", "this week", "next week"):
            start, end = phrase_to_range(start_date)
        elif start_date:
            try:
                start = pd.to_datetime(start_date).date()
            except Exception:
                start = None
        if end_date and end is None:
            try:
                end = pd.to_datetime(end_date).date()
            except Exception:
                end = None
        if start:
            if not end:
                end = df.quiz_date.max()
            df = df[(df.quiz_date >= start) & (df.quiz_date <= end)]
        return df[df.quiz_score > 0]

    def upcoming_quizzes(self, grade=None, cls=None, region=None, start_date: Optional[str]=None, end_date: Optional[str]=None) -> pd.DataFrame:
        df = self.df
        if grade is not None:
            df = df[df.grade == grade]
        if cls is not None:
            df = df[df["class"] == cls]
        if region is not None:
            df = df[df.region == region]
        df = df[df.upcoming_quiz_date.notna()]
        start, end = None, None
        if start_date in ("last week", "this week", "next week"):
            start, end = phrase_to_range(start_date)
        else:
            if start_date:
                try:
                    start = pd.to_datetime(start_date).date()
                except Exception:
                    start = None
            if end_date:
                try:
                    end = pd.to_datetime(end_date).date()
                except Exception:
                    end = None
        if start:
            df = df[df.upcoming_quiz_date >= start]
        if end:
            df = df[df.upcoming_quiz_date <= end]
        return df

    def generic_list(self, grade=None, cls=None, region=None, start_date: Optional[str]=None, end_date: Optional[str]=None) -> pd.DataFrame:
        df = self.df
        if grade is not None:
            df = df[df.grade == grade]
        if cls is not None:
            df = df[df["class"] == cls]
        if region is not None:
            df = df[df.region == region]
        # start_date/end_date are intentionally ignored in generic listing.
        return df

    def to_rows(self, df: pd.DataFrame) -> List[Dict[str, Any]]:
        return df.to_dict(orient="records")

data = StudentData()
