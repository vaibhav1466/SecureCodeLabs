# Content review policy

The authoritative record is each labs/<slug>/manifest.json. Store original MIT-licensed synthetic text. Never include live credentials, external test targets, runnable services or actual personal records. Keep code inert. The loader does not import, compile or run exercise text.

1. DRAFT. Author states the business rule, intended result, assumptions, references, supported version, decision and verification criteria.
2. AUTOMATED_VALIDATION_PASSED. Record CI evidence against the exact revision before changing status. Passing local tests alone does not change status.
3. AWAITING_TECHNICAL_REVIEW. An independent reviewer checks language semantics, library version, type assumptions, line evidence, control classification, standards references, challenge and solution consistency and the regression oracle. Include a security and license review.
4. AWAITING_EDUCATIONAL_REVIEW. A different reviewer evaluates progression, accessibility, beginner terminology, hint order, assessment ambiguity, equivalent answers, difficulty and revision questions. Check translations with a fluent reviewer separately.
5. APPROVED. Both accepted records must match the exact package digest. A maintainer confirms reviewers are independent of the author and their linked records are authentic.
6. PUBLISHED. A trusted maintainer explicitly changes status after approval. No other active lifecycle state appears outside local preview.
7. DEPRECATED. Remove path membership and replace related links before retiring the package. Preserve source history and previously issued records.

## Technical contract

Use academy.pedagogy.fingerprint on the manifest parsed with json.loads. Do not sort or reorder files when recording a digest. The entry file is first. Record reviews.technical and reviews.educational with reviewer (public identifier), decision (accept), digest and record (HTTPS review permalink). The digest excludes workflow state and derived fields. After any lesson change reset the status to DRAFT, remove old reviews and re-review the revision. An approved translation additionally requires reviewer and record. No translations are approved in this release.

The application validates record structure and distinct reviewer names. It cannot authenticate reviewers, guarantee the chronological transitions or enforce protected Git approvals. Operators must verify evidence and require protected merges before opening publication. Do not insert placeholder approvals.
