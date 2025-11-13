from src.backend.query_parser import parse_query


def test_keyword_fallback_homework():
    f = parse_query("Which students haven't submitted their homework yet?")
    assert f.action == "homework_pending"


def test_keyword_fallback_upcoming():
    f = parse_query("List all upcoming quizzes scheduled for next week")
    assert f.action == "upcoming_quizzes"
