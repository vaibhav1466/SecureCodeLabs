# Authoring an exercise

Read [the review policy](CONTENT-REVIEW-POLICY.md). Copy labs/display-name/manifest.json for a guided example or labs/preview-reader/manifest.json for a change review. Both are drafts. Keep the package in labs/<slug>/manifest.json. No application changes are needed for another lesson using an existing format.

## Schema 2

- Set id to the lowercase directory slug, schema to 2, version to a three-part numeric string, license to MIT, synthetic to true and status to DRAFT. Start with empty reviews. Keep older versions in source history. Increase version for source or answer changes. Existing practice records reference slug@version.
- Provide title, language, framework with runtime assumptions, topic, minutes, level, mode and a different existing related slug. See academy/pedagogy.py for the exact accepted modes and curated mapping names. Use the empty mapping when there is no verified relationship.
- Provide concept, requirement, boundary, reason and effect. Use clear language. List files as simple filenames mapped to inert source. Keep entry file first and use one-based inclusive line and end in that file. Pull request and Patch study also require before. Repository walkthrough expects at least seven files. Keep multi-file summaries and the entry line accurate.
- Write a question, distinct choices, zero-based key indices and three progressive hints. Provide explanation, reference_code, walkthrough with line explanations, alternative, mistake, test and revision with a private answer. The public guide and optional snippet_source are visible before submission. Use a distinct public example for an implementation starter.
- Supply a relevant official HTTPS reference. Check it in a browser manually. Optional translations are keyed by language code, each with text and DRAFT status. Do not translate identifiers.
- Place the slug in an ordered list in paths.json if needed. Restart workers after changing content. Update CONTENT-COVERAGE.md and document license, review evidence and desired contributor credit in the pull request.

## Checks

Follow README setup. Run python manage.py validate, python manage.py test and npm test on a disposable local instance. Confirm the public catalog contains no private answers. Inspect the normal case, boundary case, alternate solution and saved review after sign-in. Inspect keyboard navigation and mobile layouts. Verify any status transition with a human maintainer. Do not rely on structural tests for independent review.
