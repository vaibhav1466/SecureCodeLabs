import json
from difflib import ndiff
from urllib.parse import urlencode

from django import forms
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods, require_POST

from .content import catalog, grade
from .discovery import ORDER, organize, stats
from .discovery import resume as suggested
from .models import Attempt, Certificate, Workspace
from .pedagogy import MODES
from .progress import index
from .review import RUBRIC, changed_files, observations, options, self_review


def library(request, page="Labs"):
    labs, courses = index(request.user)
    series = organize(labs.values())
    rows = list(labs.values())
    if (
        page in ("Dashboard", "Notebook", "Reports", "Certificates", "Bookmarks")
        and not request.user.is_authenticated
    ):
        return redirect("login")
    if page == "API reference":
        rows = [b for b in rows if b.get("api")]
    if page in MODES:
        rows = [b for b in rows if b["mode"] == page]
    for b in rows:
        b["snippet_code"] = b.get("snippet_source", b["reference_code"])
    personal = {}
    if request.user.is_authenticated:
        work = {w.lab: w for w in Workspace.objects.filter(user=request.user)}
        for b in rows:
            b["work"] = work.get(b["ref"])
        if page == "Bookmarks":
            rows = [
                b for b in rows if b["work"] and (b["work"].saved or b["work"].snippet)
            ]
        personal = {
            "reports": Attempt.objects.filter(user=request.user).order_by("-created")[
                :100
            ],
            "certificates": Certificate.objects.filter(user=request.user),
        }
    if page == "Dashboard":
        revised = set(
            Attempt.objects.filter(
                user=request.user, review__has_key="self_review"
            ).values_list("lab", flat=True)
        )
    done = [b for b in rows if b["done"]]
    return render(
        request,
        "library.html",
        dict(
            page=page,
            modes=sorted({b["mode"] for b in rows}),
            topics=sorted({b["topic"] for b in rows}),
            frameworks=sorted({b["framework"] for b in rows}),
            revise=[b for b in rows if b["done"] and b["ref"] not in revised]
            if page == "Dashboard"
            else [],
            labs=rows,
            courses=courses,
            languages=sorted({b["language"] for b in rows}),
            done=len(done),
            xp=100 * len(done),
            breakdown=[
                (
                    field,
                    [
                        (
                            value,
                            sum(b["done"] for b in rows if b[field] == value),
                            sum(b[field] == value for b in rows),
                        )
                        for value in sorted(
                            {b[field] for b in rows},
                            key=ORDER.index if field == "level" else None,
                        )
                    ],
                )
                for field in ("language", "level")
            ]
            if page == "Dashboard"
            else [],
            badges=sorted({b["language"] for b in done}),
            resume=suggested(request.user, rows) if page == "Dashboard" else None,
            active=[
                stats(group)
                for group in series.values()
                if any(b["done"] for b in group)
            ]
            if page == "Dashboard"
            else [],
            **personal,
        ),
    )


class Review(forms.Form):
    verdict = forms.ChoiceField(
        required=False,
        choices=[
            ("", "Select a conclusion"),
            ("satisfies", "Meets the requirement"),
            ("change", "Propose a change"),
            ("uncertain", "More context needed"),
        ],
    )

    boundary = forms.CharField(
        max_length=500, required=False, label="Boundary and assumptions"
    )
    recommendation = forms.CharField(
        max_length=1200, required=False, label="Maintenance recommendation"
    )
    retest = forms.ChoiceField(
        choices=[
            ("planned", "Planned"),
            ("reviewed", "Reviewed on paper"),
            ("pending", "Needs mentor review"),
        ],
        required=False,
        label="Verification status",
    )
    rationale = forms.CharField(
        max_length=3000,
        widget=forms.Textarea(attrs={"rows": 3}),
        label="Explain the behavior and your conclusion",
        strip=True,
    )
    evidence = forms.CharField(max_length=180, required=False, label="File and lines")
    verification = forms.CharField(
        max_length=3000,
        required=False,
        widget=forms.Textarea(attrs={"rows": 2}),
        label="Regression criteria",
    )
    proposal = forms.CharField(
        max_length=50000, required=False, widget=forms.HiddenInput, strip=False
    )


