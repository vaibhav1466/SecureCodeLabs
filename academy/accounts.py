from django import forms
from django.contrib.auth.forms import SetPasswordForm
from django.contrib.auth.models import User
from django.core import signing
from django.core.mail import send_mail
from django.db import IntegrityError, transaction
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.debug import sensitive_post_parameters
from django.views.decorators.http import require_http_methods


class Signup(forms.Form):
    email = forms.EmailField(max_length=150)

    def clean_email(self):
        return self.cleaned_data["email"].lower()


@sensitive_post_parameters()
@require_http_methods(["GET", "POST"])
def signup(request):
    form = Signup(request.POST if request.method == "POST" else None)
    if form.is_valid():
        user = User(email=form.cleaned_data["email"])
        user.set_unusable_password()
        user.username = user.email
        user.is_active = False
        try:
            with transaction.atomic():
                user.save()
        except IntegrityError:
            user = User.objects.get(username=user.email)
        if (
            not user.is_active
            and not user.has_usable_password()
            and not user.is_staff
            and not user.is_superuser
        ):
            token = signing.dumps([user.pk, user.email], salt="signup")
            link = request.build_absolute_uri(reverse("verify", args=[token]))
            send_mail(
                "Confirm SecureCodeLabs",
                f"Confirm your registration within one hour. If you did not register, ignore this email.\n{link}",
                None,
                [user.email],
            )
        return render(
            request,
            "message.html",
            {
                "title": "Check your inbox",
                "body": "Eligible addresses receive a confirmation link. Local development prints mail to the server console.",
            },
        )
    return render(request, "form.html", {"form": form, "title": "Create account"})


@require_http_methods(["GET", "POST"])
@sensitive_post_parameters()
def verify(request, token):
    try:
        pk, email = signing.loads(token, salt="signup", max_age=3600)
    except signing.BadSignature:
        return render(
            request, "message.html", {"title": "Link expired or invalid"}, status=400
        )
    user = User.objects.filter(
        pk=pk,
        email=email,
        is_active=False,
        is_staff=False,
        is_superuser=False,
        password__startswith="!",
    )
    if request.method == "POST":
        form = Activation(user.first(), data=request.POST)
        if form.is_valid() and user.update(
            is_active=True, password=form.save(commit=False).password
        ):
            return redirect("login")
    else:
        form = Activation(user=user.first())
    return render(
        request,
        "form.html",
        {
            "form": form,
            "title": "Confirm your email",
            "body": "Set your final password to activate your account.",
        },
    )


class Activation(SetPasswordForm):
    def clean(self):
        data = super().clean()
        if not self.user:
            raise forms.ValidationError("Invalid or already used link")

        return data
