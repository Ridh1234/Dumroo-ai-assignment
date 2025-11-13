from src.backend.access_control import enforce_scope, filter_rows_by_scope
from src.backend.models import AdminUser, AdminScope, ActionFilters


def make_user(grade=8, cls="A", region="East"):
    return AdminUser(admin_id="u1", name="Alice", scope=AdminScope(grade=grade, **{"class": cls}, region=region))


def test_enforce_scope_overrides_filters():
    user = make_user()
    filters = ActionFilters(action="generic_list", grade=None, **{"class": None}, region=None)
    out = enforce_scope(user, filters)
    assert out.grade == 8 and out.cls == "A" and out.region == "East"


def test_filter_rows_by_scope():
    user = make_user()
    rows = [
        {"grade": 8, "class": "A", "region": "East"},
        {"grade": 9, "class": "A", "region": "East"},
    ]
    scoped = filter_rows_by_scope(user, rows)
    assert len(scoped) == 1
