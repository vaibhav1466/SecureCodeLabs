# Security and responsible disclosure

Use only synthetic data, local study material and your own private environment. Do not submit real customer code, production credentials or personal records. Contact your instance operator privately to report a concern. On a future project host use private security advisories once enabled. No public reporting mailbox has been established. Do not open a public issue containing secrets or user data.

Include the build identifier, observed behavior, expected control and a minimal sanitized example. Maintainers should acknowledge privately, preserve limited evidence, determine affected versions, prepare remediation and regression coverage and coordinate publication with the reporter. No response SLA or reward program is offered.

## Preview security review

See [requirements](SECURITY-REQUIREMENTS.md) and [test results](TEST-RESULTS.md). The server uses framework authentication, signed one-hour email links, a fresh password at activation, Argon2, server-side sessions, CSRF, ORM ownership filters and model-based staff authorization. [Django authentication](https://docs.djangoproject.com/en/5.2/topics/auth/default/) and [password storage](https://docs.djangoproject.com/en/5.2/topics/auth/passwords/) provide the implementation baseline. The rate limiter counts ten authentication or ninety other POSTs per peer per fixed minute. Shared networks share limits. No remote assets or code execution are required. CSS permits inline styles for the editor. Scripts are same-origin only. Template output is escaped and browser code uses text nodes for filenames. HTML reports are personal educational records.

Review scope was implementation checks and functional tests. No independent audit. Known release gates include production role separation, privileged access controls, SMTP delivery, activation abuse monitoring, backup encryption, retention automation, reviewed content, dependency license notices and policy approval. Local log access conveys access to confirmation links. Never distribute .env, local databases, browser traces or log captures.

Learners may remove their accounts through account settings. This cascades attempts, workspaces and credentials. Link holders see only the chosen alias, path, exercise versions, completion date and identifier until revocation. Previous downloads and backup copies require separate handling. See [operations](docs/operations.md) for retention.
