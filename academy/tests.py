import secrets

from django.contrib.auth.models import User
from django.core import mail
from django.test import Client, TestCase, override_settings

from .content import catalog, grade, validate
from .models import Attempt, Certificate, Workspace
from .review import selections


class Journey(TestCase):
    def setUp(self):
        self.u = User.objects.create_user("learner")
        self.client.force_login(self.u)
        self.items, self.paths = catalog()
        self.b = self.items["display-name"]
        self.url = "/labs/display-name/"
        self.post = {
            "action": "submit",
            "version": "1.0.0",
            "choice": selections(self.b, self.u),
            "rationale": "literal text",
        }

    def test_content(self):
        for b in self.items.values():
            self.assertEqual(grade(b, list(map(str, b["key"]))), 100)
            with self.assertRaises(ValueError):
                validate(dict(b, line=999999))
        self.assertEqual(grade(self.b, ["0"]), 50)
        self.assertLess(grade(self.b, ["0", "1", "2"]), 100)

    def test_private(self):
        self.assertNotContains(self.client.get(self.url), self.b["explanation"])
        self.assertNotContains(self.client.get("/snippets/"), self.b["explanation"])
        self.assertNotContains(self.client.get("/api/v1/labs/"), '"key"')
        self.assertEqual(self.client.post(self.url, self.post).status_code, 302)
        self.assertContains(self.client.get(self.url), self.b["explanation"])
        self.client.post(
            self.url, {"action": "note", "version": "1.0.0", "notes": "private note"}
        )
        self.client.force_login(User.objects.create_user("other"))
        self.assertNotContains(self.client.get(self.url), "private note")
        self.assertNotContains(self.client.get(self.url), self.b["explanation"])
        self.assertNotContains(self.client.get("/snippets/"), self.b["explanation"])
        self.assertEqual(
            self.client.get(f"/reports/{Attempt.objects.get().pk}.json").status_code,
            404,
        )
        self.assertEqual(self.client.get("/admin/").status_code, 302)

    def test_export(self):
        self.client.post(
            self.url, dict(self.post, rationale="<strong>example</strong>")
        )
        path = f"/reports/{Attempt.objects.get().pk}."
        self.assertContains(self.client.get(path + "html"), "&lt;strong&gt;")
        self.assertIn("Limitations", self.client.get(path + "json").json())
        self.assertContains(self.client.get(path + "md"), "Educational review")

    def test_certificate(self):
        form = {"path": "Foundations", "display": "Reader"}
        self.assertEqual(self.client.post("/issue/", form).status_code, 400)
        for slug in self.paths["Foundations"]:
            b = self.items[slug]
            self.client.post(
                f"/labs/{slug}/",
                dict(
                    self.post,
                    choice=selections(b, self.u),
                    verification="Boundary case",
                ),
            )
        self.assertEqual(self.client.post("/issue/", form).status_code, 302)
        pk = Certificate.objects.get().pk
        self.assertContains(Client().get(f"/verify/{pk}/"), "Reader")
        self.client.post(f"/revoke/{pk}/")
        self.assertEqual(Client().get(f"/verify/{pk}/").status_code, 404)

    def test_access(self):
        other = Client(enforce_csrf_checks=True)
        other.force_login(self.u)
        self.assertEqual(other.post(self.url, self.post).status_code, 403)
        self.assertEqual(Client().get(self.url).status_code, 302)
        for i in range(4):
            self.client.post(self.url, dict(self.post, action="hint"))
        self.assertEqual(Workspace.objects.get().hints, 3)
        self.client.post(self.url, dict(self.post, choice=["20"]))
        self.assertFalse(Attempt.objects.exists())

    def test_registration(self):
        self.client.logout()
        email = "reader@example.invalid"
        password = secrets.token_urlsafe(24)
        self.client.post("/accounts/signup/", {"email": email})
        link = mail.outbox[-1].body.split()[-1]
        self.assertFalse(User.objects.get(email=email).is_active)
        self.client.post(link, dict(new_password1=password, new_password2=password))
        self.assertTrue(User.objects.get(email=email).is_active)
        self.assertEqual(
            self.client.post(
                "/accounts/login/", dict(username=email, password=password)
            ).status_code,
            302,
        )
        self.client.post("/accounts/logout/")
        self.assertEqual(self.client.get(self.url).status_code, 302)
        self.client.post("/accounts/password_reset/", {"email": email})
        self.assertEqual(len(mail.outbox), 2)
        link = mail.outbox[-1].body.strip()
        reset = self.client.get(link).url
        changed = secrets.token_urlsafe(24)
        self.client.post(reset, dict(new_password1=changed, new_password2=changed))
        self.assertTrue(self.client.login(username=email, password=changed))

    def test_rate(self):
        for _ in range(10):
            self.client.post("/accounts/login/")
        self.assertEqual(self.client.post("/accounts/login/").status_code, 429)

    def test_pages(self):
        for path in (
            "",
            "paths",
            "reports",
            "notebook",
            "certificates",
            "bookmarks",
            "dashboard",
            "about",
            "checklists",
            "snippets",
            "api/v1/health",
        ):
            self.assertEqual(
                self.client.get("/" + path + ("/" if path else "")).status_code, 200
            )

    def test_no_drafts(self):
        with override_settings(PREVIEW=False):
            catalog.cache_clear()
            try:
                self.assertFalse(
                    any(b["status"] == "DRAFT" for b in catalog()[0].values())
                )
            finally:
                catalog.cache_clear()

    def test_checklists(self):
        for kind in ("checked", "snippet"):
            res = self.client.post(
                f"/mark/display-name/{kind}/", {"version": "1.0.0", "enabled": "1"}
            )
            self.assertEqual(res.status_code, 302)
        self.assertContains(self.client.get("/bookmarks/"), "Render a profile name")
        self.assertEqual(
            len(self.client.get("/checklists/export/").json()["completed"]), 1
        )
        self.client.force_login(User.objects.create_user("second"))
        self.assertFalse(self.client.get("/checklists/export/").json()["completed"])

    def test_expired_session(self):
        from django.contrib.sessions.models import Session
        from django.utils.timezone import now

        Session.objects.update(expire_date=now())
        self.assertEqual(self.client.get(self.url).status_code, 302)

    def test_all_lessons(self):
        for n, (key, b) in enumerate(self.items.items(), 1):
            # Simulate separate clients to keep this catalogue traversal independent of the per-IP rate window.
            self.client.defaults["REMOTE_ADDR"] = f"2001:db8::{n:x}"
            path = f"/labs/{key}/"
            self.assertContains(self.client.get(path), b["title"])
            submission = dict(
                self.post,
                version=b["version"],
                choice=selections(b, self.u),
                verdict="satisfies",
            )
            if c := b.get("citation"):
                submission.update(source_file=c["file"], source_line=c["line"])
            if b["mode"] == "Secure implementation":
                import json

                submission["proposal"] = json.dumps(
                    {next(iter(b["files"])): b["reference_code"]}
                )
            if b["mode"] == "Regression design" or b.get("position"):
                submission["verification"] = "Normal and boundary outcomes"
            if b["mode"] == "Assessment":
                submission.update(
                    summary="Scope checked",
                    scope="Static fixture",
                    counterpoint="Count only",
                    boundary="Server",
                    recommendation="Keep scope",
                    verification="Check empty team",
                )
            if b["mode"] in ("Repository walkthrough", "Assessment"):
                submission.update(observation_data(b))
            res = self.client.post(
                path,
                submission,
                follow=True,
            )
            self.assertContains(res, "100/100")
            self.assertContains(res, b["reference"])
        self.assertEqual(Attempt.objects.count(), len(self.items))

    def test_stale_version(self):
        self.assertEqual(
            self.client.post(self.url, dict(self.post, version="old")).status_code, 409
        )
        self.assertFalse(Attempt.objects.exists())

    def test_erasure(self):
        password = secrets.token_urlsafe(24)
        self.u.set_password(password)
        self.u.save()
        self.client.force_login(self.u)
        self.client.post(self.url, self.post)
        self.client.post("/accounts/profile/", {"confirm": "on", "password": "wrong"})
        self.assertTrue(Attempt.objects.exists())
        self.client.post("/accounts/profile/", {"confirm": "on", "password": password})
        self.assertFalse(Attempt.objects.exists())
        self.assertFalse(User.objects.filter(pk=self.u.pk).exists())


def observation_data(b):
    entry = next(iter(b["files"]))
    data = {
        "obs-TOTAL_FORMS": "1",
        "obs-INITIAL_FORMS": "0",
        "obs-0-start": "1",
        "obs-0-end": "2",
        "obs-0-file": entry,
        "obs-0-confidence": "High",
    }
    for k in (
        "title",
        "category",
        "requirement",
        "behavior",
        "cause",
        "impact",
        "advice",
        "verification",
        "severity",
    ):
        data["obs-0-" + k] = "Example note"
    return data
