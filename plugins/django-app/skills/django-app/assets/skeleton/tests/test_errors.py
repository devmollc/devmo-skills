from django.db import OperationalError
from django.test import RequestFactory

from config import views


def test_the_error_page_needs_no_database():
    """No django_db mark, so any query fails the test: the database may be what broke."""
    response = views.server_error(RequestFactory().get("/"))
    assert response.status_code == 500
    assert b"Something went wrong" in response.content
    assert b"style=" not in response.content  # the CSP blocks inline styles


def test_the_health_check_says_so_when_the_database_is_down(client, monkeypatch):
    def down(*args, **kwargs):
        raise OperationalError("connection refused")

    monkeypatch.setattr("django.db.backends.base.base.BaseDatabaseWrapper.ensure_connection", down)
    response = client.get("/ht/")
    assert (response.status_code, response.content) == (503, b"unhealthy")