@login_required
@require_http_methods(["GET", "POST"])
def lab(request, slug):
    labs, courses = index(request.user)
    if slug not in labs:
        raise Http404
    series = organize(labs.values())
    b = labs[slug]
    course_name = request.GET.get("course")
    course_query = ""
    if course_name:
        course = next((c for c in courses if c["name"] == course_name), None)
        if not course or b not in course["steps"]:
            raise Http404
        ordered = [step["id"] for step in course["steps"]]
        course_query = "?" + urlencode({"course": course_name})
    else:
        ordered = [step["id"] for step in series[b["url"]]]
    return_path = request.path + course_query
    entry = next(iter(b["files"]))
    offered = options(b, request.user.pk)
    owner = dict(user=request.user, lab=b["ref"])
    work = Workspace.objects.filter(**owner).first()
    form = Review(request.POST if request.POST.get("action") == "submit" else None)
    if b["mode"] == "Assessment":
        for field, label in (
            ("summary", "Executive summary"),
            ("scope", "Scope and limitations"),
            ("counterpoint", "Evaluate the reviewer’s assumption"),
        ):
            form.fields[field] = forms.CharField(
                label=label, max_length=1400, widget=forms.Textarea(attrs={"rows": 2})
            )
        for field in ("boundary", "recommendation", "verification", "verdict"):
            form.fields[field].required = True
    if b["mode"] == "Regression design":
        form.fields["verification"].label = "Expected normal and boundary outcomes"
        form.fields["verification"].required = True

    if b.get("position"):
        form.fields["verification"].required = True
    if citation := b.get("citation"):
        form.fields["source_file"] = forms.ChoiceField(
            label="Original file",
            choices=[("", "Select a file"), *((name, name) for name in b["files"])],
        )
        form.fields["source_line"] = forms.IntegerField(
            label="Original line", min_value=1
        )
    obs = observations(request, b)
    choices = []
    changes = {}
    latest = Attempt.objects.filter(**owner).order_by("-pk").first()
    error = ""
    if request.method == "POST":
        if request.POST.get("version") != b["version"]:
            return HttpResponse("Reload this updated exercise.", status=409)
        action = request.POST.get("action")
        if action == "submit":
            submitted = request.POST.getlist("choice")
            choices = [offered.get(token, "invalid") for token in submitted]
            try:
                score = grade(b, choices)
            except ValueError:
                error = "Choose at least one listed answer."
            form.is_valid()
            try:
                changes = changed_files(request.POST.get("proposal", ""), b)
            except forms.ValidationError as exc:
                form.add_error("proposal", exc)
            if b["mode"] == "Secure implementation" and not changes:
                form.add_error("proposal", "Edit the starter file before submitting.")
            if b["mode"] in (
                "Pull request",
                "Repository walkthrough",
                "Patch study",
                "False-positive review",
                "Control evidence",
                "Secure implementation",
            ) and not form.cleaned_data.get("verdict"):
                form.add_error("verdict", "Select a conclusion for this review.")
            valid = obs.is_valid()
            entries = (
                [
                    {k: v for k, v in x.items() if k != "DELETE"}
                    for x in obs.cleaned_data
                    if x and not x.get("DELETE")
                ]
                if valid
                else []
            )
            if b["mode"] in ("Repository walkthrough", "Assessment") and not entries:
                error = "Record at least one observation about a control."
            if form.is_valid() and valid and not error:
                form.cleaned_data["rubric_version"] = "2"
                if b["mode"] == "Secure implementation":
                    matches = set(changes) == {entry} and changes[entry].strip() in [
                        v.strip()
                        for v in [b["reference_code"], *b.get("alternatives", [])]
                    ]
                    form.cleaned_data["static_match"] = matches
                    score = round(score * 0.75) + 25 * matches
                if citation:
                    matches = (
                        form.cleaned_data["source_file"] == citation["file"]
                        and form.cleaned_data["source_line"] == citation["line"]
                    )
                    form.cleaned_data["citation_match"] = matches
                    score = round(score * 0.85) + 15 * matches
                form.cleaned_data.update(
                    observations=entries,
                    requirement=b["requirement"],
                    statements=[b["choices"][int(i)] for i in sorted(set(choices))],
                )
                Attempt.objects.create(
                    **owner, answers=choices, review=form.cleaned_data, score=score
                )
                return redirect(return_path + "#feedback")
        elif action == "revision":
            if not latest or request.POST.get("attempt") != str(latest.pk):
                return HttpResponse(status=409)
            try:
                review = self_review(request.POST)
            except forms.ValidationError as exc:
                return HttpResponse(exc.messages[0], status=400)
            latest.review["self_review"] = review
            latest.save(update_fields=["review"])
            return redirect(return_path + "#revision")
        elif action in ("note", "hint", "save"):
            with transaction.atomic():
                work, _ = Workspace.objects.select_for_update().get_or_create(**owner)
                if action == "note":
                    work.notes = request.POST.get("notes", "")[:10000]
                elif action == "hint":
                    work.hints = min(3, work.hints + 1)
                else:
                    work.saved = not work.saved
                work.save()
            return redirect(return_path + "#" + action)
        else:
            return HttpResponse(status=400)
    if latest and not form.is_bound and "observations" in latest.review:
        changes = (
            changed_files(latest.review.get("proposal", ""), b)
            if latest.review.get("proposal", "").startswith("{")
            else {}
        )
    selected = set(map(str, latest.answers)) if latest else set()
    related = labs.get(b["related"])
    pos = ordered.index(slug)
    return render(
        request,
        "lab.html",
        dict(
            b=b,
            obs=obs,
            options=[
                (token, b["choices"][int(i)], i in choices)
                for token, i in offered.items()
            ],
            diff=[
                (line[0], line[2:])
                for line in ndiff(
                    b["files"][entry].splitlines(), b["reference_code"].splitlines()
                )
                if line[0] != "?"
            ]
            if latest
            else [],
            total=len(ordered),
            course_name=course_name,
            course_query=course_query,
            step=pos + 1,
            changes=changes,
            entry=entry,
            original=b["files"][entry],
            related=related,
            rubric=RUBRIC,
            languages=b["translations"]
            if "translations" in b and settings.PREVIEW
            else {
                k: v
                for k, v in b.get("translations", {}).items()
                if v["status"] == "APPROVED"
            },
            form=form,
            error=error,
            work=work,
            hints=b["hints"][: work.hints if work else 0],
            latest=latest,
            feedback=[
                (choice, i in b["key"], str(i) in selected)
                for i, choice in enumerate(b["choices"])
            ]
            if latest
            else [],
            prev=ordered[pos - 1] if pos else None,
            next=ordered[pos + 1] if pos + 1 < len(ordered) else None,
        ),
    )


