from __future__ import annotations
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from ..common.config import get_settings
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FuturesTimeoutError

settings = get_settings()

_system = (
    "You are a data query parser for a school admin panel. "
    "Given a natural language question, extract a small JSON with intent and filters. "
    "Actions: homework_pending | performance_window | upcoming_quizzes | generic_list. "
    "Fields: grade (int), class (string), region (string), start_date (YYYY-MM-DD), end_date (YYYY-MM-DD). "
    "If dates like 'last week' or 'next week' are mentioned, leave them as phrases; do not guess dates. "
    "Return only JSON."
)

prompt = ChatPromptTemplate.from_messages([
    ("system", _system),
    ("human", "Question: {question}\nHistory (optional): {history}")
])

def _get_model() -> ChatGoogleGenerativeAI:
    # Pass the key explicitly to avoid relying on environment variable name differences
    return ChatGoogleGenerativeAI(
        model=settings.MODEL_NAME,
        google_api_key=settings.GEMINI_API_KEY,
        temperature=0.0,
    )


def parse_query_with_llm(question: str, history: str = "", timeout_seconds: int | None = None) -> str:
    model = _get_model()
    chain = prompt | model

    def _run():
        resp = chain.invoke({"question": question, "history": history})
        return resp.content

    if timeout_seconds and timeout_seconds > 0:
        with ThreadPoolExecutor(max_workers=1) as ex:
            fut = ex.submit(_run)
            try:
                return fut.result(timeout=timeout_seconds)
            except FuturesTimeoutError:
                return ""
    # No timeout specified
    return _run()
