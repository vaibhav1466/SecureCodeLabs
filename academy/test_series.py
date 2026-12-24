import ast
import json

from django.contrib.auth.models import User
from django.test import TestCase
from django.utils.html import escape

from .content import catalog
from .discovery import organize
from .models import Attempt
from .progress import index
from .review import options, selections


class SeriesTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("reader")
        self.client.force_login(self.user)
        self.labs = index(self.user)[0]

    def test_routes(self):
        groups = organize(self.labs.values())
        for url, items in groups.items():
            response = self.client.get(url)
            self.assertEqual(len(response.context["items"]), len(items))
            for item in items:
                self.assertContains(response, item["title"])
        for lang in {b["lang"] for b in self.labs.values()}:
            self.assertEqual(self.client.get(f"/learn/{lang}/").status_code, 200)
        self.assertEqual(self.client.get("/learn/unknown/").status_code, 404)
        self.assertContains(self.client.get("/coverage/"), "20 draft")

    def test_search(self):
        for text in ("python sql injection", "python sql injecion"):
            self.assertEqual(
                len(self.client.get("/paths/", {"q": text}).context["results"]), 20
            )
        self.assertContains(
            self.client.get("/paths/", {"q": "Django ORM", "level": "Advanced"}),
            "Project an owner",
        )
        self.assertNotContains(
            self.client.get("/paths/", {"framework": "JDK 21"}), "parcel label"
        )

    def test_order(self):
        lab = self.labs["station-map"]
        self.assertEqual(options(lab, 1), options(lab, 1))
        orders = {tuple(options(lab, i).values()) for i in range(40)}
        self.assertGreater(len(orders), 3)
        self.assertEqual(len(organize([lab])[lab["url"]]), 1)

    def test_static_credit(self):
        b = self.labs["literal-search"]
        for text, score in [("# incomplete", 75), (b["alternatives"][0], 100)]:
            self.client.post(
                "/labs/literal-search/",
                dict(
                    version=b["version"],
                    action="submit",
                    choice=selections(b, self.user),
                    rationale="Compare",
                    verification="Check empty input",
                    verdict="change",
                    proposal=json.dumps({"literal_search.py": text}),
                ),
            )
            self.assertEqual(Attempt.objects.latest("pk").score, score)
        self.assertTrue(index(self.user)[0][b["id"]]["done"])
        self.assertFalse(index(User.objects.create_user("other"))[0][b["id"]]["done"])

    def test_golden(self):
        ids = catalog()[1]["Python database security"]
        self.assertEqual(len({self.labs[i]["concept"] for i in ids}), 20)
        for n, k in enumerate(ids, 1):
            b = self.labs[k]
            self.assertEqual(b["position"], n)
            for name, source in b["files"].items():
                if name.endswith(".py"):
                    ast.parse(source)
            for source in [b["reference_code"], *b.get("alternatives", [])]:
                ast.parse(source)
            self.assertEqual(len(set(b["hints"])), 3)
            if b.get("citation"):
                response = self.client.get(f"/labs/{k}/")
                self.assertNotContains(response, b["citation"]["reason"])

    def test_citation_and_csrf(self):
        from django.test import Client

        csrf = Client(enforce_csrf_checks=True)
        csrf.force_login(self.user)
        url = "/labs/calendar-plan/"
        self.assertEqual(
            csrf.post(url, {"action": "save", "version": "1.0.0"}).status_code, 403
        )
        b = self.labs["calendar-plan"]
        for line, score in [(1, 85), (2, 100)]:
            self.client.post(
                url,
                dict(
                    version=b["version"],
                    action="submit",
                    verification="Check periods",
                    rationale="Fixed mapping",
                    verdict="satisfies",
                    choice=selections(b, self.user),
                    source_file="policy.py",
                    source_line=line,
                ),
            )
            self.assertEqual(Attempt.objects.latest("pk").score, score)

    def test_api_library(self):
        self.assertContains(self.client.get("/apis/"), "Django ORM QuerySet.filter")

    def test_planned(self):
        response = self.client.get("/coverage/", {"status": "PLANNED"})
        self.assertContains(response, "Planned")
        self.assertContains(
            self.client.get("/coverage/", {"q": "Java", "status": "PLANNED"}), "Planned"
        )
        self.assertNotContains(response, 'href="/learn/java/authorization/"')
        self.assertEqual(self.client.get("/learn/java/authorization/").status_code, 404)
        self.assertEqual(
            len(
                self.client.get("/paths/", {"q": "financial reporting"}).context[
                    "results"
                ]
            ),
            4,
        )

    def test_skill_history(self):
        from .progress import skill_snapshot

        b = self.labs["station-map"]
        for score in (7, 11):
            Attempt.objects.create(
                user=self.user,
                lab=b["ref"],
                score=100,
                answers=[],
                review={"self_review": {"marks": {"location": score}}},
            )
        rows, count = skill_snapshot(self.user)
        self.assertEqual(count, 1)
        self.assertEqual(rows[1][-1], 11)
        self.assertContains(self.client.get("/skills/"), "11.0 / 15")
        self.client.logout()
        self.assertEqual(self.client.get("/skills/").status_code, 302)

    def test_public_examples_for_implementation(self):
        for route in ("/snippets/", "/apis/"):
            response = self.client.get(route)
            for b in self.labs.values():
                if b["mode"] == "Secure implementation":
                    self.assertNotContains(response, escape(b["reference_code"]))
                    self.assertNotEqual(b["reference_code"], b["snippet_source"])
                    ast.parse(b["snippet_source"])