@login_required
def report(request, pk, fmt):
    obj = get_object_or_404(Attempt, user=request.user, pk=pk)
    data = {
        "Method": "Static reading and structured self-assessment",
        "Requirement": obj.review.get("requirement", ""),
        "Selected statements": obj.review.get("statements", []),
        "Scope": obj.lab,
        "Executive summary": obj.review.get("summary", ""),
        "Scope limitations": obj.review.get("scope", ""),
        "Review of assumption": obj.review.get("counterpoint", ""),
        "Reviewer reasoning": obj.review["rationale"],
        "Boundary and assumptions": obj.review.get("boundary", ""),
        "Maintenance recommendation": obj.review.get("recommendation", ""),
        "Verification status": obj.review.get("retest") or "Unspecified",
        "Location": obj.review["evidence"],
        "Citation file": obj.review.get("source_file", ""),
        "Citation line": obj.review.get("source_line", ""),
        "Verification": obj.review["verification"],
        "Proposed text": obj.review["proposal"],
        "Conclusion": obj.review.get("verdict", ""),
        "Observations": obj.review.get("observations", []),
        "Learner self-assessment": obj.review.get("self_review", {}),
        "Structured score": obj.score,
        "Rubric version": obj.review.get("rubric_version", "1"),
        "Static reference match": obj.review.get("static_match", "Not assessed"),
        "Recorded UTC": obj.created.isoformat(),
        "Limitations": "Educational assessment only. Written work requires review. Code was never executed. No independent audit.",
    }
    if fmt == "json":
        return download(JsonResponse(data), pk, fmt)
    data = {
        k: json.dumps(v, ensure_ascii=False, indent=2)
        if isinstance(v, (dict, list))
        else v
        for k, v in data.items()
    }
    if fmt == "md":
        content = "# Educational review\n" + "".join(
            f"\n## {k}\n\n"
            + "\n".join("    " + line for line in str(v).splitlines())
            + "\n"
            for k, v in data.items()
        )
        response = HttpResponse(content, content_type="text/plain; charset=utf-8")
    elif fmt == "html":
        return render(request, "report.html", {"data": data, "pk": pk})
    else:
        raise Http404
    return download(response, pk, fmt)


