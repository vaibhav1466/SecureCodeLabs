from django.contrib.auth.models import User
from django.test import TestCase, override_settings

from .content import catalog
from .inventory import sync
from .models import Attempt, CoverageTarget, CurriculumEntry
from .templatetags.durations import duration


class InventoryTests(TestCase):
    def test_reconciliation(self):
        cell = CoverageTarget.objects.get(
            subject="Database security", language="Python"
        )
        cell.target = 19
        cell.save()
        old = CurriculumEntry.objects.create(
            ref="old@0.1.0", cell=cell, level="Expert", status="DRAFT"
        )
        for _ in range(2):
            self.assertEqual(sync(), len(catalog()[0]))
        old.refresh_from_db()
        cell.refresh_from_db()
        self.assertFalse(old.current)
        self.assertEqual(cell.target, 19)
        self.assertEqual(
            CurriculumEntry.objects.filter(current=True, cell=cell).count(), 20
        )

    def test_matrix(self):
        params = {"subject": "Database security", "language": "Python"}
        response = self.client.get("/coverage/", params)
        self.assertContains(response, "20 draft")
        self.assertContains(response, "In development")
        self.assertContains(response, "Target 20 · 0%")
        self.assertContains(
            self.client.get("/coverage/", dict(params, level="Expert")), "3 draft"
        )
        with override_settings(PREVIEW=False):
            self.assertNotContains(self.client.get("/coverage/", params), "20 draft")
            self.assertNotContains(self.client.get("/paths/"), "parcel-label")
        self.assertContains(self.client.get("/coverage/", params), "20 draft")

    def test_preview_and_resume(self):
        self.assertEqual(duration(527), "8h 47m")
        course = "Python database security"
        response = self.client.get("/paths/", {"course": course})
        self.assertContains(response, "parcel-label")
        self.assertNotContains(response, "reference_code")
        u = User.objects.create_user("student")
        self.client.force_login(u)
        lab = catalog()[0]["parcel-label"]
        for score in (100, 100, 40):
            Attempt.objects.create(
                user=u, lab=lab["ref"], score=score, review={}, answers=[]
            )
        card = self.client.get("/paths/", {"course": course}).context["course"]
        self.assertEqual(card["percent"], 5)
        self.assertEqual(card["start"]["id"], "station-map")
        self.assertContains(self.client.get("/skills/"), "1/20 passed")

    def test_filters(self):
        for browse in ("subject", "framework"):
            self.assertContains(
                self.client.get("/paths/", {"browse": browse}),
                "/learn/python/sql-injection/",
            )
        response = self.client.get(
            "/paths/",
            {
                "mode": "Secure implementation",
                "duration": "16–30 min",
                "standard": "CWE-89",
            },
        )
        rows = response.context["results"]
        self.assertIn("book-search", [b["id"] for b in rows])
        self.assertTrue(
            all(
                15 < b["minutes"] <= 30
                and b["mode"] == "Secure implementation"
                and b["mapping"] == "sql"
                for b in rows
            )
        )

    def test_series_progression(self):
        from .content import SERIES
        from .discovery import ORDER

        labs, paths = catalog()
        for name in SERIES:
            steps = [labs[k] for k in paths[name]]
            self.assertGreaterEqual(len(steps), 15)
            self.assertEqual(steps[-1]["mode"], "Assessment")
            sequence = [b["level"] for b in steps]
            self.assertEqual(sequence, sorted(sequence, key=ORDER.index))
            self.assertEqual(set(sequence), set(ORDER))
            if len(steps) == 20:
                self.assertEqual(
                    [sequence.count(level) for level in ORDER], [3, 3, 4, 4, 3, 3]
                )
            for field in ("title", "requirement", "concept", "test", "walkthrough"):
                self.assertEqual(len({step[field] for step in steps}), len(steps))

    def test_review_records_are_bound_to_the_revision(self):
        import json

        from django.conf import settings

        from .content import validate
        from .pedagogy import REVIEW_CHECKS, fingerprint

        b = json.loads(
            (settings.BASE_DIR / "labs/crate-scan/manifest.json").read_text()
        )
        b["status"] = "VALIDATED"
        with self.assertRaises(ValueError):
            validate(b)
        b["reviews"] = {
            stage: dict(
                digest=fingerprint(b),
                decision="accept",
                record=f"https://example.invalid/{stage}",
                reviewer=stage,
                checks=dict.fromkeys(checks, True),
            )
            for stage, checks in REVIEW_CHECKS.items()
        }
        validate(b)
        b["reviews"]["educational"]["reviewer"] = "technical"
        with self.assertRaises(ValueError):
            validate(b)
        b["reviews"]["educational"]["reviewer"] = "educational"
        b["reviews"]["automated"]["checks"]["syntax"] = False
        with self.assertRaises(ValueError):
            validate(b)
        b["reviews"]["automated"]["checks"]["syntax"] = True
        b["title"] += " changed"
        with self.assertRaises(ValueError):
            validate(b)

    def test_framework_subset(self):
        response = self.client.get(
            "/learn/php/sql-injection/", {"framework": "Laravel 12 · PHP 8.4"}
        )
        self.assertEqual(len(response.context["items"]), 9)
        self.assertNotContains(response, "pdo-alias")
        self.assertContains(response, "builder-capacity")

    def test_ordered_course_survives_activity(self):
        self.client.force_login(User.objects.create_user("course-reader"))
        path = "/labs/display-name/?course=Foundations"
        self.assertContains(
            self.client.get(path), "/labs/project-export/?course=Foundations"
        )
        response = self.client.post(path, {"action": "hint", "version": "1.0.0"})
        self.assertRedirects(response, path + "#hint")
        self.assertEqual(
            self.client.get("/labs/display-name/?course=PHP").status_code, 404
        )
        self.assertContains(
            self.client.get("/labs/display-name/"), "/labs/react-notice/"
        )
        self.assertContains(
            self.client.get("/labs/ef-postcard/?course=C%23+database+security"),
            "/labs/ef-bind/?course=C%23+database+security",
        )

    def test_course_previews_and_active_inventory(self):
        from collections import Counter

        from .guides import LANGUAGES

        labs, paths = catalog()
        totals = Counter(b["language"] for b in labs.values())
        self.assertTrue(all(totals[lang] >= 28 for lang in LANGUAGES))
        self.assertEqual(
            set(
                CurriculumEntry.objects.filter(current=True).values_list(
                    "ref", flat=True
                )
            ),
            {b["ref"] for b in labs.values()},
        )
        for name, keys in paths.items():
            page = self.client.get("/paths/", {"course": name})
            self.assertEqual(page.status_code, 200)
            self.assertEqual([b["id"] for b in page.context["course"]["steps"]], keys)
            self.assertNotContains(page, "reference_code")

    def test_unsuccessful_attempt_resumes_without_progress(self):
        user = User.objects.create_user("retry")
        self.client.force_login(user)
        lab = catalog()[0]["pdo-cutoff"]
        Attempt.objects.create(
            user=user, lab=lab["ref"], score=45, review={}, answers=[]
        )
        course = self.client.get(
            "/paths/", {"course": "PHP database security"}
        ).context["course"]
        self.assertTrue(course["started"])
        self.assertEqual(course["start"]["id"], lab["id"])
        self.assertEqual(course["percent"], 0)
        self.assertRedirects(self.client.get("/continue/"), "/labs/pdo-cutoff/")

    def test_editorial_targets(self):
        from django.core.exceptions import ValidationError

        cell = CoverageTarget.objects.get(subject="Database security", language="Go")
        cell.applicable = False
        with self.assertRaises(ValidationError):
            cell.full_clean()
        self.client.force_login(User.objects.create_superuser("editor", password=None))
        self.assertContains(self.client.get("/admin/academy/coveragetarget/"), "Drafts")

    def test_future_routes_do_not_create_courses(self):
        from .discovery import key
        from .languages import ROUTES, SUPPORTED

        slugs = [key(name) for name in set(SUPPORTED) | ROUTES.keys()]
        self.assertEqual(len(slugs), len(set(slugs)))
        for name in ROUTES.keys() - set(SUPPORTED):
            self.assertFalse(CoverageTarget.objects.filter(language=name).exists())
            self.assertEqual(self.client.get(f"/learn/{key(name)}/").status_code, 404)

    def test_answer_feedback_is_private_and_explicit(self):
        from .review import selections

        user = User.objects.create_user("feedback")
        self.client.force_login(user)
        path = "/labs/crate-scan/"
        lesson = catalog()[0]["crate-scan"]
        self.assertNotContains(self.client.get(path), "Statement feedback")
        response = self.client.post(
            path,
            {
                "action": "submit",
                "choice": selections(lesson, user, [0, 1]),
                "version": lesson["version"],
                "rationale": "Scope",
                "verification": "Compare stored labels",
                "verdict": "satisfies",
            },
            follow=True,
        )
        for label in ("Incorrect selection", "Correct selection", "Missed"):
            self.assertContains(response, label)
        self.client.force_login(User.objects.create_user("second-reader"))
        self.assertNotContains(self.client.get(path), "Statement feedback")
