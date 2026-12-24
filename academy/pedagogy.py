"""Contracts for inert lessons. Never import a fixture as Python."""

import json
from hashlib import sha256
from urllib.parse import urlparse

REVIEW_CHECKS = {
    "automated": {"syntax", "regression", "duplicates"},
    "technical": {"correctness", "framework", "solution", "references"},
    "educational": {"objectives", "explanation", "difficulty", "accessibility"},
}
STATES = (
    "REVIEW",
    "ARCHIVED",
    "VALIDATED",
    "AWAITING_INDEPENDENT_REVIEW",
    "DRAFT",
    "AUTOMATED_VALIDATION_PASSED",
    "AWAITING_TECHNICAL_REVIEW",
    "AWAITING_EDUCATIONAL_REVIEW",
    "APPROVED",
    "PUBLISHED",
    "DEPRECATED",
)
MODES = (
    "False-positive review",
    "Guided review",
    "Regression design",
    "Control evidence",
    "Secure implementation",
    "Pull request",
    "Repository walkthrough",
    "Patch study",
    "Assessment",
    "Concept explanation",
    "Secure design decision",
    "Knowledge assessment",
    "Architecture review",
    "Configuration review",
    "Remediation explanation",
)
MAPPINGS = {
    "validation": ("CWE-20", ""),
    "sql": ("CWE-89", "A05:2025"),
    "text": ("CWE-79", "A05:2025"),
    "policy": ("CWE-862", "A01:2025"),
    "limit": ("CWE-400", "API4:2023"),
    "projection": ("", "API3:2023"),
    "": ("", ""),
}


def fingerprint(b):
    payload = {
        k: v
        for k, v in b.items()
        if k not in {"status", "reviews", "ref", "cwe", "standard"}
    }
    return sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()


def check_lesson(b, need):
    need(b["mode"] in MODES and b["status"] in STATES)
    if citation := b.get("citation"):
        need(b["mode"] != "Secure implementation")
        need(citation["file"] in b["files"])
        need(1 <= citation["line"] <= len(b["files"][citation["file"]].splitlines()))
        need(citation["reason"].strip() and citation["prompt"].strip())
    if b.get("single"):
        need(len(b["key"]) == 1)
    if b["mode"] == "Secure implementation":
        need(next(iter(b["files"].values())).strip() != b["reference_code"].strip())
        need(all(isinstance(v, str) and v.strip() for v in b.get("alternatives", [])))
    for name in (
        "concept",
        "boundary",
        "effect",
        "revision",
        "answer",
        "reason",
        "reference_code",
        "walkthrough",
    ):
        need(isinstance(b.get(name), str) and b[name].strip())
    need(b["mapping"] in MAPPINGS)
    need(b["related"] != b["id"])
    need(b["line"] <= b["end"] <= len(next(iter(b["files"].values())).splitlines()))
    if b["mode"] == "Repository walkthrough":
        need(len(b["files"]) >= 7)
    if b["mode"] in ("Pull request", "Patch study"):
        need(
            isinstance(b.get("before"), str)
            and b["before"].strip()
            and b["before"] != next(iter(b["files"].values()))
        )
    # Legacy workflow labels remain usable. Review evidence belongs to one revision.
    required = {
        "AUTOMATED_VALIDATION_PASSED": 1,
        "AWAITING_TECHNICAL_REVIEW": 1,
        "AWAITING_EDUCATIONAL_REVIEW": 2,
        "VALIDATED": 3,
        "APPROVED": 3,
        "PUBLISHED": 3,
    }.get(b["status"], 0)
    reviewers = set()
    for stage in list(REVIEW_CHECKS)[:required]:
        record = b.get("reviews", {}).get(stage, {})
        need(
            record.get("digest") == fingerprint(b)
            and record.get("decision") == "accept"
        )
        target = urlparse(record.get("record", ""))
        need(
            target.scheme == "https"
            and target.hostname
            and not target.username
            and target.path.strip("/")
        )
        need(
            all(
                record.get("checks", {}).get(check) is True
                for check in REVIEW_CHECKS[stage]
            )
        )
        if stage != "automated":
            identity = record.get("reviewer", "").strip().casefold()
            need(identity and identity not in reviewers)
            reviewers.add(identity)
    for locale, item in b.get("translations", {}).items():
        need(
            locale.isalpha()
            and item["text"].strip()
            and item["status"] in ("DRAFT", "APPROVED")
        )
        if item["status"] == "APPROVED":
            need(item.get("reviewer") and item.get("record"))