def download(response, pk, fmt):
    response["Content-Disposition"] = f'attachment; filename="review-{pk}.{fmt}"'
    return response


@login_required
@require_POST
def issue(request):
    name = request.POST.get("path")
    display = request.POST.get("display", "").strip()
    if (
        not display
        or len(display) > 60
        or not any(c["name"] == name and c["complete"] for c in index(request.user)[1])
    ):
        return HttpResponse(status=400)
    Certificate.objects.get_or_create(
        path=name,
        user=request.user,
        defaults={
            "display": display,
            "curriculum": [
                b["ref"]
                for c in index(request.user)[1]
                if c["name"] == name
                for b in c["steps"]
            ],
        },
    )
    return redirect("/certificates/")


@login_required
@require_POST
def revoke(request, pk):
    get_object_or_404(Certificate, user=request.user, pk=pk).delete()
    return redirect("/certificates/")


def certificate(request, pk):
    return render(
        request, "certificate.html", {"record": get_object_or_404(Certificate, pk=pk)}
    )


def api(request):
    rows = [
        {
            k: b[k]
            for k in (
                "id",
                "title",
                "language",
                "framework",
                "topic",
                "minutes",
                "level",
                "version",
                "status",
            )
        }
        for b in catalog()[0].values()
        if request.GET.get("language", b["language"]) == b["language"]
    ]
    from django.core.paginator import Paginator

    page = Paginator(rows, 25).get_page(request.GET.get("page"))
    return JsonResponse(
        {"page": page.number, "total": len(rows), "results": list(page)}
    )


def health(request):
    from django.db import connection

    with connection.cursor() as cur:
        cur.execute("SELECT 1")
    catalog()
    return JsonResponse({"status": "ok"})


@login_required
@require_POST
def mark(request, slug, kind):
    b = catalog()[0].get(slug)
    if not b or kind not in ("snippet", "checked"):
        raise Http404
    if request.POST.get("version") != b["version"]:
        return HttpResponse(status=409)
    with transaction.atomic():
        w, _ = Workspace.objects.select_for_update().get_or_create(
            user=request.user, lab=b["ref"]
        )
        setattr(w, kind, request.POST.get("enabled") == "1")
        w.save()
    return redirect(
        "/snippets/#" + slug if kind == "snippet" else "/checklists/#" + slug
    )


@login_required
def checklist_export(request):
    checked = set(
        Workspace.objects.filter(user=request.user, checked=True).values_list(
            "lab", flat=True
        )
    )
    rows = [
        {"version": b["ref"], "requirement": b["requirement"], "check": b["test"]}
        for b in catalog()[0].values()
        if b["ref"] in checked
    ]
    response = JsonResponse({"completed": rows})
    response["Content-Disposition"] = 'attachment; filename="checklist.json"'
    return response


@login_required
def skills(request):
    from .progress import skill_snapshot

    dimensions, count = skill_snapshot(request.user)
    labs, _ = index(request.user)
    completed = [b for b in labs.values() if b["done"]]
    activities = {
        "Multi-file review": sum(len(b["files"]) > 1 for b in completed),
        "Implementation practice": sum(
            b["mode"] == "Secure implementation" for b in completed
        ),
        "Reporting assessments": sum(b["mode"] == "Assessment" for b in completed),
        "Frameworks and runtimes encountered": len({b["framework"] for b in completed}),
    }
    return render(
        request,
        "skills.html",
        dict(
            page="Skill matrix",
            tracks=[stats(group) for group in organize(labs.values()).values()],
            dimensions=dimensions,
            count=count,
            activities=activities,
        ),
    )
