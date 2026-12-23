import time
from datetime import timedelta

from django.conf import settings
from django.db.models import F
from django.http import HttpResponse
from django.utils import timezone
from django.utils.crypto import salted_hmac

from .models import Window


class Policy:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        auth = request.path.startswith(("/accounts/", "/admin/login"))
        if request.method == "POST":
            ip = request.META.get(
                "HTTP_X_REAL_IP"
                if getattr(settings, "SECURE_PROXY_SSL_HEADER", None)
                else "REMOTE_ADDR",
                "",
            )
            key = salted_hmac(
                "limit", f"{auth}/{ip}/{int(time.time()) // 60}", algorithm="sha256"
            ).hexdigest()
            Window.objects.get_or_create(
                key=key, defaults={"expires": timezone.now() + timedelta(minutes=2)}
            )
            if not Window.objects.filter(pk=key, count__lt=10 if auth else 90).update(
                count=F("count") + 1
            ):
                return HttpResponse("Please retry next minute.", status=429)
        response = self.get_response(request)
        response["Content-Security-Policy"] = (
            "default-src 'self'; style-src 'self' 'unsafe-inline'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'"
        )
        response["Cache-Control"] = "private, no-store"
        response["Referrer-Policy"] = "same-origin"
        return response
