import re

from allauth.account.models import EmailAddress
from django.core import mail
from django.core.mail import send_mail
from django.test import override_settings
import pytest

from accounts.models import QueuedEmail
from config.tasks import send_email_task

LOCMEM = {"BACKEND": "django.core.mail.backends.locmem.EmailBackend"}


@pytest.mark.django_db
@override_settings(
    MAILERS={"default": {"BACKEND": "config.email_backends.ProcrastinateEmailBackend"}, "transport": LOCMEM}
)
def test_queued_mail_keeps_its_contents_out_of_the_job(monkeypatch):
    jobs = []
    monkeypatch.setattr(send_email_task, "defer", lambda **kwargs: jobs.append(kwargs))
    send_mail("Reset", "https://example.com/reset/SECRET", None, ["ana@example.com"])
    (job,) = jobs
    assert "SECRET" not in str(job)  # the queue logs and stores job arguments
    send_email_task(**job)
    assert "SECRET" in mail.outbox[0].body
    assert not QueuedEmail.objects.exists()

@pytest.mark.django_db
def test_sign_up_mail_names_us_and_its_link_works(client, mailoutbox):
    """django.contrib.sites would have it come from "example.com"."""
    password = "correct-horse-battery"
    client.post("/accounts/signup/", {"email": "ana@example.org", "password1": password, "password2": password})
    (message,) = mailoutbox
    assert "example.com" not in message.subject + message.body
    path = re.search(r"https?://[^/\s]+(/accounts/confirm-email/\S+)", message.body)[1]
    assert b"ana@example.org" in client.get(path).content
    client.post(path)
    assert client.login(email="ana@example.org", password=password)
    assert EmailAddress.objects.get(email="ana@example.org").verified
