import json

from django.contrib.auth.models import User
from django.test import TestCase, override_settings

from .content import catalog, validate
from .models import Attempt
from .review import RUBRIC, selections
from .tests import observation_data


class PhaseTwo(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("reader")
        self.client.force_login(self.user)
        self.items = catalog()[0]
        self.b = self.items["reading-journal"]
        self.url = "/labs/reading-journal/"
        self.payload = {
            "version": self.b["version"],
            "action": "submit",
            "rationale": "Scoping",
            "verdict": "satisfies",
            "choice": selections(self.b, self.user),
            **observation_data(self.b),
        }

    def test_review_evidence_required(self):
        for stage in ("APPROVED", "PUBLISHED", "AWAITING_EDUCATIONAL_REVIEW"):
            with self.assertRaises(ValueError):
                validate(dict(self.b, status=stage))
        with self.assertRaises(ValueError):
            validate(dict(self.b, mapping="unknown"))
        with self.assertRaises(ValueError):
            validate(dict(self.b, end=300))

    def test_private_answer_boundaries(self):
        for slug, b in self.items.items():
            response = self.client.get("/labs/" + slug + "/")
            self.assertNotContains(response, b["answer"])
            self.assertNotContains(response, b["walkthrough"])
        self.assertNotContains(self.client.get("/api/v1/labs/"), "reference_code")

    def test_marks_cannot_replace_progress(self):
        self.client.post(
            self.url, dict(self.payload, choice=selections(self.b, self.user, [0]))
        )
        a = Attempt.objects.get()
        data = {k: cap for k, cap, _ in RUBRIC}
        data.update(
            version="1.0.0",
            action="revision",
            revision="Synthetic reasoning",
            attempt=str(a.pk),
        )
        self.assertEqual(
            self.client.post(self.url, dict(data, impact=16)).status_code, 400
        )
        self.assertEqual(self.client.post(self.url, data).status_code, 302)
        a.refresh_from_db()
        self.assertEqual(a.score, 0)
        self.assertEqual(a.review["self_review"]["total"], 100)
        self.assertContains(self.client.get(self.url), self.b["answer"])
        self.client.force_login(User.objects.create_user("another"))
        self.assertEqual(self.client.post(self.url, data).status_code, 409)
        self.assertNotContains(self.client.get(self.url), "Synthetic reasoning")

    def test_observation_validation(self):
        for values in [
            {"obs-0-end": 500},
            {"obs-0-start": 4},
            {"obs-0-file": "unlisted.py"},
            {"obs-TOTAL_FORMS": 9},
            {"obs-TOTAL_FORMS": 0},
        ]:
            self.client.post(self.url, self.payload | values)
        self.assertFalse(Attempt.objects.exists())

    def test_multiple_observations(self):
        other = {
            k.replace("obs-0", "obs-1"): v
            for k, v in self.payload.items()
            if k.startswith("obs-0")
        }
        other.update(
            {
                "obs-TOTAL_FORMS": 2,
                "obs-1-title": "<b>private</b>",
                "obs-1-file": "tests.py",
            }
        )
        self.client.post(self.url, self.payload | other)
        a = Attempt.objects.get()
        path = f"/reports/{a.pk}."
        self.assertEqual(len(self.client.get(path + "json").json()["Observations"]), 2)
        self.assertContains(
            self.client.get(path + "html"), "&lt;b&gt;private&lt;/b&gt;"
        )
        self.assertEqual(a.score, 100)

    def test_editor_contract(self):
        for changes in ("{}", '{"elsewhere":"test"}', "[]", "bad json"):
            self.client.post(
                "/labs/book-search/",
                dict(
                    action="submit",
                    proposal=changes,
                    version="1.0.0",
                    choice=["0"],
                    verdict="change",
                    rationale="Submitted",
                ),
            )
        self.assertFalse(Attempt.objects.exists())
        raw = json.dumps({"books.py": "# a private draft"})
        response = self.client.post(
            "/labs/book-search/", dict(action="submit", proposal=raw, version="1.0.0")
        )
        self.assertEqual(response.context["changes"]["books.py"], "# a private draft")

    def test_learning_navigation(self):
        for path in (
            "learn",
            "frameworks",
            "topics",
            "languages",
            "compare",
            "pull-requests",
            "repository",
            "patches",
            "evidence",
        ):
            self.assertEqual(self.client.get(f"/{path}/").status_code, 200)
        self.assertContains(self.client.get("/compare/"), "Project a public profile")
        self.assertNotContains(
            self.client.get("/patches/"), "Review the preview reader change"
        )

    def test_translation_policy(self):
        b = self.items["display-name"]
        path = "/labs/display-name/"
        self.client.post(
            path,
            dict(
                action="submit",
                version=b["version"],
                choice=selections(b, self.user),
                rationale="Done",
            ),
        )
        self.assertContains(self.client.get(path), b["translations"]["hi"]["text"])
        with override_settings(PREVIEW=False):
            self.assertNotContains(
                self.client.get(path), b["translations"]["hi"]["text"], status_code=404
            )

    def test_unprivileged_staff(self):
        self.user.is_staff = True
        self.user.save()
        self.assertEqual(
            self.client.get("/admin/academy/certificate/").status_code, 403
        )
