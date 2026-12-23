"""Public reference notes, independent of the private answer key."""

from collections import defaultdict

from django.conf import settings
from django.shortcuts import render

from .content import catalog

LANGUAGES = {
    "Python": "Indentation defines blocks. Follow a name from function arguments to a return or exception. A with block binds cleanup to scope. In a decorated function, inspect what wraps the call before assuming when it finishes.",
    "JavaScript": "Values move through properties and function arguments. An async function returns a promise. Identify who awaits it, which browser object consumes the value, and when an asynchronous operation can stop.",
    "TypeScript": "Types describe intended values at compile time. An unknown value must be narrowed before use. Trace the emitted JavaScript operations separately from annotations, especially where objects cross an interface.",
    "PHP": "Functions accept arrays and streams as well as scalar values. Strict comparison distinguishes a false return from a numeric one. Mark which calls throw and who owns the stream after a function returns.",
    "Java": "A record stores components through a constructor. A final reference can still point to a mutable object. Trace object ownership, copy behavior and dependencies such as clocks through the constructor and methods.",
    "Go": "Read the function signature first. A reader often returns data and an error together. Check which component owns close, how byte limits apply and where the error is handled.",
    "C#": "A lambda such as options => ... configures a service. Fluent calls chain requirements. Separate registration at startup from enforcement when an HTTP endpoint runs.",
}
FRAMEWORKS = [
    (
        "Django 5.2",
        "Middleware wraps the view. A session must be available before authentication populates request.user. The response passes back through middleware in reverse order. Check the response a user actually receives, including early returns.",
        "QuerySet filters bind values. Template autoescaping supports HTML text, while other contexts require their own serializers. Neither selects which rows a principal may read.",
        "https://docs.djangoproject.com/en/5.2/topics/security/",
        "reading-journal",
    ),
    (
        "Flask",
        "The request context exposes form and query data during a request. Select expected fields and configure request-size limits in the application and web server.",
        "Jinja autoescaping depends on the template context. Cookie settings govern browser transport, while application policy governs the action.",
        "https://flask.palletsprojects.com/en/stable/web-security/",
        "",
    ),
    (
        "FastAPI",
        "A dependency can resolve the caller and require a permission before the handler runs. Track the returned value into the service call.",
        "A typed request model validates shape. Permission to act on a particular object still requires a decision using the principal and the object.",
        "https://fastapi.tiangolo.com/tutorial/dependencies/",
        "",
    ),
    (
        "Express",
        "Middleware runs in registration order. A guard can end a response or call next to continue. Read the router mount and the route together.",
        "Write down which requests reach each middleware. A parser supplies data to the handler, while domain validation remains the handler’s responsibility.",
        "https://expressjs.com/en/guide/using-middleware.html",
        "",
    ),
    (
        "Next.js",
        "Server code can prepare a minimal data object for a client component. Treat serialized props as visible to the browser.",
        "Place authorization at the data access boundary and check server actions individually. Client visibility rules alone do not enforce a server permission.",
        "https://nextjs.org/docs/app/guides/data-security",
        "public-card",
    ),
    (
        "Laravel 12",
        "Route middleware resolves request context. A policy decides whether the user can perform an operation on a model. Validation rules constrain field shapes.",
        "Pass only intended, validated fields onward. Check the policy for the particular record even when validation succeeds.",
        "https://laravel.com/docs/12.x/authorization",
        "",
    ),
    (
        "Spring Security",
        "The servlet filter chain selects security processing for a request. Authentication establishes the principal and authorization evaluates access rules.",
        "Identify the matching SecurityFilterChain first. Document service-level decisions separately for calls originating outside HTTP.",
        "https://docs.spring.io/spring-security/reference/servlet/architecture.html",
        "",
    ),
    (
        "ASP.NET Core 10",
        "Register named policies with the authorization service. Attach the policy to the endpoint. A principal must satisfy each required condition.",
        "Claims depend on issuer configuration. Global permissions and record-specific decisions have different inputs.",
        "https://learn.microsoft.com/en-us/aspnet/core/security/authorization/policies?view=aspnetcore-10.0",
        "collection-policy",
    ),
    (
        "Go net/http",
        "Wrap a request body before consuming it. MaxBytesReader bounds reads and reports an error when input exceeds the limit.",
        "Reads may return both a prefix and an error. Specify whether partial bytes are usable. Configure time and concurrency budgets independently.",
        "https://pkg.go.dev/net/http#MaxBytesReader",
        "preview-reader",
    ),
]


def guide(request, page):
    items = catalog()[0]
    groups = defaultdict(list)
    for b in items.values():
        key = b["language"] if page == "Languages" else b["topic"]
        groups[key].append(b)
    sections = [
        (key, LANGUAGES.get(key, "") if page == "Languages" else "", rows)
        for key, rows in sorted(groups.items())
    ]
    return render(
        request,
        "guides.html",
        dict(
            page=page,
            sections=sections,
            frameworks=FRAMEWORKS,
            items=items,
            preview=settings.PREVIEW,
        ),
    )
