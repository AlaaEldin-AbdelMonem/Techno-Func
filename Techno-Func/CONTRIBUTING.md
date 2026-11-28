# Contribution and authoring guide

1. Choose the primary topic; cross-link instead of duplicating articles.
2. Create a kebab-case article directory with `README.md` and optional `scripts/`, `assets/`, `samples/`.
3. Use a template from `templates/`.
4. Use synthetic data and remove customer names, IDs, URLs, credentials and proprietary material.
5. Record release, prerequisites, validation status, expected results, limitations and official references.
6. Test changes in an authorized non-production environment. Prefer read-only SQL; never imply unsupported direct DML is supported in Fusion SaaS.
7. Add a link to the topic README and review before merging.

Status vocabulary: Draft, Reviewed, Tested, Deprecated. Only use Tested with evidence and release details.
