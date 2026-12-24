# Trust model and acceptance gates
Anonymous readers can read preview material. Deny state changes without session and CSRF (except account entry forms with CSRF). Scope every workspace lookup to the authenticated user. Only staff with explicit model permissions manage records. Private explanations gated by attempt. Public source distributions cannot keep keys secret from operators.
Treat catalog and notes as text. Bound input sizes, use framework forms, ORM, templates, JSON script escaping and Argon2. Do not evaluate code, fetch arbitrary URLs or load third-party scripts. Test isolation, expiry, CSRF, hidden explanations, malformed input and escaped exports. Public verification requires explicit learner action, random identifier and minimal data. Operators control backups, mail, TLS, throttling and staff grants. Compromised hosts and malicious maintainers are outside the isolation boundary.

## Phase 2 controls and scope

Treat every editor buffer, attachment label, revision, rubric value and translated paragraph as untrusted text. CodeMirror and escaped templates display text. No execution service is present. Report exports preserve structured observations as JSON, escape HTML and indent Markdown content as literal blocks. Limit each submission to eight observations and a 50,000-character JSON proposal. Validate filenames against the package and range endpoints against the original text. Require a current, owned attempt before accepting a revision. Self-assessment and observation counts cannot earn XP.

Answer keys are server-only within the HTTP interface. The local source distribution necessarily contains them. Public snippets illustrate concepts and do not constitute a secure examination boundary. Keep draft translations outside publication and require individual approval before release. Reviewer attestations in Git require human verification. Follow the [Django deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/) before public use.

## 0.4 implementation checks

The answer form receives user- and version-specific tokens instead of indices. The server resolves choices before computing a score. Neither learner text nor synthetic files are imported or executed. Text comparison, source location checks and the rubric version are stored in Attempt.review. Skill history queries are scoped to the current user. Public snippets use distinct related examples for implementation exercises. Source access and unlimited practice retries make these exercises open book. A blind examination would need a separate protected content boundary.

See [verification evidence](TEST-RESULTS.md) for the local CSRF, authorization, rendering, session and recovery checks and [open operational controls](KNOWN-LIMITATIONS.md). The database volume and original private .env are required for an in-place upgrade. The source zip deliberately omits both.
