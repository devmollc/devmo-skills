import logging

from django.conf import settings
from django.db import connection
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import resolve_url
from django.template.loader import render_to_string
from django.urls import NoReverseMatch, reverse
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.csrf import csrf_failure as default_csrf_failure

logger = logging.getLogger(__name__)


def health_check(request):
    """200 if the database answers, 503 if not. Used by Docker, Traefik and deploy verification."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
    except Exception:
        # Log, don't return: psycopg errors carry host and role names.
        logger.exception("health check failed")
        return HttpResponse("unhealthy", status=503, content_type="text/plain")
    return HttpResponse("ok", content_type="text/plain")


def server_error(request):
    """500 page with the Sentry event id, so the page can offer the feedback widget."""
    try:
        from sentry_sdk import last_event_id

        event_id = last_event_id()
    except ImportError:
        event_id = None
    # Without the request: what every page is given (who is signed in, their tenant) may be what just failed.
    return HttpResponse(render_to_string("errors/500.html", {"sentry_event_id": event_id}), status=500)


def _login_paths():
    paths = {resolve_url(settings.LOGIN_URL)}
    try:
        paths.add(reverse("admin:login"))
    except NoReverseMatch:
        pass
    return paths


def csrf_failure(request, reason=""):
    """CSRF_FAILURE_VIEW: forgive a login form that was submitted twice.

    A password manager's autofill plus Enter (or a login tab left open after signing in
    elsewhere) posts the form again after the first POST signed the user in and rotated
    the CSRF token, so the second POST 403s although they are signed in. Send them on
    instead. Anonymous requests and every other path still get the normal 403, so a
    forged cross-site login is still refused.
    """
    if request.method == "POST" and request.user.is_authenticated and request.path in _login_paths():
        next_url = request.POST.get("next") or request.GET.get("next") or ""
        if not url_has_allowed_host_and_scheme(
            next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()
        ):
            next_url = resolve_url(settings.LOGIN_REDIRECT_URL)
        return HttpResponseRedirect(next_url)
    return default_csrf_failure(request, reason=reason)
