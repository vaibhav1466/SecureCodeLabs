from django.contrib import admin
from django.contrib.auth import views as auth
from django.urls import include, path

from academy import accounts, discovery, guides, privacy, views

urlpatterns = [
    path("accounts/profile/", privacy.account),
    path("mark/<slug:slug>/<slug:kind>/", views.mark),
    path("checklists/export/", views.checklist_export),
    path("admin/", admin.site.urls),
    path("accounts/signup/", accounts.signup, name="signup"),
    path("accounts/verify/<str:token>/", accounts.verify, name="verify"),
    path(
        "accounts/login/",
        auth.LoginView.as_view(
            template_name="form.html", extra_context={"title": "Sign in"}
        ),
        name="login",
    ),
    path("accounts/", include("django.contrib.auth.urls")),
    path("", views.library),
    path("false-positives/", views.library, {"page": "False-positive review"}),
    path("skills/", views.skills),
    path("apis/", views.library, {"page": "API reference"}),
    path("paths/", discovery.discover),
    path("coverage/", discovery.discover, {"page": "Coverage matrix"}),
    path("continue/", discovery.discover, {"page": "Continue"}),
    path("learn/<slug:lang>/", discovery.discover),
    path("learn/<slug:lang>/<slug:topic>/", discovery.discover),
    path("labs/<slug:slug>/", views.lab, name="lab"),
    path("reports/<int:pk>.<str:fmt>", views.report),
    path("issue/", views.issue),
    path("revoke/<uuid:pk>/", views.revoke),
    path("verify/<uuid:pk>/", views.certificate),
    path("api/v1/labs/", views.api),
    path("api/v1/health/", views.health),
] + [
    path(page.lower() + "/", views.library, {"page": page})
    for page in (
        "Snippets",
        "Checklists",
        "Dashboard",
        "Notebook",
        "Reports",
        "Certificates",
        "Bookmarks",
        "About",
    )
]

urlpatterns += [
    path(name.lower() + "/", guides.guide, {"page": name})
    for name in ("Learn", "Languages", "Frameworks", "Topics", "Compare")
]
urlpatterns += [
    path(route + "/", views.library, {"page": mode})
    for route, mode in (
        ("pull-requests", "Pull request"),
        ("repository", "Repository walkthrough"),
        ("patches", "Patch study"),
        ("assessments", "Assessment"),
        ("evidence", "Control evidence"),
    )
]
