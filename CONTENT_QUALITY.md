# Review register

All existing exercises require independent technical and educational review. No status changes authorized. The schema validator checks structure, source uniqueness and path integrity. It cannot demonstrate that SQL runs or a business requirement holds. Keep examples inert and never execute learner submissions.

For scripts/check_database.py use Node 22, JDK 21 and gofmt, install typescript@5.9.3 and @types/node@22 under dist/checks using npm install --prefix dist/checks --ignore-scripts. Install tree-sitter, tree-sitter-php and tree-sitter-c-sharp with pip --target dist/parsers. Run PYTHONPATH=dist/parsers python scripts/check_database.py. It uses javac -proc:none and strict tsc --noEmit, parses JavaScript with node --check, Go with gofmt and PHP/C# with Tree-sitter. These checks do not execute the example or prove schema, provider, SQL or business behavior. Only synthetic repository fixtures are read.

The database batch passed source checks on all 90 new entries. Regression scenarios are written expectations, not executed provider tests. Reviewer confirmation is pending. academy/standards.py contains narrowly linked topical references. SQL prevention uses [ASVS 5.0.0 §1.2.4](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x10-V1-Encoding-and-Sanitization.md), [A05](https://owasp.org/Top10/2025/A05_2025-Injection/), [CWE-89](https://cwe.mitre.org/data/definitions/89.html) and [the prevention cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html). Database reviews practice reading code against requirements [SSDF PW.7](https://pages.nist.gov/nccoe-devsecops/mapping-ssdf.html) and deriving tests [SAMM requirements-driven testing](https://owaspsamm.org/model/verification/requirements-driven-testing/). No maturity level, audit or compliance claim.

## Input validation and output encoding

The [input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) and [output encoding](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) resources accompany relevant controls. The matrix uses a single primary subject. Standards links are topical aids, not an assertion of exhaustive coverage. Cross-context examples without a matching classification keep a blank weakness mapping.

The following are optional development-only checks, separate from the application image. Start with the database checker prerequisites, then install the additional syntax tools.

```sh
pip install --target dist/parsers tree-sitter-java
npm install --prefix dist/checks --ignore-scripts @angular/compiler@21 @vue/compiler-sfc@3 @nestjs/common@11 class-validator class-transformer reflect-metadata @types/react@19
PYTHONPATH=dist/parsers python scripts/check_boundaries.py
```

Of 68 new examples, 60 passed the applicable local source check. The remaining eight require native template tooling. Their IDs are jak-out, blade-quote, blade-state, twig-filter, razor-text, razor-bridge, blazor-label and blazor-link. The test log breaks down parser coverage. All 196 exercises remain drafts. No verified human review evidence was supplied.

Technical reviewers should check driver semantics, framework setup, native compiler results, independently exercised normal and boundary cases, transaction and cancellation assumptions, standards selection and reference accuracy. Educational reviewers should examine the secure-example emphasis, difficulty and duration estimates, question ambiguity, alternative answers and assistive technology behavior. The starter solution shown unchanged in a control review is intentional. Written regression plans are not executable proof.
