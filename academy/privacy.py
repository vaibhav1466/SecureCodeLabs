from django import forms
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import redirect, render
from django.views.decorators.debug import sensitive_post_parameters
from django.views.decorators.http import require_http_methods


class Erase(forms.Form):
    password = forms.CharField(max_length=256, widget=forms.PasswordInput)
    confirm = forms.BooleanField(
        label="Permanently delete my learner account, submissions, notes and verification links"
    )


@login_required
@sensitive_post_parameters()
@require_http_methods(["GET", "POST"])
def account(request):
    form = Erase(request.POST if request.method == "POST" else None)
    if form.is_valid():
        if request.user.is_staff or request.user.is_superuser:
            form.add_error(None, "Staff accounts must be retired by the operator.")
        elif not request.user.check_password(form.cleaned_data["password"]):
            form.add_error("password", "Incorrect password")
        else:
            with transaction.atomic():
                user = request.user
                logout(request)
                user.delete()
            return redirect("/")
    return render(request, "account.html", {"form": form})
