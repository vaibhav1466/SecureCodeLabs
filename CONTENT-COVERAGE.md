# Curriculum inventory · 0.2.0

19 original exercises. 19 DRAFT, zero independently reviewed, zero approved and zero published. All other lifecycle counts are zero. The goal is 150 independently reviewed exercises. The first 13 received author checks and schema updates. Six new drafts were added in batches of two, two, one and one. Published progress remains 0/150.

|Language|Guided|Regression|Control evidence|Implementation|Pull request|Patch|Repository|Assessment|Total|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|Python|3|2|0|1|0|1|1|1|9|
|JavaScript|2|0|0|0|0|0|0|0|2|
|TypeScript|1|0|1|0|0|0|0|0|2|
|PHP|2|0|0|0|0|0|0|0|2|
|Java|0|1|1|0|0|0|0|0|2|
|Go|0|0|0|0|1|0|0|0|1|
|C#|0|0|1|0|0|0|0|0|1|
|Total|8|3|3|1|1|1|1|1|19|

Seven language primers. Three web frameworks with exercises (Django, Flask and ASP.NET Core), plus Go net/http. Nine framework or HTTP guides including five reading-only entries (FastAPI, Express, Next.js, Laravel, Spring Security). Ten distinct runtime labels including standard libraries and browser APIs. A reading-only guide is not an advertised exercise track.

19 snippet entries and 19 checklist entries reuse the lesson context. Four comparison groups span multiple languages (Privacy, Data contracts, Resource limits, Authorization). Six paths share exercises. Foundations, Python, JavaScript and TypeScript, Java, PHP and Applied controls. Difficulty counts are seven Apprentice, four Beginner, six Intermediate and two Advanced. Two exercise summaries and one foundational passage have Hindi drafts.

## Fourteen topic labels

|Topic|Exercises|
|---|---|
|Privacy|project-export, public-card, reading-journal|
|File lifecycle|scratch-space|
|Query parameters|book-search|
|Transaction integrity|dispatch-receipt|
|Business rules|invoice-rounding|
|Data contracts|strict-metrics, csv-dialect|
|CSRF protection|form-policy|
|Authorization|collection-policy, dispatch-summary|
|Error handling|receipt-json|
|Input validation|count-contract|
|State integrity|snapshot|
|Time policy|expiry|
|Output encoding|display-name|
|Resource limits|preview-budget, preview-reader|

## Verified identifiers for related prevention concepts

Mappings describe control families. They do not assert that an implementation contains a weakness. See [OWASP Top 10 2025](https://owasp.org/Top10/2025/) and [API Security Top 10 2023](https://owasp.org/API-Security/editions/2023/en/0x11-t10/).

- count-contract relates to [CWE-20](https://cwe.mitre.org/data/definitions/20.html) input validation.
- display-name relates to [CWE-79](https://cwe.mitre.org/data/definitions/79.html) and book-search to [CWE-89](https://cwe.mitre.org/data/definitions/89.html), both under A05:2025.
- collection-policy and dispatch-summary illustrate preventive authorization decisions related to [CWE-862](https://cwe.mitre.org/data/definitions/862.html) and A01:2025.
- preview-reader addresses a resource budget related to [CWE-400](https://cwe.mitre.org/data/definitions/400.html) and API4:2023.
- project-export, public-card and reading-journal illustrate a subset of API3:2023 field minimization. Projection alone cannot establish permission.

Ten exercises have no assigned identifier. A domain label alone does not justify a mapping. No certification or comprehensive standards coverage is implied.
