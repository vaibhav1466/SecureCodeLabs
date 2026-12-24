"""Topical learning references. No conformance or test execution is implied."""

SQL_REFERENCES = {
    "ASVS 5.0.0-1.2.4": "https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x10-V1-Encoding-and-Sanitization.md",
    "OWASP SQL Injection Prevention Cheat Sheet": "https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html",
}
PRACTICES = {
    "NIST SSDF PW.7": "https://pages.nist.gov/nccoe-devsecops/mapping-ssdf.html",
    "OWASP SAMM · Requirements-driven Testing": "https://owaspsamm.org/model/verification/requirements-driven-testing/",
}
REFERENCES = {
    "A05:2025": "https://owasp.org/Top10/2025/A05_2025-Injection/",
    "A01:2025": "https://owasp.org/Top10/2025/A01_2025-Broken_Access_Control/",
    "API3:2023": "https://owasp.org/API-Security/editions/2023/en/0xa3-broken-object-property-level-authorization/",
    "API4:2023": "https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/",
}


def links(b):
    result = {}
    if b["cwe"]:
        result[b["cwe"]] = f"https://cwe.mitre.org/data/definitions/{b['cwe'][4:]}.html"
    if b["standard"]:
        result[b["standard"]] = REFERENCES[b["standard"]]
    if b["mapping"] == "sql":
        result.update(SQL_REFERENCES)
    if b["mapping"] == "validation":
        result["OWASP Input Validation Cheat Sheet"] = (
            "https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html"
        )
    if b["mapping"] == "text":
        result["OWASP XSS Prevention Cheat Sheet"] = (
            "https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html"
        )
    if b.get("series") == "Database security" or b["topic"] in (
        "Input validation",
        "Output encoding",
    ):
        result.update(PRACTICES)
    return result
